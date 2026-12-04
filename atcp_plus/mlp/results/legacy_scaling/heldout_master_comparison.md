# ATCP++ v3 — HELD-OUT datasets (never used in development)

Datasets: pima, vehicle, ionosphere, spambase; 20 fresh seeds (400-419), frozen settings, no tuning on these datasets. TEST accuracy, interpolated at **realised** parameter reduction; differences = ATCP++ minus competitor in accuracy points, paired by seed. ATCP++ uses fine-tune lr x16; each baseline uses its validation-optimal lr (x32) in PRIMARY.


## PRIMARY — vs baselines with tuned fine-tuning, HIGH compression (85–95 %)

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | magnitude_layerwise@lr32 | 20 | -0.21 | +0.18 | 12/0/8 | 0.9854 | 1.0000 |
| pima | l1norm_layerwise@lr32 | 20 | -0.01 | -0.50 | 9/0/11 | 0.8408 | 1.0000 |
| pima | taylor_layerwise@lr32 | 20 | -1.07 | -1.31 | 6/0/14 | 0.0759 | 0.8344 |
| pima | taylor@lr32 | 20 | -0.09 | +0.34 | 11/0/9 | 0.8408 | 1.0000 |
| vehicle | magnitude_layerwise@lr32 | 20 | +1.87 | +1.81 | 19/0/1 | 0.0000 | 0.0006 |
| vehicle | l1norm_layerwise@lr32 | 20 | +1.47 | +1.91 | 16/0/4 | 0.0064 | 0.0831 |
| vehicle | taylor_layerwise@lr32 | 20 | +2.32 | +2.24 | 17/0/3 | 0.0001 | 0.0016 |
| vehicle | taylor@lr32 | 20 | +1.78 | +2.23 | 15/0/5 | 0.0049 | 0.0680 |
| ionosphere | magnitude_layerwise@lr32 | 20 | +0.74 | +1.18 | 14/0/6 | 0.0484 | 0.5813 |
| ionosphere | l1norm_layerwise@lr32 | 20 | -0.09 | +0.10 | 10/0/10 | 0.8124 | 1.0000 |
| ionosphere | taylor_layerwise@lr32 | 20 | +0.82 | +1.02 | 12/0/8 | 0.0973 | 0.9731 |
| ionosphere | taylor@lr32 | 20 | +0.75 | +0.66 | 12/0/8 | 0.3300 | 1.0000 |
| spambase | magnitude_layerwise@lr32 | 20 | -0.08 | -0.20 | 6/0/14 | 0.3683 | 1.0000 |
| spambase | l1norm_layerwise@lr32 | 20 | -0.03 | -0.11 | 7/0/13 | 0.7562 | 1.0000 |
| spambase | taylor_layerwise@lr32 | 20 | -0.06 | -0.04 | 9/0/11 | 0.7012 | 1.0000 |
| spambase | taylor@lr32 | 20 | -0.07 | -0.12 | 9/0/11 | 0.8124 | 1.0000 |

**Holm-significant (<0.05) in favour of ATCP++: 2 of 16; in favour of the competitor: 0.**

