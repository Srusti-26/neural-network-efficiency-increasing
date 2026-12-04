# ATCP++ — final comparison (test splits, 10 seeds)

All accuracies are TEST accuracy; curves are interpolated at **realised** parameter reduction. Differences are in accuracy points (ATCP++ minus competitor), paired by seed.


## PRIMARY — HIGH compression (85–95 % realised params reduction), vs baselines

| dataset | vs | n | mean diff | median | W/T/L | Wilcoxon p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise | 10 | +0.01 | +0.20 | 6/0/4 | 0.695 | 1.000 |
| titanic | l1norm_layerwise | 10 | -0.20 | -0.19 | 5/0/5 | 0.846 | 1.000 |
| titanic | taylor_layerwise | 10 | +1.22 | +0.39 | 6/0/4 | 0.232 | 1.000 |
| titanic | magnitude | 10 | -0.54 | -0.50 | 4/0/6 | 0.322 | 1.000 |
| titanic | l1norm | 10 | -0.60 | -0.66 | 4/0/6 | 0.375 | 1.000 |
| titanic | taylor | 10 | +0.47 | +0.21 | 5/0/5 | 0.695 | 1.000 |
| breast_cancer | magnitude_layerwise | 10 | +7.20 | +1.45 | 6/0/4 | 0.193 | 1.000 |
| breast_cancer | l1norm_layerwise | 10 | +2.25 | +0.53 | 6/0/4 | 0.770 | 1.000 |
| breast_cancer | taylor_layerwise | 10 | +1.03 | -0.66 | 4/0/6 | 0.557 | 1.000 |
| breast_cancer | magnitude | 10 | +12.50 | +7.09 | 8/0/2 | 0.014 | 0.260 |
| breast_cancer | l1norm | 10 | +7.76 | +3.13 | 7/0/3 | 0.064 | 1.000 |
| breast_cancer | taylor | 10 | +8.96 | +1.45 | 6/0/4 | 0.160 | 1.000 |
| banknote | magnitude_layerwise | 10 | +0.71 | +0.52 | 9/0/1 | 0.006 | 0.123 |
| banknote | l1norm_layerwise | 10 | +0.23 | +0.10 | 7/0/3 | 0.105 | 1.000 |
| banknote | taylor_layerwise | 10 | +0.84 | +0.47 | 10/0/0 | 0.002 | 0.059 |
| banknote | magnitude | 10 | +0.68 | +0.30 | 10/0/0 | 0.002 | 0.059 |
| banknote | l1norm | 10 | +0.23 | +0.20 | 9/0/1 | 0.014 | 0.260 |
| banknote | taylor | 10 | +0.07 | +0.05 | 7/1/2 | 0.094 | 1.000 |
| sonar | magnitude_layerwise | 10 | +1.49 | +1.12 | 8/0/2 | 0.131 | 1.000 |
| sonar | l1norm_layerwise | 10 | +0.19 | -0.61 | 4/0/6 | 1.000 | 1.000 |
| sonar | taylor_layerwise | 10 | +5.41 | +4.35 | 10/0/0 | 0.002 | 0.059 |
| sonar | magnitude | 10 | +3.12 | +1.85 | 7/0/3 | 0.105 | 1.000 |
| sonar | l1norm | 10 | +2.68 | +2.39 | 8/0/2 | 0.064 | 1.000 |
| sonar | taylor | 10 | +8.83 | +6.11 | 9/0/1 | 0.010 | 0.195 |
| wine | magnitude_layerwise | 10 | +37.05 | +35.59 | 10/0/0 | 0.002 | 0.059 |
| wine | l1norm_layerwise | 10 | +31.99 | +32.14 | 10/0/0 | 0.002 | 0.059 |
| wine | taylor_layerwise | 10 | +20.90 | +19.15 | 10/0/0 | 0.002 | 0.059 |
| wine | magnitude | 10 | +19.04 | +19.21 | 9/0/1 | 0.004 | 0.090 |
| wine | l1norm | 10 | +13.89 | +11.39 | 9/0/1 | 0.004 | 0.090 |
| wine | taylor | 10 | +24.44 | +20.45 | 10/0/0 | 0.002 | 0.059 |

