# Theory of ATCP++ compensation (ReLU MLPs) — what is proved, what is not

**Setup.** Hidden layer with post-ReLU activations `A ∈ R^{N×d}` on N training inputs, next-layer weights `W ∈ R^{m×d}`, bias `b`.
Keep set `K`, removed set `R`. Dense pre-activation `Z = A_K W_K^T + A_R W_R^T + 1 b^T`.
**Compensation** fits `(M, c)` by ridge: `min ||A_R − A_K M − 1 c^T||_F² + λ||M||_F²`, then sets
`W_K' = W_K + W_R M^T`, `b' = b + W_R c`. Every statement below is checked numerically in `tests/test_theory.py`.

**P1 (equivalence).** For λ→0, `(W_K', b')` equals the least-squares solution of `min ||[A_K 1](W_K'^T; b'^T) − Z||_F`, i.e. direct
least-squares reconstruction of the next layer's output from the survivors.
*Proof.* LS is linear in its target: `argmin ||A_K B − (A_K W_K^T + A_R W_R^T)|| = W_K^T + A_K^+ A_R W_R^T = W_K^T + M W_R^T`. ∎
**Consequence for novelty: the compensation is NOT new.** It is the reconstruction step of He et al. 2017 (ICCV, "Channel Pruning for
Accelerating Very Deep Neural Networks"); ThiNet (Luo et al. 2017) uses a diagonal-scaling special case. Do not claim it as a contribution.

**P2 (ordering).** On the training data, `||Δ_ridge||_F ≤ ||Δ_mean-only||_F ≤ ||Δ_plain||_F` where Δ is the next-layer pre-activation error
(ridge-compensated / mean-only compensated / plain removal). *Proof.* Plain = centred + N‖mean‖² (Pythagoras); the ridge objective at M=0 equals the
mean-only error, so the minimiser cannot be worse. ∎

**P3 (exactness).** If every removed activation is an affine combination of survivors on the data (`A_R = A_K M + 1c^T`; e.g. duplicated, positively
rescaled or dead neurons), compensation with λ=0 reproduces the layer output exactly. *Proof.* Residual is 0, so Δ = 0. ∎

**P4 (propagation).** Let `ε_l(x)` be layer l's local error with teacher-forced (dense) inputs and `W̃_j` the compensated weights. Then
`||z̃_L(x) − z_L(x)|| ≤ Σ_l (Π_{j>l} ||W̃_j||_2) ε_l(x)`.
*Proof.* ReLU is 1-Lipschitz and restriction to kept coordinates is non-expansive: `δ_l ≤ ||W̃_l||_2 δ_{l−1} + ε_l`; unroll. ∎ (loose: spectral norms.)

**P5 (selection objective).** Let `res_r` be the LS residual of removed neuron r and `w_r = ||W[:, r]||`. Then
`||Δ||_F ≤ Σ_{r∈R} w_r ||res_r||_F` (triangle inequality; each term is the rank-one `res_r W[:, r]^T`). The right side is exactly the sum of residual
norms of the **outgoing-weight-scaled** activation columns, which is what pivoted QR on `A·diag(w)` (our `qrw`) makes small: QR with column
pivoting is a rank-revealing factorisation whose trailing block bounds the residual of reconstructing the unselected columns (Gu & Eisenstat 1996 give
polynomial bounds for strong RRQR; the standard pivoting bound is weaker — verify exact constants before citing). This justifies the *outgoing-weight scaling*, which
ThiNet-style greedy selection achieves only heuristically.

## Not proved / limitations
- All bounds are **in-sample** (training activations). No population/generalisation bound; only an empirical remark (held-out error ≤ 3× in-sample in our test).
- Spectral-norm products in P4 can be very loose; they explain *why* errors compound, not tight numbers.
- Covers ReLU MLPs. CNN channels need the unfolded-patch formulation (same algebra) — untested here.
- Theory explains accuracy **right after pruning**. Under long fine-tuning its empirical benefit shrinks (see results).
- Optimality of QR selection is not claimed: it minimises a proxy, and ThiNet-greedy / OMP are statistically indistinguishable at ≥1 fine-tune epoch.