## SECONDARY (a) — vs baselines under the original protocol, HIGH compression

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | magnitude_layerwise | 20 | +0.82 | +0.33 | 13/0/7 | 0.2305 | 1.0000 |
| pima | l1norm_layerwise | 20 | +0.27 | +0.28 | 11/0/9 | 0.6215 | 1.0000 |
| pima | taylor_layerwise | 20 | +0.43 | +0.14 | 11/0/9 | 0.1769 | 1.0000 |
| pima | magnitude | 20 | -0.14 | -0.49 | 8/0/12 | 0.2943 | 1.0000 |
| pima | l1norm | 20 | -0.29 | -0.66 | 7/0/13 | 0.4091 | 1.0000 |
| pima | taylor | 20 | +0.29 | +0.15 | 10/0/10 | 0.5958 | 1.0000 |
| vehicle | magnitude_layerwise | 20 | +24.68 | +25.56 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | l1norm_layerwise | 20 | +20.12 | +20.36 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | taylor_layerwise | 20 | +20.76 | +20.97 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | magnitude | 20 | +16.93 | +16.57 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | l1norm | 20 | +12.56 | +12.25 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | taylor | 20 | +20.90 | +21.30 | 20/0/0 | 0.0000 | 0.0000 |
| ionosphere | magnitude_layerwise | 20 | +3.50 | +1.74 | 13/0/7 | 0.0296 | 0.4141 |
| ionosphere | l1norm_layerwise | 20 | +1.69 | +0.11 | 11/0/9 | 0.9273 | 1.0000 |
| ionosphere | taylor_layerwise | 20 | +2.66 | +1.37 | 13/0/7 | 0.0637 | 0.7647 |
| ionosphere | magnitude | 20 | +1.78 | +2.00 | 14/0/6 | 0.0532 | 0.6912 |
| ionosphere | l1norm | 20 | -0.14 | -0.29 | 8/0/12 | 0.3118 | 1.0000 |
| ionosphere | taylor | 20 | +6.14 | +1.65 | 12/0/8 | 0.1054 | 1.0000 |
| spambase | magnitude_layerwise | 20 | -0.15 | -0.06 | 8/0/12 | 0.3118 | 1.0000 |
| spambase | l1norm_layerwise | 20 | -0.22 | -0.23 | 8/0/12 | 0.0759 | 0.8344 |
| spambase | taylor_layerwise | 20 | -0.43 | -0.44 | 5/0/15 | 0.0017 | 0.0270 |
| spambase | magnitude | 20 | -0.42 | -0.38 | 3/0/17 | 0.0003 | 0.0044 |
| spambase | l1norm | 20 | -0.43 | -0.25 | 3/0/17 | 0.0000 | 0.0009 |
| spambase | taylor | 20 | -0.30 | -0.33 | 5/0/15 | 0.0153 | 0.2297 |

**Holm-significant (<0.05) in favour of ATCP++: 6 of 24; in favour of the competitor: 3.**

## SECONDARY (b) — vs tuned baselines, LOW/MID compression (50–80 %)

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | magnitude_layerwise@lr32 | 20 | -0.47 | -0.31 | 9/0/11 | 0.3683 | 1.0000 |
| pima | l1norm_layerwise@lr32 | 20 | -0.88 | -0.31 | 7/0/13 | 0.1536 | 1.0000 |
| pima | taylor_layerwise@lr32 | 20 | -0.56 | -0.38 | 8/0/12 | 0.3300 | 1.0000 |
| pima | taylor@lr32 | 20 | +0.15 | +0.49 | 12/0/8 | 0.5706 | 1.0000 |
| vehicle | magnitude_layerwise@lr32 | 20 | +1.56 | +1.28 | 15/0/5 | 0.0073 | 0.1021 |
| vehicle | l1norm_layerwise@lr32 | 20 | +1.21 | +0.85 | 15/0/5 | 0.0328 | 0.4260 |
| vehicle | taylor_layerwise@lr32 | 20 | +1.93 | +1.58 | 16/0/4 | 0.0014 | 0.0229 |
| vehicle | taylor@lr32 | 20 | +0.83 | +1.42 | 13/0/7 | 0.1650 | 1.0000 |
| ionosphere | magnitude_layerwise@lr32 | 20 | +0.72 | +0.86 | 12/1/7 | 0.0486 | 0.5835 |
| ionosphere | l1norm_layerwise@lr32 | 20 | +0.58 | +0.37 | 12/2/6 | 0.0979 | 1.0000 |
| ionosphere | taylor_layerwise@lr32 | 20 | +1.07 | +0.88 | 16/2/2 | 0.0021 | 0.0321 |
| ionosphere | taylor@lr32 | 20 | +0.68 | +0.31 | 13/0/7 | 0.1560 | 1.0000 |
| spambase | magnitude_layerwise@lr32 | 20 | +0.05 | -0.18 | 8/0/12 | 0.8695 | 1.0000 |
| spambase | l1norm_layerwise@lr32 | 20 | +0.11 | +0.13 | 12/0/8 | 0.7012 | 1.0000 |
| spambase | taylor_layerwise@lr32 | 20 | +0.06 | -0.02 | 10/0/10 | 0.8695 | 1.0000 |
| spambase | taylor@lr32 | 20 | +0.03 | +0.16 | 11/0/9 | 0.8408 | 1.0000 |

