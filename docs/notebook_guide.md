# Notebook guide

This guide describes every notebook in `notebooks/`. The output column refers to saved outputs inside the notebook. Full run files and extracted tables may also be available in Drive or `results/summaries/`. Exact output counts and source filenames are in [`notebook_recovery_inventory.csv`](notebook_recovery_inventory.csv). The experiment results are summarized in [`experiment_chronology.md`](experiment_chronology.md) and [`results_summary.md`](results_summary.md).

## Exploratory analysis

| Notebook | What it does | Saved outputs |
|---|---|---|
| [`Zman_Analysis_final.ipynb`](../notebooks/eda/Zman_Analysis_final.ipynb) | Summarizes the full immune dataset, sparsity, cell-type composition, and biological context from the Zman-seq paper. | Yes |
| [`Zman_Dataset_Analysis_FINAL.ipynb`](../notebooks/eda/Zman_Dataset_Analysis_FINAL.ipynb) | Checks dataset dimensions, labels, QC, immune-cell composition, and composition differences across time and treatment. | Yes |
| [`Zman_EDA.ipynb`](../notebooks/eda/Zman_EDA.ipynb) | Explores the full and time-labeled AnnData objects, label counts, sparsity, detected genes, and count distributions. | Yes |
| [`Zman_seq_data_final.ipynb`](../notebooks/eda/Zman_seq_data_final.ipynb) | Audits the raw GEO archive and q/q27 metadata, including parsing, annotation, plate, well, and time-label checks. | Yes |

## Implementation and diagnostics