**Significant after Holm (<0.05): 0 of 30.**

## SECONDARY — LOW/MID compression (50–80 %), vs baselines

| dataset | vs | n | mean diff | median | W/T/L | Wilcoxon p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise | 10 | -1.06 | -1.44 | 1/0/9 | 0.010 | 0.225 |
| titanic | l1norm_layerwise | 10 | -0.77 | -1.07 | 1/0/9 | 0.084 | 1.000 |
| titanic | taylor_layerwise | 10 | -0.24 | -0.40 | 4/0/6 | 0.193 | 1.000 |
| titanic | magnitude | 10 | -0.66 | -0.58 | 1/0/9 | 0.004 | 0.109 |
| titanic | l1norm | 10 | -0.52 | -0.69 | 2/0/8 | 0.049 | 0.977 |
| titanic | taylor | 10 | -0.41 | -0.60 | 3/0/7 | 0.160 | 1.000 |
| breast_cancer | magnitude_layerwise | 10 | -0.09 | -0.52 | 2/0/8 | 0.275 | 1.000 |
| breast_cancer | l1norm_layerwise | 10 | -0.66 | -0.90 | 2/0/8 | 0.027 | 0.602 |
| breast_cancer | taylor_layerwise | 10 | -0.65 | -0.55 | 0/0/10 | 0.002 | 0.059 |
| breast_cancer | magnitude | 10 | -0.65 | -0.62 | 1/0/9 | 0.006 | 0.146 |
| breast_cancer | l1norm | 10 | -0.74 | -0.74 | 1/0/9 | 0.006 | 0.146 |
| breast_cancer | taylor | 10 | +1.32 | -0.40 | 4/0/6 | 1.000 | 1.000 |
| banknote | magnitude_layerwise | 10 | +0.01 | +0.00 | 1/9/0 | 1.000 | 1.000 |
| banknote | l1norm_layerwise | 10 | +0.00 | +0.00 | 0/10/0 | 1.000 | 1.000 |
| banknote | taylor_layerwise | 10 | +0.10 | +0.05 | 6/4/0 | 0.031 | 0.656 |
| banknote | magnitude | 10 | +0.00 | +0.00 | 2/8/0 | 0.500 | 1.000 |
| banknote | l1norm | 10 | +0.00 | +0.00 | 0/10/0 | 1.000 | 1.000 |
| banknote | taylor | 10 | +0.00 | +0.00 | 0/10/0 | 1.000 | 1.000 |
| sonar | magnitude_layerwise | 10 | -0.35 | -0.85 | 4/0/6 | 0.375 | 1.000 |
| sonar | l1norm_layerwise | 10 | -0.41 | -0.66 | 3/0/7 | 0.322 | 1.000 |
| sonar | taylor_layerwise | 10 | +1.52 | +1.40 | 9/0/1 | 0.004 | 0.109 |
| sonar | magnitude | 10 | -0.55 | -1.10 | 3/0/7 | 0.322 | 1.000 |
| sonar | l1norm | 10 | -0.32 | -0.94 | 3/0/7 | 0.625 | 1.000 |
| sonar | taylor | 10 | +1.83 | +1.11 | 8/0/2 | 0.064 | 1.000 |
| wine | magnitude_layerwise | 10 | +24.61 | +22.39 | 10/0/0 | 0.002 | 0.059 |
| wine | l1norm_layerwise | 10 | +21.74 | +18.07 | 9/0/1 | 0.004 | 0.109 |
| wine | taylor_layerwise | 10 | +1.68 | +1.96 | 8/0/2 | 0.084 | 1.000 |
| wine | magnitude | 10 | -0.32 | -0.59 | 3/1/6 | 0.570 | 1.000 |
| wine | l1norm | 10 | -0.60 | -0.69 | 3/0/7 | 0.160 | 1.000 |
| wine | taylor | 10 | +1.90 | -0.16 | 4/0/6 | 0.846 | 1.000 |

**Significant after Holm (<0.05): 0 of 30.**

## ABLATIONS & CONTROLS — HIGH compression