**Holm-significant (<0.05) in favour of ATCP++: 2 of 16; in favour of the competitor: 0.**

## ABLATIONS & VARIANTS, HIGH compression

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | atcp_plus_lr1 | 20 | -0.62 | -0.54 | 7/0/13 | 0.1231 | 0.9847 |
| pima | atcp_plus_omp | 0 | +nan | +nan | 0/0/0 | nan | nan |
| pima | atcp_plus_nocomp | 20 | -0.57 | -0.63 | 8/0/12 | 0.1536 | 0.9847 |
| pima | plus_random | 20 | -0.09 | -0.09 | 9/0/11 | 0.7285 | 0.9899 |
| vehicle | atcp_plus_lr1 | 20 | +3.81 | +3.45 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | atcp_plus_omp | 0 | +nan | +nan | 0/0/0 | nan | nan |
| vehicle | atcp_plus_nocomp | 20 | -0.41 | -0.41 | 8/0/12 | 0.1054 | 0.9486 |
| vehicle | plus_random | 20 | +0.55 | +0.50 | 12/0/8 | 0.1650 | 0.9847 |
| ionosphere | atcp_plus_lr1 | 20 | -0.31 | -0.43 | 9/0/11 | 0.3300 | 0.9899 |
| ionosphere | atcp_plus_omp | 0 | +nan | +nan | 0/0/0 | nan | nan |
| ionosphere | atcp_plus_nocomp | 20 | +0.44 | +0.65 | 13/2/5 | 0.1329 | 0.9847 |
| ionosphere | plus_random | 20 | +0.42 | +0.51 | 14/0/6 | 0.2305 | 0.9847 |
| spambase | atcp_plus_lr1 | 20 | +0.38 | +0.37 | 15/0/5 | 0.0003 | 0.0035 |
| spambase | atcp_plus_omp | 0 | +nan | +nan | 0/0/0 | nan | nan |
| spambase | atcp_plus_nocomp | 20 | -0.15 | -0.14 | 7/0/13 | 0.0826 | 0.8255 |
| spambase | plus_random | 20 | +0.11 | +0.01 | 11/0/9 | 0.3683 | 0.9899 |

**Holm-significant (<0.05) in favour of ATCP++: 2 of 12; in favour of the competitor: 0.**

## Primary summary per dataset (mean over the 4 tuned baselines)

| dataset | mean diff | best single baseline diff | worst |
|---|---|---|---|
| ionosphere | +0.56 | -0.09 | +0.82 |
| pima | -0.34 | -1.07 | -0.01 |
| spambase | -0.06 | -0.08 | -0.03 |
| vehicle | +1.86 | +1.47 | +2.32 |

## Mean test accuracy (%) at realised params reduction


**pima**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 71.9 | 72.2 | 72.7 |
| atcp_plus_lr1 | — | 73.3 | 73.2 | 72.5 |
| magnitude_layerwise@lr32 | — | 72.4 | 72.6 | 72.6 |
| l1norm_layerwise@lr32 | — | 72.8 | 72.2 | 72.4 |
| taylor_layerwise@lr32 | — | 72.5 | 73.3 | 73.9 |
| taylor@lr32 | — | 71.8 | 72.2 | 73.0 |
| magnitude_layerwise | — | 73.1 | 72.0 | 70.0 |
| l1norm_layerwise | — | 73.2 | 72.5 | 71.0 |
| taylor_layerwise | — | 72.9 | 72.3 | 70.5 |
| magnitude | — | 73.6 | 73.3 | 70.8 |
| l1norm | — | 73.2 | 73.1 | 71.8 |
| taylor | — | 73.3 | 72.9 | 70.4 |

