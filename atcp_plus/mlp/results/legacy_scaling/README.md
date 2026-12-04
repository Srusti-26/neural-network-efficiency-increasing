# Legacy-scaling results (audit trail only -- do not cite)
Produced on a project snapshot that z-scored the FULL dataset before the train/test split. The repo's `src/data.py` now fits the scaler on the training
split only; all reported results were re-run under that preprocessing (see ../../../docs/SCALING_NOTE.md). `dev*` files are the validation-split design rounds
(seeds 1001-1010) that selected the final configuration; they were not repeated.