| dataset | vs | n | mean diff | median | W/T/L | Wilcoxon p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | atcp_plus_nocomp | 10 | +2.25 | +1.39 | 7/0/3 | 0.037 | 1.000 |
| titanic | atcp_plus_nofloor | 10 | +0.01 | +0.00 | 4/3/3 | 0.672 | 1.000 |
| titanic | plus_magnitude | 10 | -0.64 | -0.38 | 3/0/7 | 0.160 | 1.000 |
| titanic | plus_random | 10 | -0.11 | -0.06 | 5/0/5 | 0.846 | 1.000 |
| titanic | atcp_plus_causal | 10 | +0.07 | +0.12 | 7/0/3 | 0.557 | 1.000 |
| titanic | atcp_plus_full | 10 | +0.02 | +0.58 | 6/0/4 | 0.557 | 1.000 |
| titanic | atcp_plus_distill | 10 | -0.25 | -0.22 | 4/0/6 | 0.375 | 1.000 |
| breast_cancer | atcp_plus_nocomp | 10 | +5.82 | -0.05 | 5/0/5 | 0.770 | 1.000 |
| breast_cancer | atcp_plus_nofloor | 10 | -0.01 | +0.00 | 2/6/2 | 1.000 | 1.000 |
| breast_cancer | plus_magnitude | 10 | +0.43 | -0.47 | 4/0/6 | 1.000 | 1.000 |
| breast_cancer | plus_random | 10 | -0.11 | -0.51 | 3/0/7 | 0.695 | 1.000 |
| breast_cancer | atcp_plus_causal | 10 | +0.31 | -0.36 | 4/0/6 | 1.000 | 1.000 |
| breast_cancer | atcp_plus_full | 10 | +0.08 | -0.33 | 4/0/6 | 1.000 | 1.000 |
| breast_cancer | atcp_plus_distill | 10 | +0.39 | +0.18 | 9/0/1 | 0.004 | 0.133 |
| banknote | atcp_plus_nocomp | 10 | +0.11 | +0.10 | 9/0/1 | 0.006 | 0.188 |
| banknote | atcp_plus_nofloor | 10 | -0.00 | +0.00 | 1/8/1 | 1.000 | 1.000 |
| banknote | plus_magnitude | 10 | -0.02 | +0.00 | 3/4/3 | 0.438 | 1.000 |
| banknote | plus_random | 10 | +0.06 | +0.00 | 4/4/2 | 0.156 | 1.000 |
| banknote | atcp_plus_causal | 10 | -0.03 | +0.00 | 3/3/4 | 0.297 | 1.000 |
| banknote | atcp_plus_full | 10 | +0.03 | +0.00 | 4/4/2 | 0.688 | 1.000 |
| banknote | atcp_plus_distill | 10 | +0.01 | +0.00 | 3/7/0 | 0.250 | 1.000 |
| sonar | atcp_plus_nocomp | 10 | +7.80 | +4.21 | 9/1/0 | 0.004 | 0.133 |
| sonar | atcp_plus_nofloor | 10 | +0.04 | +0.00 | 2/7/1 | 1.000 | 1.000 |
| sonar | plus_magnitude | 10 | -1.50 | -0.69 | 4/0/6 | 0.193 | 1.000 |
| sonar | plus_random | 10 | +0.91 | +1.35 | 6/0/4 | 0.492 | 1.000 |
| sonar | atcp_plus_causal | 10 | +0.09 | -0.20 | 5/0/5 | 0.846 | 1.000 |
| sonar | atcp_plus_full | 10 | -1.52 | -1.50 | 4/0/6 | 0.322 | 1.000 |
| sonar | atcp_plus_distill | 10 | -0.84 | -0.79 | 2/2/6 | 0.078 | 1.000 |
| wine | atcp_plus_nocomp | 10 | +24.23 | +24.39 | 10/0/0 | 0.002 | 0.068 |
| wine | atcp_plus_nofloor | 10 | +0.00 | +0.00 | 0/10/0 | 1.000 | 1.000 |
| wine | plus_magnitude | 10 | -2.01 | -1.70 | 3/0/7 | 0.275 | 1.000 |
| wine | plus_random | 10 | +3.72 | +5.46 | 7/0/3 | 0.193 | 1.000 |
| wine | atcp_plus_causal | 10 | -1.24 | -0.92 | 4/0/6 | 0.361 | 1.000 |
| wine | atcp_plus_full | 10 | -1.38 | -0.75 | 5/0/5 | 0.311 | 1.000 |
| wine | atcp_plus_distill | 10 | +0.00 | +0.00 | 3/5/2 | 1.000 | 1.000 |

