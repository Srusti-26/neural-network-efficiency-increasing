# ATCP++ — final comparison (test splits, 10 seeds)

All accuracies are TEST accuracy; curves are interpolated at **realised** parameter reduction. Differences are in accuracy points (ATCP++ minus competitor), paired by seed.


## PRIMARY — HIGH compression (85–95 % realised params reduction), vs baselines

| dataset | vs | n | mean diff | median | W/T/L | Wilcoxon p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise | 20 | +0.53 | +0.55 | 14/0/6 | 0.040 | 0.280 |
| titanic | l1norm_layerwise | 20 | +0.37 | +0.56 | 13/0/7 | 0.294 | 1.000 |
| titanic | taylor_layerwise | 20 | +1.17 | +1.50 | 13/0/7 | 0.021 | 0.172 |
| titanic | magnitude | 20 | +0.37 | +0.21 | 12/0/8 | 0.294 | 1.000 |
| titanic | l1norm | 20 | +0.34 | +0.61 | 13/0/7 | 0.368 | 1.000 |
| titanic | taylor | 20 | +0.67 | +0.87 | 12/0/8 | 0.154 | 0.768 |
| breast_cancer | magnitude_layerwise | 20 | +5.41 | +1.66 | 13/0/7 | 0.009 | 0.085 |
| breast_cancer | l1norm_layerwise | 20 | +3.28 | +0.24 | 12/0/8 | 0.261 | 1.000 |
| breast_cancer | taylor_layerwise | 20 | +3.09 | +0.46 | 11/0/9 | 0.105 | 0.632 |
| breast_cancer | magnitude | 20 | +10.92 | +4.48 | 18/0/2 | 0.000 | 0.000 |
| breast_cancer | l1norm | 20 | +9.22 | +1.45 | 14/1/5 | 0.003 | 0.029 |
| breast_cancer | taylor | 20 | +10.46 | +1.82 | 18/0/2 | 0.000 | 0.001 |
| banknote | magnitude_layerwise | 20 | +0.84 | +0.63 | 20/0/0 | 0.000 | 0.000 |
| banknote | l1norm_layerwise | 20 | +0.26 | +0.16 | 19/1/0 | 0.000 | 0.002 |
| banknote | taylor_layerwise | 20 | +0.69 | +0.33 | 20/0/0 | 0.000 | 0.000 |
| banknote | magnitude | 20 | +0.78 | +0.48 | 20/0/0 | 0.000 | 0.001 |
| banknote | l1norm | 20 | +0.28 | +0.22 | 19/1/0 | 0.000 | 0.002 |
| banknote | taylor | 20 | +0.14 | +0.11 | 17/3/0 | 0.000 | 0.003 |
| sonar | magnitude_layerwise | 20 | +5.56 | +4.91 | 19/0/1 | 0.000 | 0.000 |
| sonar | l1norm_layerwise | 20 | +3.92 | +3.64 | 18/0/2 | 0.000 | 0.001 |
| sonar | taylor_layerwise | 20 | +8.31 | +7.35 | 20/0/0 | 0.000 | 0.000 |
| sonar | magnitude | 20 | +6.91 | +6.36 | 19/0/1 | 0.000 | 0.000 |
| sonar | l1norm | 20 | +5.85 | +4.94 | 19/0/1 | 0.000 | 0.000 |
| sonar | taylor | 20 | +10.77 | +8.46 | 20/0/0 | 0.000 | 0.000 |
| wine | magnitude_layerwise | 20 | +34.95 | +33.80 | 20/0/0 | 0.000 | 0.000 |
| wine | l1norm_layerwise | 20 | +33.01 | +33.87 | 20/0/0 | 0.000 | 0.000 |
| wine | taylor_layerwise | 20 | +24.50 | +23.42 | 20/0/0 | 0.000 | 0.000 |
| wine | magnitude | 20 | +18.48 | +18.17 | 19/0/1 | 0.000 | 0.000 |
| wine | l1norm | 20 | +16.65 | +17.14 | 19/0/1 | 0.000 | 0.000 |
| wine | taylor | 20 | +27.02 | +24.07 | 20/0/0 | 0.000 | 0.000 |

**Significant after Holm (<0.05): 21 of 30.**

## SECONDARY — LOW/MID compression (50–80 %), vs baselines

