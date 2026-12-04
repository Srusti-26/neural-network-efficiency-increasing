# Handoff to Claude Code on a friend's laptop

Claude Code (terminal) is good at: setting up the environment, running tests, running the hardware benchmark on **this laptop's CPU**, and reviewing the code.
It is **not** the place to train VGG-16/ResNet-56 (no GPU): do that in Colab (`notebooks/ATCP_CNN_Colab.ipynb`) and copy the checkpoints here.

## What the laptop contributes
1. A second, independent run of the test-suite (reproducibility evidence: "tests pass on a different machine/OS").
2. Real **CPU latency / ONNX Runtime** numbers of dense vs pruned models on a different piece of hardware.
3. An independent code review (a fresh pair of eyes on `atcp_cnn/prune.py`).

## Step 0: get the files
- Unzip `atcp_cnn_package.zip` into a folder, e.g. `atcp`.
- From Google Drive `atcp_runs/` copy `ckpt/` and `ckpt_pruned/` into that folder (created by the Colab run; skip until Colab finished).

## Step 1: open a terminal in that folder and start Claude Code, then paste this prompt
```
You are helping me reproduce and benchmark a research project (ATCP++, CNN channel pruning). Read README_CNN.md first.

RULES: do not change any file under atcp_cnn/ or analyze_cnn.py or run_cnn.py without asking me; never touch the test split logic; never
invent numbers; if a command fails, show me the error and propose the smallest fix before applying it. Work on a git branch named laptop-run.

TASKS (stop after each, report briefly, wait for "go")
1. Create a virtual environment (python -m venv .venv; activate it), install CPU PyTorch from https://pytorch.org for this OS, then
   pip install -r requirements.txt (skip nvidia-ml-py if it fails). Print python/torch versions and the CPU model + core count.
2. Run: python -m pytest tests/ -q      (about 2-4 minutes on CPU). Report passed/failed counts. If anything fails, diagnose, do not edit tests.
3. Run: bash smoke_test.sh laptop_smoke   (Windows: use Git Bash or WSL). Report whether it prints SMOKE TEST PASSED.
4. If ckpt/ and ckpt_pruned/ exist: run
   python deploy_bench.py --arch vgg16 --classes 10 --dense ckpt/vgg16_cifar10_s0.pt --ckpt-dir ckpt_pruned --tag vgg16_cifar10 --devices cpu --batches 1 32 --iters 100 --out bench_laptop.csv
   (use resnet56 / cifar100 names for the other settings, --classes 100 for cifar100). Close other heavy programs first; plug in the charger.
   Then print a compact table: model, params, macs, size_mb, lat_ms_median (batch 1 and 32), speedup_vs_dense, onnx_cpu_ms_b1.
5. Code review: read atcp_cnn/prune.py and tell me (a) any bug you can demonstrate with a failing test or a short script, (b) any place where
   test-set information could leak into a decision, (c) anything unclear. Do not modify files; just report.
6. Write laptop_report.md containing: machine specs, python/torch versions, test results, smoke-test result, the benchmark table, review findings.

Finish by listing exactly which files I should send back: bench_laptop.csv and laptop_report.md.
```

## Step 2: send back
`bench_laptop.csv`, `laptop_report.md`, and the Colab `atcp_results.zip`. Then the combined tables can go into the paper/proposal report.

## Notes
- Windows: PowerShell works, but `smoke_test.sh` needs Git Bash or WSL.
- Apple Silicon / no NVIDIA: everything runs on CPU; latency numbers are only comparable to rows from the same machine.
- Do not compare laptop numbers with Colab GPU numbers: they are different hardware, report them as separate rows.
