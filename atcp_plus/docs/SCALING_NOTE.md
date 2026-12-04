# Note on preprocessing (why there is a `legacy_scaling/` folder)

The repository's `src/data.py` fits the z-score on the **training split only** (`PRUNING_LEAKY_SCALING=1` reproduces the old behaviour).
The first version of the ATCP++ experiments was run on a snapshot of the project that still standardised on the **full dataset before the split**
(mean/std computed with test rows included -- an unsupervised, usually small leak, but not acceptable for a paper).

What was done:
1. All ATCP++ code in this repo goes through the repo's `_standardize_split`, so it inherits the leak-free scaling automatically.
2. Every experiment reported in `docs/RESULTS_SUMMARY.md` was **re-run from scratch** under train-only scaling, with the same seeds and protocol.
3. The earlier runs are kept in `mlp/results/legacy_scaling/` purely as an audit trail (and for a sensitivity comparison); do not cite them.
4. The design-selection ("dev") rounds, which used validation splits carved from training data, were not repeated; they used the legacy scaling. Their
   conclusions were re-checked indirectly because the final and held-out runs reproduce the same qualitative picture (see RESULTS_SUMMARY).
