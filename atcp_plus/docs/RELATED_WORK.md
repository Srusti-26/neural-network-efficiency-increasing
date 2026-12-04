# Related work and honest positioning

| Work | Relation to ATCP++ |
|---|---|
| He, Zhang, Sun, *Channel Pruning for Accelerating Very Deep Neural Networks*, ICCV 2017 | Least-squares reconstruction of the next layer's output after channel selection (LASSO). **ATCP++'s compensation is mathematically this reconstruction** (docs/THEORY.md, P1). Not a contribution. |
| Luo, Wu, Lin, *ThiNet*, ICCV 2017 | Greedy selection by next-layer reconstruction error + least-squares rescaling. Implemented here as a competitor (`ctl_thinet_lr16`, `thinet+ridge`). |
| Jiang, Li, Qian, Tang, *Efficient DNN Neuron Pruning by Minimizing Layer-wise Nonlinear Reconstruction Error*, IJCAI 2018 | Layer-wise pruning that minimises the **nonlinear** reconstruction error; neuron sensitivity = (incoming-weight energy) x (outgoing-weight energy), close in spirit to our outgoing-weight scaling. **Must be cited and compared against in any paper.** Not re-implemented here. |
| Häusner, *A comparative evaluation of pruning techniques for ANNs*, B.Sc. thesis, Passau 2019 | Finds class-blind magnitude pruning hard to beat, iterative > single-shot, layers differ in redundancy. Supports reporting strong simple baselines honestly. |
| Li et al. 2017 (filter L1), Molchanov et al. 2017 (Taylor), Lin et al. 2020 (HRank), Fang et al. 2023 (DepGraph), Han et al. 2015, Frankle & Carbin 2019 | Baselines / background. Verify author lists, venues, years before submission. |

References verified against the sources in this project: He 2017 and ThiNet (searched), Jiang 2018 and Häusner 2019 (read in full). The rest are cited from memory: check them.

What is left that is ours: the fair-comparison protocol (validation-only tuning, fresh seeds, baselines at their own best lr), the collapse-safe floor, the
weighted rank-revealing selection with an explicit error bound, and the systematic study of the zero / low retraining regime.