| dataset | vs | n | mean diff | median | W/T/L | Wilcoxon p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise | 20 | -1.40 | -1.23 | 1/0/19 | 0.000 | 0.001 |
| titanic | l1norm_layerwise | 20 | -0.91 | -0.75 | 5/0/15 | 0.006 | 0.121 |
| titanic | taylor_layerwise | 20 | +0.20 | +0.34 | 14/0/6 | 0.330 | 1.000 |
| titanic | magnitude | 20 | -0.41 | -0.38 | 7/0/13 | 0.231 | 1.000 |
| titanic | l1norm | 20 | -0.23 | -0.06 | 10/0/10 | 0.498 | 1.000 |
| titanic | taylor | 20 | -0.24 | -0.39 | 8/0/12 | 0.202 | 1.000 |
| breast_cancer | magnitude_layerwise | 20 | +0.20 | -0.11 | 7/0/13 | 0.765 | 1.000 |
| breast_cancer | l1norm_layerwise | 20 | -0.22 | -0.30 | 6/1/13 | 0.243 | 1.000 |
| breast_cancer | taylor_layerwise | 20 | -0.20 | -0.12 | 5/2/13 | 0.081 | 0.977 |
| breast_cancer | magnitude | 20 | -0.39 | -0.38 | 3/0/17 | 0.006 | 0.121 |
| breast_cancer | l1norm | 20 | +0.07 | -0.65 | 4/0/16 | 0.008 | 0.136 |
| breast_cancer | taylor | 20 | +2.66 | -0.13 | 10/0/10 | 0.737 | 1.000 |
| banknote | magnitude_layerwise | 0 | +nan | +nan | 0/0/0 | nan | nan |
| banknote | l1norm_layerwise | 0 | +nan | +nan | 0/0/0 | nan | nan |
| banknote | taylor_layerwise | 20 | +0.27 | +0.08 | 10/10/0 | 0.005 | 0.101 |
| banknote | magnitude | 20 | +0.05 | +0.00 | 4/16/0 | 0.059 | 0.879 |
| banknote | l1norm | 20 | +0.00 | +0.00 | 0/20/0 | 1.000 | 1.000 |
| banknote | taylor | 20 | +0.00 | +0.00 | 0/20/0 | 1.000 | 1.000 |
| sonar | magnitude_layerwise | 20 | +2.27 | +2.03 | 15/1/4 | 0.005 | 0.110 |
| sonar | l1norm_layerwise | 20 | +1.65 | +2.59 | 13/2/5 | 0.048 | 0.760 |
| sonar | taylor_layerwise | 20 | +4.45 | +4.55 | 19/0/1 | 0.000 | 0.000 |
| sonar | magnitude | 20 | +0.47 | +0.33 | 12/0/8 | 0.475 | 1.000 |
| sonar | l1norm | 20 | +0.80 | +0.90 | 12/1/7 | 0.059 | 0.879 |
| sonar | taylor | 20 | +3.00 | +2.26 | 17/0/3 | 0.002 | 0.037 |
| wine | magnitude_layerwise | 20 | +29.98 | +28.88 | 20/0/0 | 0.000 | 0.000 |
| wine | l1norm_layerwise | 20 | +29.21 | +28.37 | 19/0/1 | 0.000 | 0.000 |
| wine | taylor_layerwise | 20 | +10.74 | +9.30 | 19/0/1 | 0.000 | 0.003 |
| wine | magnitude | 20 | +1.05 | +0.35 | 12/3/5 | 0.113 | 1.000 |
| wine | l1norm | 20 | +1.02 | +0.79 | 13/2/5 | 0.067 | 0.879 |
| wine | taylor | 20 | +5.71 | +1.74 | 16/2/2 | 0.001 | 0.031 |

**Significant after Holm (<0.05): 7 of 28.**

## ABLATIONS & CONTROLS — HIGH compression

