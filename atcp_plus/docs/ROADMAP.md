# Roadmap
1. [x] MLP study: method, theory, 10 datasets, fair protocol, tests.
2. [ ] CNN: run `cnn/notebooks/ATCP_CNN_Colab.ipynb` on a Colab T4 (VGG-16 + ResNet-56, CIFAR-10/100). Send `atcp_results.zip` back, add to `docs/RESULTS_SUMMARY.md`.
3. [ ] Hardware: `cnn/deploy_bench.py` on Colab GPU + a laptop CPU (+ edge device if available).
4. [ ] Real-world application in `app/` (pruned model served on a low-cost device; plant-leaf disease is the suggested task).
5. [ ] Paper (`docs/PAPER_OUTLINE.md`): fair-comparison study of compensation-based pruning across retraining budgets.
6. [ ] Optional: compare against Jiang et al. 2018 (nonlinear reconstruction error) and DepGraph on the same protocol.