**vehicle**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 79.5 | 79.0 | 78.3 |
| atcp_plus_lr1 | — | 78.4 | 76.4 | 72.1 |
| magnitude_layerwise@lr32 | — | 77.9 | 77.5 | 75.8 |
| l1norm_layerwise@lr32 | — | 78.3 | 78.2 | 75.9 |
| taylor_layerwise@lr32 | — | 77.6 | 77.0 | 75.2 |
| taylor@lr32 | — | 78.7 | 77.9 | 75.0 |
| magnitude_layerwise | — | 62.6 | 56.6 | 48.3 |
| l1norm_layerwise | — | 65.1 | 61.1 | 53.5 |
| taylor_layerwise | — | 70.0 | 62.6 | 45.9 |
| magnitude | — | 72.8 | 66.5 | 51.9 |
| l1norm | — | 75.2 | 70.4 | 57.4 |
| taylor | — | 69.8 | 62.0 | 48.5 |

**ionosphere**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 94.4 | 94.0 | — |
| atcp_plus_lr1 | — | 95.1 | 94.3 | — |
| magnitude_layerwise@lr32 | — | 93.7 | 93.2 | — |
| l1norm_layerwise@lr32 | — | 94.1 | 94.0 | — |
| taylor_layerwise@lr32 | — | 93.3 | 93.1 | — |
| taylor@lr32 | — | 93.6 | 93.2 | 92.3 |
| magnitude_layerwise | — | 92.8 | 90.2 | — |
| l1norm_layerwise | — | 92.9 | 92.2 | — |
| taylor_layerwise | — | 93.7 | 91.7 | — |
| magnitude | — | 94.9 | 92.2 | 83.0 |
| l1norm | — | 95.3 | 94.1 | 86.3 |
| taylor | — | 90.9 | 87.7 | 82.5 |

**spambase**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 93.2 | 92.9 | 92.8 | — |
| atcp_plus_lr1 | 93.3 | 92.9 | 92.4 | — |
| magnitude_layerwise@lr32 | — | 92.9 | 92.9 | — |
| l1norm_layerwise@lr32 | — | 92.8 | 92.8 | — |
| taylor_layerwise@lr32 | 93.0 | 93.0 | 92.8 | — |
| taylor@lr32 | 93.0 | 93.1 | 92.8 | 92.8 |
| magnitude_layerwise | — | 93.0 | 92.8 | — |
| l1norm_layerwise | — | 93.2 | 93.0 | — |
| taylor_layerwise | 93.6 | 93.6 | 93.2 | — |
| magnitude | 93.7 | 93.4 | 93.2 | 92.9 |
| l1norm | 93.6 | 93.4 | 93.2 | 93.1 |
| taylor | 93.9 | 93.5 | 93.0 | 92.9 |

## Collapse rate (>10 pts below own dense model), targets >= 90 %

| method | collapse % |
|---|---|
| atcp_plus | 0.0 |
| atcp_plus_nocomp | 0.0 |
| magnitude_layerwise@lr32 | 0.4 |
| plus_random | 0.4 |
| l1norm_layerwise@lr32 | 1.2 |
| taylor_layerwise@lr32 | 2.5 |
| atcp_plus_lr1 | 7.9 |
| taylor@lr32 | 11.7 |
| l1norm@lr32 | 12.5 |
| magnitude@lr32 | 14.2 |
| l1norm_layerwise | 27.5 |
| magnitude_layerwise | 31.7 |
| taylor_layerwise | 35.0 |
| l1norm | 38.8 |
| taylor | 41.2 |
| magnitude | 41.7 |
| random | 47.9 |
