# Experimental protocol (declared before the confirmatory runs)

**Data.** Stratified 80/20 split (`random_state=42`), z-score fitted on the training split only (repo preprocessing). Architecture `[64, 32]` hidden units
(repo defaults for the original datasets), one fixed rule for all new datasets: no per-dataset tuning.
- Development datasets (used while designing the method): Titanic, Breast Cancer (Diagnostic), Banknote, Sonar, Wine, Digits.
- **Held-out datasets** (never used for any decision): Pima Indians Diabetes, Vehicle Silhouettes, Ionosphere, Spambase.

**Seeds.** Dev rounds: 1001-1010 (validation split carved from TRAIN data only). Confirmatory: 200-219 (development datasets), 300-319 (zero/low-retraining runs),
400-419 (held-out datasets). Each seed reuses the repo's training recipe for the dense model (Adam, 1e-3, 40 epochs).

**Design decisions (validation only).** floor 8 % (min 2 units), uniform allocation, one-shot pruning, ridge 1e-3, no distillation, fine-tune lr x16 for ATCP++.
Tried and dropped: sensitivity-aware allocation, 3-step iterative pruning, distillation, lower learning rates, OMP/greedy selection variants (no consistent gain).

**Fairness rule.** Every baseline is also evaluated at its validation-optimal fine-tune learning rate (x32); baselines at the original lr 1e-3 are reported separately.
All methods get the same fine-tune epoch budget (15 epochs, or 0/1/3 in the low-retraining regime).

**Comparison.** Accuracy interpolated at equal *realised* parameter reduction (grid 85/90/93/95 % for the high-compression family, 50-80 % for the low family).
Paired two-sided Wilcoxon over seeds, Holm correction within each pre-declared family. W/T/L, mean and median differences are reported.

**Rules that were followed.** Test split used only for final numbers. No seed or method dropped. Every result reported including ties and losses.