| dataset | vs | n | mean diff | median | W/T/L | Wilcoxon p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | atcp_plus_v1 | 20 | +0.66 | +0.56 | 14/0/6 | 0.021 | 0.258 |
| titanic | atcp_plus_nocomp | 20 | -0.77 | -0.53 | 4/0/16 | 0.017 | 0.223 |
| titanic | atcp_plus_nofloor | 20 | -0.04 | -0.04 | 3/5/12 | 0.074 | 0.741 |
| titanic | plus_magnitude | 20 | +0.30 | +0.21 | 12/0/8 | 0.571 | 1.000 |
| titanic | plus_random | 20 | +0.30 | +0.41 | 12/0/8 | 0.452 | 1.000 |
| breast_cancer | atcp_plus_v1 | 20 | +1.20 | +1.24 | 14/0/6 | 0.003 | 0.043 |
| breast_cancer | atcp_plus_nocomp | 20 | +1.25 | +1.08 | 15/0/5 | 0.002 | 0.040 |
| breast_cancer | atcp_plus_nofloor | 20 | -0.05 | +0.00 | 3/13/4 | 0.207 | 1.000 |
| breast_cancer | plus_magnitude | 20 | +1.23 | +1.55 | 16/0/4 | 0.001 | 0.020 |
| breast_cancer | plus_random | 20 | +1.36 | +1.36 | 17/0/3 | 0.001 | 0.018 |
| banknote | atcp_plus_v1 | 20 | +0.03 | +0.00 | 6/12/2 | 0.035 | 0.385 |
| banknote | atcp_plus_nocomp | 20 | +0.15 | +0.14 | 18/2/0 | 0.000 | 0.004 |
| banknote | atcp_plus_nofloor | 20 | +0.00 | +0.00 | 0/20/0 | 1.000 | 1.000 |
| banknote | plus_magnitude | 20 | +0.02 | +0.00 | 6/12/2 | 0.084 | 0.760 |
| banknote | plus_random | 20 | +0.09 | +0.04 | 13/6/1 | 0.002 | 0.030 |
| sonar | atcp_plus_v1 | 20 | +3.06 | +2.14 | 18/0/2 | 0.001 | 0.020 |
| sonar | atcp_plus_nocomp | 20 | +5.39 | +4.71 | 18/0/2 | 0.000 | 0.000 |
| sonar | atcp_plus_nofloor | 20 | +0.16 | +0.00 | 7/12/1 | 0.181 | 1.000 |
| sonar | plus_magnitude | 20 | +1.93 | +1.80 | 18/0/2 | 0.010 | 0.140 |
| sonar | plus_random | 20 | +3.09 | +3.37 | 16/0/4 | 0.004 | 0.063 |
| wine | atcp_plus_v1 | 20 | +1.76 | +1.16 | 12/1/7 | 0.198 | 1.000 |
| wine | atcp_plus_nocomp | 20 | +16.09 | +15.45 | 20/0/0 | 0.000 | 0.000 |
| wine | atcp_plus_nofloor | 20 | +0.00 | +0.00 | 0/20/0 | 1.000 | 1.000 |
| wine | plus_magnitude | 20 | +0.29 | -0.07 | 9/1/10 | 0.968 | 1.000 |
| wine | plus_random | 20 | +5.01 | +3.32 | 17/0/3 | 0.001 | 0.016 |

**Significant after Holm (<0.05): 10 of 25.**

## Mean accuracy (%) at realised params reduction, per dataset


**titanic**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 79.8 | 79.8 | 79.5 |
| atcp_plus_v1 | — | 79.3 | 79.0 | 79.1 |
| atcp_plus_nocomp | — | 80.8 | 80.9 | 79.7 |
| atcp_plus_nofloor | — | 79.8 | 79.8 | 79.6 |
| plus_magnitude | — | 79.6 | 79.8 | 78.9 |
| plus_random | — | 79.7 | 79.5 | 79.2 |
| magnitude_layerwise | — | 81.2 | 79.9 | 77.3 |
| l1norm_layerwise | — | 80.7 | 79.9 | 78.1 |
| taylor_layerwise | — | 79.6 | 79.3 | 76.5 |
| magnitude | — | 80.3 | 80.0 | 78.0 |
| l1norm | — | 80.0 | 79.9 | 78.5 |
| taylor | — | 80.2 | 79.6 | 77.7 |
| random | — | 80.3 | 79.7 | 76.5 |

**breast_cancer**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 98.2 | 98.1 | 97.7 | — |
| atcp_plus_v1 | 98.2 | 97.3 | 96.5 | — |
| atcp_plus_nocomp | 98.9 | 98.1 | 96.3 | — |
| atcp_plus_nofloor | 98.2 | 98.1 | 97.7 | 95.8 |
| plus_magnitude | 98.1 | 97.7 | 96.4 | — |
| plus_random | 98.1 | 97.6 | 96.3 | — |
| magnitude_layerwise | 97.7 | 97.3 | 95.1 | — |
| l1norm_layerwise | — | 98.3 | 97.5 | — |
| taylor_layerwise | — | 98.3 | 97.7 | — |
| magnitude | 98.8 | 98.1 | 86.1 | 74.6 |
| l1norm | 98.8 | 96.6 | 88.6 | 79.6 |
| taylor | 98.4 | 91.0 | 88.8 | 81.9 |
| random | 98.5 | 97.0 | 84.9 | 71.3 |

