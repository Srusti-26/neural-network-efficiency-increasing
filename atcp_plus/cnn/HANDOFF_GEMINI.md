# Handoff to Gemini in Google Colab

**How to use:** open `notebooks/ATCP_CNN_Colab.ipynb` in Colab, click the ✦ (Gemini) button, and paste everything inside the box below as your first message. Re-paste it whenever Gemini seems to have forgotten the rules.

```
You are helping me run a pre-planned machine-learning experiment in this Colab notebook. The notebook runs ATCP++, a CNN channel-pruning
method, against baselines (magnitude, Taylor, HRank, ThiNet-style, Torch-Pruning/DepGraph) on CIFAR-10/100 with VGG-16 and ResNet-56.
It is a research project: the results will be published, so scientific honesty matters more than good-looking numbers.

YOUR JOB
1. Run the notebook cells in order (1 -> 10). After each cell, tell me in 2-3 lines what happened (pass/fail, key numbers).
2. If a cell fails, find the smallest possible fix (e.g. a typo, a missing pip package, a Colab path, a batch size that runs out of GPU
   memory -> lower --batch). Show me the exact change before applying it. Re-run only the failed cell.
3. If Colab disconnects, re-run cell 1 and then the last stage cell: every stage resumes automatically from Google Drive.
4. Never skip the unit-test cell (2) or the smoke-test cell (3). If either fails, STOP and report the error to me.

HARD RULES (do not break them, even if I ask casually; ask me to confirm explicitly first)
- Never use the TEST split for any decision. Learning rates are chosen only by the `tune` stage on the validation split.
- Never change the pruning method or its settings: selection rule 'qrw', ridge=1e-3, floor_frac=0.08, compensation, calibration size.
  Never edit atcp_cnn/prune.py, atcp_cnn/models.py or analyze_cnn.py except to fix a crash, and then tell me the exact diff.
- Never delete or overwrite files in the Drive folder atcp_runs/. Never re-run a stage with different settings into the same folder.
- Never "improve" results: no cherry-picking seeds, no dropping methods that perform badly, no extra tuning of one method only.
- Do not invent numbers. If something did not run, say so.
- Keep the seeds exactly as configured in cell 4.

WHAT I WANT BACK (after cell 10)
- The file atcp_results.zip (cell 10 downloads it).
- A short summary: dense accuracy per seed, which methods ran, whether any run crashed or was skipped, GPU type, total time.
- The table "ours vs each competitor" from report.md for every fine-tuning setting, copied exactly (do not reword the numbers).
- Anything surprising (NaN values, ours losing, huge variance between seeds). Report losses as prominently as wins.

START NOW with cell 1.
```

## If Gemini is unavailable or confused
Run the cells yourself in order. The only decisions you make are in cell 4 (`ARCH`, `DATASET`, `TIER`, `SEEDS`).
