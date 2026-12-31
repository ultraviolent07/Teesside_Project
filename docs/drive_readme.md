# Google Drive files

The project files are stored in the [Google Drive project folder](https://drive.google.com/drive/folders/1lSVJjLEME3UEe_dk8Suh-92lULKnANL4). The uploaded archive is named `Teesside_Project_Data_Models_Results.zip`.

## Archive contents

The ZIP contains three folders at its root.

```text
Data/
  source/
  processed/
  provenance/
Model_weights/
  historical/
  notebook_08/
Results/
```

`Data/source/` contains the raw GEO archive and annotated metadata. `Data/processed/` contains the master AnnData files and the historical and current expression panels. `Data/provenance/` contains the split manifest, cohort counts, selected gene panel, preprocessing record, and observation and variable tables.

`Model_weights/historical/` contains the earlier standalone checkpoints. `Model_weights/notebook_08/` contains the notebook 08 checkpoint archives. `Results/` contains the complete result ZIPs for diagnostics and notebooks 10 through 16. The run archives contain metrics and, where produced, checkpoints, predictions, training histories, and plots. No complete notebook 17 result ZIP was available.

The file names, sizes, checksums, and destinations are listed in [`drive_upload_manifest.csv`](drive_upload_manifest.csv).
