# Data and preprocessing

## Source data and cohort checks

The input chain uses the q plates from the Zman-seq dataset. The source audit matched all 113 q plates, covering 43,392 cells and 52,634 genes per plate, to the raw archive by plate, well, and gene IDs. Counts and gene order matched exactly. The q27 metadata describes a separate Blood, Lung, and Gut subset on 51 different plates and was not used as a replacement q cohort. Three raw plates not represented in either metadata table were excluded.

The 12,705-cell model dataset matches the q-master cells labelled IgG or aTrem2 and assigned to 12H, 24H, 36H, or 48H. The active myeloid subset contains 3,517 cells across Monocytes, MoMac1, MoMac2, Arg1_TAM, Acp5_TAM, and Gpnmb_TAM. Annotation spelling changes in processed files are name normalization, not row reassignment. There are three mice per treatment. Cell-level splits retain cells from the same mice across partitions, so they do not test generalization to unseen mice.

## Active 1,051-gene dataset

The current input for notebooks 16 and 17 is `zman_myeloid_log1p_full_library_1000HVG_plus_51whitelist.h5ad`, with 3,517 cells and 1,051 genes. The executable builder is [`build_myeloid_1051.py`](../src/preprocessing/build_myeloid_1051.py). Full construction details are in [`PREPROCESSING_1051.md`](preprocessing/PREPROCESSING_1051.md). The historical reason for retaining the 51-gene whitelist is recorded in [`gene_whitelisting_justification.md`](preprocessing/gene_whitelisting_justification.md).

For each cell, raw counts are normalized by the full endogenous library, excluding only gene symbols beginning with `ERCC-`, then transformed as `log1p(10000 × count / library)`. Normalization happens before selecting the output panel. The builder joins the saved split manifest by cell ID and checks treatment, mouse, and hour against the source object.

The 1,000 HVGs are selected using training myeloid cells only. Candidates need detection in at least 10 training cells, and mitochondrial genes, ribosomal Rpl/Rps genes, and the 51 whitelist genes are excluded from HVG ranking. Scanpy's Seurat normalized dispersion is used, with gene-name tie-breaking. The 51 whitelist genes are appended after ranking, giving exactly 1,000 non-whitelist HVGs plus 51 whitelist genes. Raw counts for the selected panel are retained in `layers['counts']`.

The current panel has a 94.84% zero fraction, a median of 50 detected panel genes per cell, and no panel gene entirely absent from the training cells. The panel is fit using training cells at 12H, 24H, and 36H. The 24H validation cells and all 48H cells are excluded from HVG fitting. A true 24H-to-36H temporal extrapolation run would need a panel rebuilt without 36H cells.

The whitelist was retained from the earlier project panel while the HVGs were refit for the current training split. The rationale document describes the original marker and perturbation-response motivation. Its gene-specific biological statements should be checked against the cited paper before being used as publication claims.

The selected gene panel, cohort counts, preprocessing settings, and cell split are tracked under `data/`. The preprocessing JSON records hashes and software versions. The large H5AD and source files are in the [Google Drive folder](https://drive.google.com/drive/folders/1lSVJjLEME3UEe_dk8Suh-92lULKnANL4), listed in [`drive_upload_manifest.csv`](drive_upload_manifest.csv).

## Historical expression panels

Earlier notebooks use the historical 3,000/3,051-gene panels. The upstream audit found that their stored values were normalized by the retained 3,051-gene panel sum, not by the full endogenous library. The 3,000-gene file also has values that differ from its overlapping genes in the 3,051-gene file because the normalization denominator changes when the panel changes. Results across those historical panels and the new 1,051-gene panel are therefore not a controlled feature-only comparison.
