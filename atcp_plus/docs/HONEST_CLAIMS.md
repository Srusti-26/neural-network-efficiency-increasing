# What the evidence supports (and what it does not)

Numbers: `docs/RESULTS_SUMMARY.md` (generated) and `mlp/results/*master_comparison.md`. Setting: 10 datasets (6 development, 4 held-out), 20 fresh seeds each,
repo's train-only scaling, accuracy compared at equal realised compression. All wording below must stay consistent with those tables.

## Safe to claim
- **Zero or very little fine-tuning:** compensation-based pruning is far more accurate than magnitude / L1 / Taylor pruning on every dataset tested
  (0 epochs: all 24 development and all 16 held-out comparisons significant in our favour; gains of roughly +3 to +51 points).
- **Untuned baselines mislead:** raising the fine-tune learning rate lifts every baseline substantially; against baselines at the original lr 1e-3 the advantage is
  large and significant everywhere (e.g. 25 of 36 comparisons at 15 epochs), but this is partly a tuning effect.
- **The floor removes collapse:** at targets >= 90 %, ATCP++ collapses (>10 points below its own dense model) in under 1 % of development runs and 0 % of held-out runs,
  versus 8-14 % for lr-tuned layer-wise baselines and 24 % for lr-tuned flat baselines (RESULTS_SUMMARY section 5).

## Claim only with the caveat shown
- **Against baselines at their own best lr:** at 15 epochs the result is a win on Digits (+2.0 to +3.0), Wine, Sonar and Vehicle, a tie on Banknote and Ionosphere,
  and a small loss on Titanic, Breast Cancer, Pima and Spambase (none large, none significant at 15 epochs).
- **At 1-3 epochs against tuned baselines on the held-out sets:** 8 comparisons favour ATCP++, 6 favour the baselines (of 32): clear win on Vehicle, small significant losses on Spambase (and Pima at 3 epochs).
- **Selection rule:** QR selection beats magnitude / Taylor / L1 / random selection mainly at 0 epochs; against ThiNet-style selection the edge is about +1.6 (development) / +1.3 (held-out)
  points at 0 epochs and vanishes (slightly reversed on held-out) at 3 epochs.
- **Compensation:** decisive at 0 epochs (+18 points on development, +12 on held-out sets when removed), but after 1-3 epochs of fine-tuning it is mixed
  (held-out: one significant gain and one significant loss in each setting).

## Do not claim
- That the causal / chaos signal drives any gain, or that compensation is new (it is prior art: He et al. 2017, ThiNet 2017, Jiang et al. 2018).
- Anything about CNNs, ImageNet-scale models or hardware speed until `atcp_plus/cnn/` has been run (no CNN result exists yet).
- State-of-the-art or "beats all pruning methods" (no comparison against HRank / DepGraph / Jiang et al. on MLPs, and none on CNNs yet).
- Results from `mlp/results/legacy_scaling/` (old preprocessing; audit trail only).