**banknote**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 100.0 | 100.0 | 100.0 |
| atcp_plus_v1 | — | 100.0 | 100.0 | 99.9 |
| atcp_plus_nocomp | — | 100.0 | 100.0 | 99.5 |
| atcp_plus_nofloor | — | 100.0 | 100.0 | 100.0 |
| plus_magnitude | — | 100.0 | 100.0 | 99.9 |
| plus_random | — | 100.0 | 100.0 | 99.7 |
| magnitude_layerwise | — | — | 99.5 | 98.3 |
| l1norm_layerwise | — | — | 99.9 | 99.3 |
| taylor_layerwise | — | 99.7 | 99.4 | 99.0 |
| magnitude | — | 99.9 | 99.5 | 98.4 |
| l1norm | — | 100.0 | 99.9 | 99.1 |
| taylor | — | 100.0 | 100.0 | 99.6 |
| random | — | 99.7 | 98.8 | 97.4 |

**sonar**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 86.2 | 86.2 | 85.7 | — |
| atcp_plus_v1 | 85.3 | 84.6 | 82.4 | — |
| atcp_plus_nocomp | 86.0 | 85.1 | 79.8 | — |
| atcp_plus_nofloor | 86.2 | 86.2 | 85.5 | 82.4 |
| plus_magnitude | 86.9 | 85.1 | 83.5 | — |
| plus_random | 85.8 | 85.2 | 82.3 | — |
| magnitude_layerwise | — | 83.9 | 82.1 | — |
| l1norm_layerwise | — | 84.5 | 84.1 | — |
| taylor_layerwise | — | 81.7 | 79.1 | — |
| magnitude | 86.4 | 85.0 | 78.5 | 67.0 |
| l1norm | 86.3 | 84.5 | 80.1 | 68.0 |
| taylor | 85.1 | 81.1 | 74.8 | 65.3 |
| random | 85.7 | 82.4 | 77.9 | 66.8 |

**wine**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 97.5 | 96.0 | 93.6 |
| atcp_plus_v1 | — | 97.0 | 95.0 | 90.4 |
| atcp_plus_nocomp | — | 95.4 | 87.3 | 63.0 |
| atcp_plus_nofloor | — | 97.5 | 96.0 | 93.6 |
| plus_magnitude | — | 96.6 | 95.5 | 93.8 |
| plus_random | — | 96.4 | 93.7 | 83.7 |
| magnitude_layerwise | — | 67.5 | 62.5 | 55.3 |
| l1norm_layerwise | — | 68.3 | 65.6 | 56.3 |
| taylor_layerwise | — | 86.7 | 77.1 | 56.6 |
| magnitude | — | 95.7 | 82.0 | 63.4 |
| l1norm | — | 95.8 | 84.1 | 65.6 |
| taylor | — | 90.2 | 70.3 | 58.4 |
| random | — | 90.3 | 78.5 | 58.8 |

## Collapse rate (test acc > 10 pts below its own dense model), targets ≥ 90 %, all datasets/seeds

| method | collapse % |
|---|---|
| atcp_plus | 1.0 |
| plus_magnitude | 6.0 |
| atcp_plus_v1 | 11.0 |
| plus_random | 12.7 |
| atcp_plus_nocomp | 25.0 |
| atcp_plus_nofloor | 26.3 |
| l1norm_layerwise | 33.0 |
| magnitude_layerwise | 34.7 |
| taylor_layerwise | 43.3 |
| l1norm | 49.7 |
| taylor | 56.3 |
| magnitude | 56.7 |
| random | 63.0 |

## Cost at target 90 % (mean over datasets/seeds)

| method | realised params reduction % | FLOPs | latency ms |
|---|---|---|---|
| atcp_plus | 95.28 | 274 | 0.04 |
| atcp_plus_nocomp | 95.28 | 274 | 0.03 |
| atcp_plus_nofloor | 95.28 | 274 | 0.03 |
| atcp_plus_v1 | 95.28 | 274 | 0.03 |
| l1norm | 94.21 | 333 | 0.04 |
| l1norm_layerwise | 95.28 | 274 | 0.03 |
| magnitude | 94.21 | 333 | 0.03 |
| magnitude_layerwise | 95.28 | 274 | 0.03 |
| plus_magnitude | 95.28 | 274 | 0.03 |
| plus_random | 95.28 | 274 | 0.03 |
| random | 94.21 | 333 | 0.03 |
| taylor | 94.21 | 333 | 0.04 |
| taylor_layerwise | 95.28 | 274 | 0.04 |
