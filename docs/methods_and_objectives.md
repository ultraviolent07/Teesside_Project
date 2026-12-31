# Methods and objectives

This file lists the model forms used in the notebook sequence. Implementation details and configuration values are in each notebook and its run archive.

| Notebook | Model or procedure | Main training objective or operation |
|---|---|---|
| 02 and 02_50 | PCA-space flow-matching variants | Regress a vector field to velocities formed from OT endpoints. |
| 02_TrajectoryNet | TrajectoryNet-style PCA model | Learns time-dependent transport from sampled trajectories and a score term. |
| 03 and 03b | Integrated conditional Neural ODE in PCA space | Integrate the vector field to endpoint times. 03b uses exact one-to-one OT assignments. |
| 04–06 | PONR, control-affine, and dynamical analyses | Evaluate switch-time simulations, model stability, and treatment-response summaries from earlier NODE checkpoints. |
| 07 | VAE with conditional Neural ODE | Encodes expression, evolves latent states, and decodes predictions. The saved run used the 3,000-HVG file. |
| 07b | Treatment-conditioned myeloid VAE-ODE with OT pairing | Pretrains the VAE, then jointly trains encoder, decoder, and vector field. Adds paired endpoint MSE using sampled OT pairs. |
| 08 | Treatment-conditioned myeloid VAE-ODE without sampled pair MSE | Uses population-level transport loss with VAE reconstruction and regularization terms during joint training. |
| 09 | Saved-run diagnostics for 08 | Measures reconstruction, prediction spread, baseline metrics, and Sinkhorn iteration behavior. |
| 10 | Energy-focused VAE-ODE variant | VAE pretraining and joint ODE training with population, reconstruction, KL, variance, and energy-related objectives. See the notebook config and result ZIP for exact weights. |
| 11 | Original07-style VAE-ODE on the myeloid split | Reuses the original objective family with the corrected split construction and myeloid cohort. |
| 12 | scNODE-style treatment-conditioned adaptation | VAE pretraining followed by joint training with gene-space population matching and latent dynamics loss. |
| 13 | SF2M-style gene-space ODE and SDE | Flow-matching and score-regression losses with exact OT or Geo couplings. |
| 14 | Notebook 13 variants with kinetic velocity penalty | Adds a squared velocity penalty and compares Geo epsilon 0.1 and 2 with exact OT. |
| 15 | Geo OT diagnostics | Builds training-only heat-kernel/geodesic costs and compares balanced entropic couplings across epsilon values. No neural model is trained. |
| 16 | Gene-space nonnegative support comparison | Compares Gaussian reference, unconstrained linear CFM, boundary penalty with projection, and positive production/decay rates. |
| 17 | Positive-rate spread ablation | Compares positive-rate control with an added prediction-spread hinge. The saved run is incomplete. |

For a coupling matrix, epsilon controls the entropic smoothing in Sinkhorn OT. Smaller values concentrate mass on lower-cost pairs. Larger values distribute mass more broadly. The notebook 15 diagnostic and the run 16 coupling CSVs record the values and convergence checks used here.

## Scope and interpretation

The data are cross-sectional time-stamped snapshots. OT couplings and sampled pairs are computational transport relationships, not observed cell lineages. The primary model is myeloid-focused and keeps IgG and aTrem2 trajectories separate. A distinct NK trajectory model was not run.

[ZmanR](https://github.com/kenxie7/ZmanR) and [CellDyc](https://github.com/hsinring/celldyc) are related analyses of time-resolved single-cell data, but they do not implement the same evaluation task as these notebooks. ZmanR aggregates cells into metacells and smooths timestamp-based trajectories. CellDyc learns time and local direction signals from neighborhood structure. Neither result is a directly comparable held-out 48H population-forecast metric for this project.

The 24H evaluation is interpolation to held-out cells at an observed hour. The complete 48H cohort is used for extrapolation evaluation, but it was inspected during project development and is not an untouched final test set. In particular, the aTrem2 48H myeloid target contains 29 cells. Interpret cell-level scores with that sample size and the three-mice-per-treatment design in mind.