**Significant after Holm (<0.05): 0 of 35.**

## Mean accuracy (%) at realised params reduction, per dataset


**titanic**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 79.9 | 79.0 | 79.0 | 79.1 |
| atcp_plus_nocomp | 79.7 | 80.0 | 78.3 | 72.9 |
| atcp_plus_nofloor | 79.9 | 79.0 | 79.0 | 79.0 |
| plus_magnitude | 79.6 | 79.8 | 80.1 | 79.2 |
| plus_random | 79.5 | 79.2 | 79.2 | 79.0 |
| atcp_plus_causal | 79.9 | 79.5 | 79.2 | 78.4 |
| atcp_plus_full | 79.3 | 78.9 | 79.2 | 78.6 |
| atcp_plus_distill | 79.6 | 79.2 | 79.3 | 79.3 |
| magnitude_layerwise | 80.4 | 81.2 | 79.9 | 76.8 |
| l1norm_layerwise | 80.5 | 80.3 | 79.7 | 77.9 |
| taylor_layerwise | 79.9 | 79.6 | 79.1 | 74.6 |
| magnitude | 80.4 | 80.3 | 80.1 | 78.4 |
| l1norm | 80.2 | 80.1 | 80.3 | 78.4 |
| taylor | 80.0 | 80.1 | 79.6 | 76.4 |
| random | 80.3 | 80.8 | 79.7 | 76.7 |

**breast_cancer**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 98.3 | 97.3 | 96.5 | — |
| atcp_plus_nocomp | 98.5 | 94.6 | 90.5 | — |
| atcp_plus_nofloor | 98.3 | 97.3 | 96.5 | 94.4 |
| plus_magnitude | 98.3 | 97.8 | 96.0 | — |
| plus_random | 98.0 | 97.7 | 96.6 | — |
| atcp_plus_causal | 98.1 | 97.6 | 96.1 | — |
| atcp_plus_full | 98.0 | 97.8 | 96.8 | — |
| atcp_plus_distill | 97.9 | 96.9 | 96.1 | — |
| magnitude_layerwise | 98.5 | 96.3 | 92.4 | — |
| l1norm_layerwise | 98.4 | 98.4 | 97.6 | — |
| taylor_layerwise | 98.4 | 98.3 | 97.4 | — |
| magnitude | 98.7 | 97.9 | 82.6 | 71.3 |
| l1norm | 98.7 | 98.1 | 88.5 | 77.7 |
| taylor | 98.5 | 90.6 | 89.7 | 83.2 |
| random | 98.6 | 97.0 | 80.4 | 66.8 |

**banknote**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 100.0 | 100.0 | 100.0 | 99.8 |
| atcp_plus_nocomp | 100.0 | 100.0 | 100.0 | 99.4 |
| atcp_plus_nofloor | 100.0 | 100.0 | 100.0 | 99.8 |
| plus_magnitude | 100.0 | 100.0 | 100.0 | 99.9 |
| plus_random | 100.0 | 100.0 | 100.0 | 99.6 |
| atcp_plus_causal | 100.0 | 100.0 | 100.0 | 99.9 |
| atcp_plus_full | 100.0 | 100.0 | 100.0 | 99.8 |
| atcp_plus_distill | 100.0 | 100.0 | 100.0 | 99.8 |
| magnitude_layerwise | 100.0 | 100.0 | 99.4 | 98.6 |
| l1norm_layerwise | 100.0 | 100.0 | 99.9 | 99.3 |
| taylor_layerwise | 100.0 | 99.6 | 99.1 | 98.9 |
| magnitude | 100.0 | 100.0 | 99.5 | 98.5 |
| l1norm | 100.0 | 100.0 | 99.9 | 99.2 |
| taylor | 100.0 | 100.0 | 100.0 | 99.6 |
| random | 100.0 | 99.9 | 98.6 | 97.3 |

