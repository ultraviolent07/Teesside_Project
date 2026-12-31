"""Rebuild the active 1051-gene dataset from raw counts; never normalize a gene panel.

Run from any directory: python build_myeloid_1051.py
Dependencies: anndata, scanpy, scipy, numpy, pandas.
"""
from pathlib import Path
import argparse
import hashlib
import json
import platform
import numpy as np
import pandas as pd
import anndata as ad
import scanpy as sc
from scipy import sparse

WHITELIST = ['Acp5','Adam8','C3','C5ar1','Ccl5','Cd274','Cd63','Cd72','Cd83',
 'Clec4n','Creb1','Cx3cr1','Dpep2','Dusp1','Flt1','Fos','Hif1a','Ifi44',
 'Ifit2','Ifit3b','Il18bp','Il1b','Irf7','Irf9','Junb','Msr1','Nfe2l2','Nfkb1',
 'Nkg7','Nos2','Pdcd1lg2','Pgk1','Pirb','Pkm','Pmepa1','Rela','S100a11','Sat1',
 'Spi1','Stat2','Stat3','Tagln2','Tgfb1','Tgfbr1','Tlr7','Trem2','Trib1','Vegfa',
 'Vim','Zeb2','Zfp36']
FILENAME = 'zman_myeloid_log1p_full_library_1000HVG_plus_51whitelist.h5ad'

def sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''): h.update(block)
    return h.hexdigest()

