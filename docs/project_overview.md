# Project overview

## Research question

The project models changes in myeloid-cell populations over Zman-seq sampling times under IgG and anti-TREM2 treatment. The models forecast later cell-expression distributions from earlier snapshots. The experiment does not track the same cells longitudinally.

## Cohort

The active myeloid cohort contains 3,517 cells annotated as Monocytes, MoMac1, MoMac2, Arg1_TAM, Acp5_TAM, or Gpnmb_TAM. The data include 12H, 24H, 36H, and 48H observations under both treatments. The base paper also studies NK-cell dysfunction. A separate NK-cell model remains unrun.

## Evaluation split

The 24H validation set contains 105 IgG and 39 aTrem2 cells. These are held-out cells at an observed time. The 48H test set contains 80 IgG and 29 aTrem2 cells. The 48H data were inspected during model development. There are three mice per treatment, and cell-level splits share mice.

## Current data version

Notebook 16 and 17 use the 1,051-gene panel. Earlier runs use the 3,051-gene panel. Their results should be tied to their respective dataset files and are not direct panel-controlled comparisons.
