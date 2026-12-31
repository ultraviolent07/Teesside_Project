# Results summary

The CSV files under `results/summaries/` contain the recorded per-condition metrics. Values in this page are copied from downloaded notebook outputs or the corresponding result ZIPs.

## Paired and unpaired VAE-ODE runs

| Run | Hour | Treatment | Gene W2, baseline | Gene W2, prediction | Gene energy, baseline | Gene energy, prediction |
|---|---:|---|---:|---:|---:|---:|
| 07b paired | 24 | IgG | 38.288329 | 28.998454 | 1.341159 | 8.195752 |
| 07b paired | 24 | aTrem2 | 38.923506 | 30.013144 | 2.573592 | 8.806708 |
| 07b paired | 48 | IgG | 39.706500 | 31.547956 | 1.750863 | 16.039656 |
| 07b paired | 48 | aTrem2 | 40.343342 | 31.770303 | 3.286054 | 15.638385 |
| 08 unpaired | 24 | IgG | 38.288329 | 30.555550 | 1.341159 | 7.597559 |
| 08 unpaired | 24 | aTrem2 | 38.923506 | 30.822392 | 2.573592 | 7.783143 |
| 08 unpaired | 48 | IgG | 39.706500 | 36.362954 | 1.750863 | 23.396674 |
| 08 unpaired | 48 | aTrem2 | 40.343342 | 36.380685 | 3.286054 | 24.003594 |

The source tables, including gap-closed metrics and latent metrics, are in `results/summaries/outputs_from_downloaded_notebooks/07b_08_gene_population_metrics.csv`.

## Runs 10–16

The summary folders contain the metric tables, configurations, cohort counts, loss histories, and diagnostics selected from each available ZIP. Notebook 11's 24H ODE gene W2 values are 31.044551 for IgG and 32.526517 for aTrem2. Its energy statistics are 21.005340 and 24.010874. Notebook 12's 24H ODE gene W2 values are 28.866763 and 30.073887. Its energy statistics are 7.891873 and 9.513827.

Notebook 14's Geo epsilon 0.1 ODE 24H W2 values are 35.837203 for IgG and 38.127993 for aTrem2. Its 48H values are 45.346770 and 49.157820.

Notebook 16's validation energy ranking is in `results/summaries/results_16_support_1051_20261103_120305/validation_energy_ranking.csv`. The leading values are raw Gaussian reference 0.773831, raw linear CFM 0.797489, mean shift 0.812000, projected Gaussian reference 0.842082, and positive rates 1.056984.

Notebook 17 has no complete result table or result ZIP. Its saved notebook output includes partial training logs, including very large validation values in the seed 43 spread run.

## Expression support and SDE diagnostics

Notebook 14's saved Geo epsilon 0.1 ODE endpoint predictions contain negative values. Roughly 46–48% of entries are negative, with the fraction and magnitude larger at 48H. Nearly all negatives are at genes with zero source expression. Clipping predictions at zero reduced W1/W2 in the tested comparisons but did not consistently improve energy distance, so clipping was kept as a diagnostic rather than treated as a validated model fix.

Notebook 16 tested nonnegative-support approaches on the 1,051-gene panel. Positive production/decay rates produced nonnegative predictions by construction. Its validation energy ranking and the other metric tables are in the run 16 summary folder. Notebook 17's added spread penalty has only partial logs, so it has no complete run-level comparison.

The notebook 14 SDE also has a structural dimensionality issue. The trained velocity and score heads each map from 256 hidden units to 3,051 genes, so their joint output directions span at most 514 dimensions. The SDE adds Brownian noise in all 3,051 dimensions. The diagnostic found that most noise directions have no matching drift/score correction, consistent with the very large SDE forecast spread. More training or a different OT epsilon does not remove this rank limitation.