def build(raw_path, manifest_path, output_dir, min_cells=10):
    output_dir=Path(output_dir); output_dir.mkdir(parents=True,exist_ok=True)
    raw=ad.read_h5ad(raw_path,backed='r')
    obs=raw.obs.copy(); obs.index=obs.index.astype(str); obs.index.name='obs_id'
    rename={'Monocyte':'Monocytes','Arg1 TAM':'Arg1_TAM',
            'Acp5 TAM':'Acp5_TAM','Gpnmb TAM':'Gpnmb_TAM'}
    obs['cluster_colors']=obs.cluster_colors.astype(str).replace(rename)
    keep=obs.cluster_colors.isin(['Monocytes','MoMac1','MoMac2','Arg1_TAM','Acp5_TAM','Gpnmb_TAM']) & obs.Treatment.astype(str).isin(['IgG','aTrem2']) & obs.time_assignment.astype(str).isin(['12H','24H','36H','48H'])
    ids=np.flatnonzero(keep.to_numpy()); obs=obs.iloc[ids].copy()
    obs['cell_id']=obs.index.astype(str); obs['hour']=obs.time_assignment.astype(str).str.removesuffix('H').astype(int)
    manifest=pd.read_csv(manifest_path,dtype={'cell_id':str})
    if manifest.cell_id.duplicated().any() or not obs.index.is_unique: raise ValueError('Duplicate cell IDs')
    if set(manifest.cell_id)!=set(obs.index): raise ValueError('Manifest does not describe this exact myeloid cohort')
    aligned=manifest.set_index('cell_id').reindex(obs.index)
    for c in ['Treatment','Mouse','hour']:
        if not np.array_equal(aligned[c].astype(str),obs[c].astype(str)): raise ValueError(f'Manifest mismatch: {c}')
    obs['partition']=aligned.partition.to_numpy()
    if not obs.loc[obs.partition.eq('train'),'hour'].isin([12,24,36]).all(): raise ValueError('Invalid training times')
    if not (obs.hour.eq(48)==obs.partition.eq('test_48h')).all(): raise ValueError('Invalid 48H holdout')
    if not obs.loc[obs.partition.eq('val_24h'),'hour'].eq(24).all(): raise ValueError('Invalid validation times')
    if len(obs)!=3517: raise ValueError(f'Unexpected cohort size: {len(obs)}')
    counts=raw.X[ids,:].tocsr(); genes=raw.var_names.astype(str)
    if not genes.is_unique or not np.isfinite(counts.data).all() or np.any(counts.data<0): raise ValueError('Invalid raw matrix')
    # Exact prefix prevents endogenous Ercc4, Ercc3, etc. being mistaken for spike-ins.
    endogenous=~genes.str.startswith('ERCC-')
    counts=counts[:,endogenous].tocsr(); genes=genes[endogenous]
    library=np.asarray(counts.sum(1)).ravel().astype(np.float64)
    if np.any(library<=0): raise ValueError('Empty endogenous library')
    obs['endogenous_library_counts']=library
    obs['full_detected_genes']=np.asarray((counts>0).sum(1)).ravel()
    normalized=counts.astype(np.float64).multiply((10000/library)[:,None]).tocsr()
    normalized.data=np.log1p(normalized.data)
    train=obs.partition.eq('train').to_numpy()
    detected=np.asarray((counts[train]>0).sum(0)).ravel()
    artifact=genes.str.match(r'(?i)^(mt-|Rpl\d|Rps\d)')
    eligible=(detected>=min_cells) & ~artifact & ~genes.isin(WHITELIST)
    if eligible.sum()<1000: raise ValueError('Fewer than 1000 eligible training genes')
    fit=ad.AnnData(normalized[train][:,eligible].astype(np.float32),var=pd.DataFrame(index=genes[eligible]))
    fit.uns['log1p']={'base':None}
    # Select by normalized Seurat dispersion, deterministic tie-break by gene name.
    sc.pp.highly_variable_genes(fit,flavor='seurat',n_top_genes=1000,inplace=True)
    ranking=fit.var.assign(gene=fit.var_names.astype(str)).sort_values(['dispersions_norm','gene'],ascending=[False,True])
    hvg=ranking.index[:1000].tolist()
    missing=set(WHITELIST)-set(genes)
    if missing: raise ValueError(f'Whitelist absent from raw counts: {missing}')
    panel=hvg+WHITELIST
    if len(set(panel))!=1051: raise ValueError('Panel must contain exactly 1000 non-whitelist HVGs plus 51 whitelist genes')
    cols=genes.get_indexer(panel)
    var=pd.DataFrame(index=pd.Index(panel,name='gene'))
    var['is_hvg']=[g in hvg for g in panel]; var['is_whitelist']=[g in WHITELIST for g in panel]
    var['train_detected_cells']=detected[cols]
    for column in ['means','dispersions','dispersions_norm']:
        var[column]=ranking[column].reindex(panel).to_numpy()
    obs['panel_library_counts']=np.asarray(counts[:,cols].sum(1)).ravel()
    obs['panel_library_fraction']=obs.panel_library_counts/obs.endogenous_library_counts
    result=ad.AnnData(normalized[:,cols].astype(np.float32),obs=obs,var=var)
    result.layers['counts']=counts[:,cols].astype(np.int32)
    config=dict(schema='zman_myeloid_1051_v1',raw_master_sha256=sha256(raw_path),manifest_sha256=sha256(manifest_path),
        builder_sha256=sha256(__file__),normalization='log1p(10000 * raw counts / full endogenous library), before gene selection',
        target_sum=10000,excluded_from_library='ERCC- spike-ins only',hvg_method='Seurat normalized dispersion; deterministic gene-name tie break',
        hvg_fit_partition='train',hvg_fit_hours=[12,24,36],hvg_min_detected_training_cells=min_cells,
        hvg_exclusions='whitelist, mitochondrial, Rpl/Rps ribosomal genes',n_hvg_nonwhitelist=1000,n_whitelist=51,
        n_cells=len(obs),n_genes=len(panel),whitelist=WHITELIST,python=platform.python_version(),scanpy=sc.__version__,anndata=ad.__version__)
    result.uns['log1p']={'base':None}; result.uns['preprocessing_json']=json.dumps(config,sort_keys=True)
    result.uns['whitelist']=np.asarray(WHITELIST,dtype=str)
    path=output_dir/FILENAME; result.write_h5ad(path,compression='gzip')
    var.to_csv(output_dir/'myeloid_1051_gene_panel.csv')
    obs.groupby(['Treatment','hour','partition'],observed=True).size().rename('n').reset_index().to_csv(output_dir/'myeloid_1051_cohort_counts.csv',index=False)
    config.update(dataset_sha256=sha256(path),zero_fraction=float(1-result.X.nnz/(result.n_obs*result.n_vars)),
                  zero_genes_in_train=int(np.sum(var.train_detected_cells==0)),median_detected_panel_genes=float(np.median(np.asarray((result.X>0).sum(1)).ravel())))
    (output_dir/'myeloid_1051_preprocessing.json').write_text(json.dumps(config,indent=2))
    print(json.dumps({k:config[k] for k in ['n_cells','n_genes','zero_fraction','zero_genes_in_train','median_detected_panel_genes','dataset_sha256']},indent=2),flush=True)
    return path

if __name__=='__main__':
    base=Path(__file__).resolve().parent
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--raw',type=Path,default=base/'zman_q_master_full.h5ad')
    parser.add_argument('--manifest',type=Path,default=base/'split_manifest.csv')
    parser.add_argument('--output-dir',type=Path,default=base)
    args=parser.parse_args(); print(build(args.raw,args.manifest,args.output_dir))