| Notebook | What it does | Saved outputs or result record |
|---|---|---|
| [`01_preprocess.ipynb`](../notebooks/implementation/01_preprocess.ipynb) | Historical preprocessing, HVG selection, and PCA feature generation for the initial flow-matching experiments. | No saved cell outputs in this copy. Later processed files and preprocessing records are available separately. |
| [`01b_Extract_PCA_Mappings.ipynb`](../notebooks/implementation/01b_Extract_PCA_Mappings.ipynb) | Extracts the PCA gene mappings and HVG names used to map modeled trajectories back to gene space. | No saved cell outputs in this copy. |
| [`02_train_and_evaluate.ipynb`](../notebooks/implementation/02_train_and_evaluate.ipynb) | Trains and evaluates the initial treatment-conditioned, PCA-space OT flow-matching model. | Yes |
| [`02_train_and_evaluate_50.ipynb`](../notebooks/implementation/02_train_and_evaluate_50.ipynb) | Runs the lower-dimensional PCA variant of the flow-matching experiment. | Yes |
| [`02_train_and_evaluate_50_TrajectoryNet.ipynb`](../notebooks/implementation/02_train_and_evaluate_50_TrajectoryNet.ipynb) | Tests a TrajectoryNet-style PCA model with kinetic-energy regularization. | Yes |
| [`03_train_and_evaluate_50_TrueNODE.ipynb`](../notebooks/implementation/03_train_and_evaluate_50_TrueNODE.ipynb) | Trains an integrated conditional Neural ODE on PCA-space data. | Yes |
| [`03b_train_and_evaluate_50_TrueNODE_Exact1to1.ipynb`](../notebooks/implementation/03b_train_and_evaluate_50_TrueNODE_Exact1to1.ipynb) | Tests the integrated NODE with exact one-to-one OT assignments. | Yes. The saved output includes a solver convergence warning recorded in the chronology. |
| [`04_PointOfNoReturn_Analysis.ipynb`](../notebooks/implementation/04_PointOfNoReturn_Analysis.ipynb) | Uses earlier trained models for simulated treatment-switch timing and point-of-no-return analysis. | Yes. The earlier PONR interpretation was later set aside. |
| [`05_ControlAffine_TrueNODE_Analysis.ipynb`](../notebooks/implementation/05_ControlAffine_TrueNODE_Analysis.ipynb) | Compares the earlier NODE with a control-affine NODE and analyzes treatment switching, sensitivity, and control behavior. | Yes |
| [`06_TrueNODE_Dynamic_Analysis.ipynb`](../notebooks/implementation/06_TrueNODE_Dynamic_Analysis.ipynb) | Analyzes model dynamics, including Jacobian stability, control response, and gene-level trajectory summaries. | Yes |
| [`07_VAE_Conditional_ODE.ipynb`](../notebooks/implementation/07_VAE_Conditional_ODE.ipynb) | Replaces fixed PCA coordinates with a VAE latent space and evolves latent states using a treatment-conditioned ODE. | Yes |
| [`07b_Myeloid_VAE_Conditional_ODE.ipynb`](../notebooks/implementation/07b_Myeloid_VAE_Conditional_ODE.ipynb) | Trains a myeloid-only, treatment-conditioned VAE-ODE with soft-OT sampled pseudo-pairs and an auxiliary paired endpoint loss. | Yes |
| [`08_Myeloid_VAE_Conditional_ODE.ipynb`](../notebooks/implementation/08_Myeloid_VAE_Conditional_ODE.ipynb) | Matched myeloid VAE-ODE experiment using population-level transport without sampled pair supervision. | Yes |
| [`09_Myeloid_Saved_Run_Diagnostics.ipynb`](../notebooks/implementation/09_Myeloid_Saved_Run_Diagnostics.ipynb) | Audits saved notebook 08 checkpoints, reconstruction, prediction spread, baseline metrics, and Sinkhorn behavior without retraining. | No notebook outputs. The diagnostics ZIP and extracted CSV summaries are available. |
| [`10_Myeloid_Energy_VAE_Conditional_ODE.ipynb`](../notebooks/implementation/10_Myeloid_Energy_VAE_Conditional_ODE.ipynb) | Trains a myeloid VAE-ODE with a population energy objective and prediction safeguards, then compares against baselines. | Yes. Full results are in the run 10 archive and summary folder. |
| [`11_Original07_Myeloid_LeakageFixed.ipynb`](../notebooks/implementation/11_Original07_Myeloid_LeakageFixed.ipynb) | Recreates notebook 07's objective family for the myeloid cohort with the revised split and evaluation setup. | Yes. Full results are in the run 11 archive and summary folder. |
| [`12_scNODE_Style_Treatment_Conditioned_Myeloid.ipynb`](../notebooks/implementation/12_scNODE_Style_Treatment_Conditioned_Myeloid.ipynb) | Adapts scNODE-style autoencoder pretraining and population matching to treatment-conditioned myeloid forecasting. | Yes. This is an adaptation, not an exact reproduction of the published benchmark. |
| [`13_SF2M_Exact_Geo_Myeloid_GeneSpace.ipynb`](../notebooks/implementation/13_SF2M_Exact_Geo_Myeloid_GeneSpace.ipynb) | Tests SF2M-style gene-space ODE/SDE models with exact and geodesic OT couplings. | Yes. Full results are in the run 13 archive and summary folder. |
| [`14_SF2M_Kinetic_Velocity_Myeloid.ipynb`](../notebooks/implementation/14_SF2M_Kinetic_Velocity_Myeloid.ipynb) | Adds kinetic velocity regularization and compares exact OT with geodesic OT at multiple epsilon settings. | Partial notebook output. The run 14 archive contains the full result tables and diagnostics. |
| [`15_Geo_OT_Pairing_Diagnostics.ipynb`](../notebooks/implementation/15_Geo_OT_Pairing_Diagnostics.ipynb) | Compares training-only geodesic OT costs and couplings across epsilon values. It does not train a neural model. | Yes. Full diagnostics are in the run 15 archive and summary folder. |
| [`16_Geo_ODE_Nonnegative_Support_1051.ipynb`](../notebooks/implementation/16_Geo_ODE_Nonnegative_Support_1051.ipynb) | Uses the current 1,051-gene panel to compare a Gaussian-bridge reference, unconstrained linear flow, boundary-regularized flow, and positive-rate model. | Yes. Full results are in the run 16 archive and summary folder. |
| [`17_Geo_Positive_Rates_Spread_Ablation.ipynb`](../notebooks/implementation/17_Geo_Positive_Rates_Spread_Ablation.ipynb) | Compares the notebook 16 positive-rate model with an added prediction-spread safeguard. | Partial output only. No complete result archive or final comparison table was recovered. |
