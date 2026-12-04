# ATCP++ — collapse-safe neuron/channel pruning with functional compensation

Follow-up to the HNIS validity study in this repository. The HNIS paper found that the causal/chaos importance signal never beat plain
magnitude/L1/Taylor controls, and traced the two apparent wins to an allocator failure (small hidden layers collapsing to a handful of neurons).
**ATCP++ fixes that failure mode and asks a more useful question: how much can be recovered *without retraining*?**

## The method in one paragraph
For every layer: (1) rank neurons/channels by a reconstruction-oriented rule (pivoted QR on activations, columns scaled by outgoing-weight norm);
(2) keep a guaranteed minimum width per layer (the *floor*, 8 % of the layer, at least 2 units) so no layer can collapse;
(3) remove the rest and **re-express each removed unit's contribution through the survivors by ridge regression**, folded into the next layer's
weights and bias (*compensation*); (4) fine-tune with the same epoch budget as every baseline. No test data is used anywhere in design decisions.

## Status (read this first)
| Part | Status |
|---|---|
| MLP study, 10 datasets (6 development + 4 held-out), 20 fresh seeds each | code, tests and raw per-run results here (see `docs/RESULTS_SUMMARY.md`) |
| Theory (5 propositions, numerically verified, in-sample, MLP-only) | `docs/THEORY.md` + `mlp/tests/test_theory.py` |
| CNN extension (VGG-16 / ResNet-56, CIFAR-10/100, hardware benchmark) | **code complete and unit-tested on CPU; NOT yet run on a GPU / real CIFAR. No CNN result exists yet** (`cnn/`) |
| Real-world application | slot reserved in `app/` (nothing built yet) |

## What can and cannot be claimed
See `docs/HONEST_CLAIMS.md`. Short version: compensation (He et al. 2017, ThiNet 2017, Jiang et al. 2018) is **prior art**; what this study adds is a
fair-comparison protocol, the collapse-safe allocation, an analysis of the zero / low retraining regime, and honest negative results.

## Layout
```
atcp_plus/
├── mlp/          method (method.py), extra datasets (datasets_ext.py), runner, analysis/, scripts/, tests/, results/
├── cnn/          CNN pipeline (atcp_cnn package), Colab notebook, hardware benchmark, hand-off prompts, tests
├── docs/         PROTOCOL, THEORY, RELATED_WORK, HONEST_CLAIMS, SCALING_NOTE, RESULTS_SUMMARY, PAPER_OUTLINE, ROADMAP
└── app/          reserved for the real-world application (and your full-stack project)
```
Uses the repo's own `src/` (models, pruning baselines, training, evaluation) **unchanged**; nothing outside `atcp_plus/` (plus 4 CSVs in `data/`) is modified.

## Quick start (run from the repo root)
```bash
pip install -r requirements.txt pytest scipy
python -m pytest atcp_plus/mlp/tests -q                       # 33 tests, ~20 s
bash atcp_plus/mlp/scripts/run_heldout.sh pima                # one held-out dataset, ~5 min
bash atcp_plus/mlp/scripts/reproduce_all.sh                   # everything, ~2 h on one CPU core (no GPU needed)
bash atcp_plus/mlp/scripts/analyze_all.sh                     # regenerate every table / figure from results/<dataset>/*.csv
cd atcp_plus/cnn && bash smoke_test.sh                        # CNN pipeline check on synthetic data (1 min)
```

## Preprocessing note
All results use the repo's **train-only z-scoring** (`src/data.py`, leakage fix). Earlier exploratory runs used the legacy full-data scaling; they are kept
only as an audit trail in `mlp/results/legacy_scaling/`. See `docs/SCALING_NOTE.md`.