**sonar**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 86.0 | 84.6 | 82.5 | — |
| atcp_plus_nocomp | 85.6 | 81.6 | 74.3 | — |
| atcp_plus_nofloor | 86.0 | 84.6 | 82.4 | 78.0 |
| plus_magnitude | 86.5 | 85.2 | 84.0 | — |
| plus_random | 85.8 | 85.0 | 81.5 | — |
| atcp_plus_causal | 86.9 | 85.3 | 82.4 | — |
| atcp_plus_full | 87.0 | 85.6 | 83.5 | — |
| atcp_plus_distill | 86.7 | 85.5 | 83.3 | — |
| magnitude_layerwise | 86.2 | 84.8 | 82.4 | — |
| l1norm_layerwise | 86.6 | 85.1 | 84.9 | — |
| taylor_layerwise | 85.2 | 81.7 | 79.3 | — |
| magnitude | 86.1 | 85.7 | 79.6 | 66.7 |
| l1norm | 86.5 | 85.2 | 80.3 | 67.7 |
| taylor | 85.2 | 80.6 | 74.1 | 61.9 |
| random | 86.0 | 82.8 | 78.5 | 67.3 |

**wine**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 96.5 | 97.2 | 95.0 | 88.7 |
| atcp_plus_nocomp | 95.5 | 91.5 | 72.4 | 55.1 |
| atcp_plus_nofloor | 96.5 | 97.2 | 95.0 | 88.7 |
| plus_magnitude | 96.5 | 97.0 | 95.2 | 93.7 |
| plus_random | 96.4 | 95.9 | 93.7 | 81.2 |
| atcp_plus_causal | 97.1 | 96.9 | 95.7 | 91.3 |
| atcp_plus_full | 97.3 | 96.5 | 94.9 | 92.6 |
| atcp_plus_distill | 96.7 | 97.2 | 95.0 | 88.7 |
| magnitude_layerwise | 72.1 | 65.7 | 57.8 | 50.2 |
| l1norm_layerwise | 75.8 | 68.0 | 64.4 | 54.2 |
| taylor_layerwise | 97.6 | 88.7 | 79.7 | 55.9 |
| magnitude | 97.9 | 95.7 | 78.0 | 60.8 |
| l1norm | 97.7 | 96.6 | 86.4 | 63.3 |
| taylor | 95.2 | 93.3 | 72.6 | 55.0 |
| random | 96.3 | 94.3 | 77.1 | 56.3 |

## Collapse rate (test acc > 10 pts below its own dense model), targets ≥ 90 %, all datasets/seeds

| method | collapse % |
|---|---|
| plus_magnitude | 3.3 |
| atcp_plus_full | 5.3 |
| atcp_plus_causal | 7.3 |
| atcp_plus_distill | 10.0 |
| atcp_plus | 13.3 |
| plus_random | 16.7 |
| l1norm_layerwise | 30.0 |
| atcp_plus_nofloor | 34.7 |
| magnitude_layerwise | 35.3 |
| atcp_plus_nocomp | 44.0 |
| taylor_layerwise | 45.3 |
| l1norm | 47.3 |
| magnitude | 58.0 |
| taylor | 58.0 |
| random | 66.0 |

## Cost at target 90 % (mean over datasets/seeds)

| method | realised params reduction % | FLOPs | latency ms |
|---|---|---|---|
| atcp_plus | 95.28 | 274 | 0.02 |
| atcp_plus_causal | 95.28 | 274 | 0.02 |
| atcp_plus_distill | 95.28 | 274 | 0.02 |
| atcp_plus_full | 95.2 | 280 | 0.02 |
| atcp_plus_nocomp | 95.28 | 274 | 0.02 |
| atcp_plus_nofloor | 95.28 | 274 | 0.02 |
| l1norm | 94.21 | 333 | 0.02 |
| l1norm_layerwise | 95.28 | 274 | 0.02 |
| magnitude | 94.21 | 333 | 0.03 |
| magnitude_layerwise | 95.28 | 274 | 0.02 |
| plus_magnitude | 95.28 | 274 | 0.02 |
| plus_random | 95.28 | 274 | 0.02 |
| random | 94.21 | 333 | 0.02 |
| taylor | 94.21 | 333 | 0.02 |
| taylor_layerwise | 95.28 | 274 | 0.02 |
