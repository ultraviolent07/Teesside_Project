# Open work

- Complete notebook 17 with all six runs and a final results archive. The downloaded notebook contains partial logs and has no final metrics table.
- Build the separate NK-cell model for the NK trajectory in the base paper.
- Run mouse-level or leave-one-mouse-out sensitivity analysis. There are three mice per treatment.
- Run a 24H-to-36H temporal extrapolation experiment with feature selection and OT graphs built without 36H data.
- Repair and test the SDE score/drift parameterization. Notebook 14's SDE forecasts have large spread and negative expression.
- Run further matched baseline and seed comparisons on a fixed panel and split.

The 48H cohort was inspected during development. Any claim based on it should state that it was not an untouched final test set.

The notebook 14 SDE needs a structural redesign before another full run. Its velocity and score output heads together span at most 514 directions in the 3,051-gene space, while isotropic Brownian noise acts in all 3,051 dimensions. A full-dimensional correction or a suitable denoiser parameterization should be tested on a small synthetic case first. This is separate from the nonnegative-expression issue.
