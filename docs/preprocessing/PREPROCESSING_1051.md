# Active myeloid dataset: 1,000 HVGs + 51 whitelist genes

Created 3 November 2026. Active file:

`zman_myeloid_log1p_full_library_1000HVG_plus_51whitelist.h5ad`

Shape: **3,517 cells × 1,051 genes**. Historical 3,000/3,051-gene datasets are retained for reproducing historical results and are not the input to notebook 16.

## Exact construction

1. Read raw integer counts from `zman_q_master_full.h5ad`. The earlier audit independently verified every q plate against the raw archive. q27 Blood/Lung/Gut cells are excluded.
2. Keep IgG/aTrem2 cells labeled 12H, 24H, 36H or 48H and annotated as Monocytes, MoMac1, MoMac2, Arg1_TAM, Acp5_TAM or Gpnmb_TAM. Normalize annotation spellings from the master (`Monocyte`, `Arg1 TAM`, etc.) to original annotation names. Keep the existing exact cohort and cell IDs; no new QC threshold removes cells in this rebuild.
3. Join `split_manifest.csv` by cell ID and validate treatment, mouse and hour. Training contains all 12H/36H cells and the training portion of 24H. Validation contains 105 IgG and 39 aTrem2 24H cells. Test contains all 80 IgG and 29 aTrem2 48H cells. The H5AD embeds these partitions.
4. Exclude only genes whose symbols begin **`ERCC-`** from the endogenous library denominator. Endogenous genes such as `Ercc4` remain included. The denominator includes all other endogenous genes, including genes that will not appear in the output panel.
5. For every cell, calculate `log1p(10000 × raw_gene_count / full_endogenous_library_count)` **before selecting genes**. Library normalization is cell-local and fits no statistic to validation/test cells. Adding whitelist genes does not change the normalized values of other genes.
6. On training myeloid cells only, count gene prevalence. HVG candidates must be detected in at least 10 training cells. Exclude mitochondrial genes, ribosomal Rpl/Rps genes and the 51 whitelist genes from this candidate list. These exclusions affect HVG candidacy, not the normalization denominator.
7. Rank candidates using Scanpy's Seurat normalized dispersion; choose exactly 1,000, with gene-symbol tie breaking. Append all 51 established whitelist genes, even if rare. This is **1,000 non-whitelist HVGs + 51 whitelist genes**, not an overlapping union whose final dimension varies.
8. Save the selected normalized matrix as X, selected raw integer counts as `layers['counts']`, raw full-library counts and panel fraction in obs, selection/prevalence statistics in var, and preprocessing provenance in uns.

The panel is selected jointly across the two treatments' training cells. It has not been fitted separately per treatment. Cell-level splits share mice and are not evidence of generalization to unseen mice.

## Stored checks and reproduction

- `build_myeloid_1051.py` is the complete executable builder. Run it with Python plus Scanpy, AnnData, NumPy, pandas and SciPy. Default paths are relative to the builder's directory; command-line overrides are available.
- `myeloid_1051_preprocessing.json` records hashes of the raw master, split manifest, builder and output H5AD, as well as versions and parameters.
- `myeloid_1051_gene_panel.csv` records each gene's role and training prevalence. Whitelist genes are excluded from the HVG ranking, so their HVG dispersion fields are intentionally unavailable, not failed calculations.
- `myeloid_1051_cohort_counts.csv` records the preserved group/partition counts.
- In this build the zero fraction is **94.84%**, the median cell has **50 detected panel genes**, and **no panel gene is entirely zero in training**. Compare with 618 entirely absent genes in the historical myeloid 3,051-gene panel. The dataset remains sparse.

The panel was fitted using training 36H cells. It is suitable for the existing 24H held-out-cell / 48H extrapolation experiment. A genuine 36H temporal extrapolation experiment must rebuild features and graphs using only training times through 24H; using this panel would introduce feature-selection information from 36H.

## Whitelist

Acp5, Adam8, C3, C5ar1, Ccl5, Cd274, Cd63, Cd72, Cd83, Clec4n, Creb1, Cx3cr1, Dpep2, Dusp1, Flt1, Fos, Hif1a, Ifi44, Ifit2, Ifit3b, Il18bp, Il1b, Irf7, Irf9, Junb, Msr1, Nfe2l2, Nfkb1, Nkg7, Nos2, Pdcd1lg2, Pgk1, Pirb, Pkm, Pmepa1, Rela, S100a11, Sat1, Spi1, Stat2, Stat3, Tagln2, Tgfb1, Tgfbr1, Tlr7, Trem2, Trib1, Vegfa, Vim, Zeb2, Zfp36.

This preserves the project's established panel additions. It does not assert that every gene is informative for every lineage or that every biological claim in the historical whitelist rationale has been independently validated here.
