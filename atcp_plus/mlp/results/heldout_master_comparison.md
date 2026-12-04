# ATCP++ v3 — HELD-OUT datasets (never used in development)

Datasets: pima, vehicle, ionosphere, spambase; 20 fresh seeds (400-419), frozen settings, no tuning on these datasets. TEST accuracy, interpolated at **realised** parameter reduction; differences = ATCP++ minus competitor in accuracy points, paired by seed. ATCP++ uses fine-tune lr x16; each baseline uses its validation-optimal lr (x32) in PRIMARY.


## PRIMARY — vs baselines with tuned fine-tuning, HIGH compression (85–95 %)

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | magnitude_layerwise@lr32 | 20 | -0.75 | -0.47 | 7/0/13 | 0.1231 | 0.9119 |
| pima | l1norm_layerwise@lr32 | 20 | -0.09 | -0.28 | 9/0/11 | 0.7285 | 1.0000 |
| pima | taylor_layerwise@lr32 | 20 | -0.91 | -0.64 | 7/0/13 | 0.1893 | 0.9119 |
| pima | taylor@lr32 | 20 | -0.24 | -0.67 | 9/0/11 | 0.3683 | 1.0000 |
| vehicle | magnitude_layerwise@lr32 | 20 | +2.56 | +2.14 | 17/0/3 | 0.0001 | 0.0013 |
| vehicle | l1norm_layerwise@lr32 | 20 | +1.32 | +1.34 | 13/0/7 | 0.0056 | 0.0781 |
| vehicle | taylor_layerwise@lr32 | 20 | +2.11 | +2.09 | 16/0/4 | 0.0012 | 0.0181 |
| vehicle | taylor@lr32 | 20 | +1.33 | +2.19 | 15/0/5 | 0.0094 | 0.1227 |
| ionosphere | magnitude_layerwise@lr32 | 20 | +0.68 | +0.80 | 15/0/5 | 0.0107 | 0.1283 |
| ionosphere | l1norm_layerwise@lr32 | 20 | +0.04 | +0.38 | 11/0/9 | 0.7841 | 1.0000 |
| ionosphere | taylor_layerwise@lr32 | 20 | +0.96 | +1.13 | 13/0/7 | 0.0441 | 0.4405 |
| ionosphere | taylor@lr32 | 20 | +1.10 | +0.50 | 12/0/8 | 0.0400 | 0.4399 |
| spambase | magnitude_layerwise@lr32 | 20 | -0.27 | -0.16 | 8/0/12 | 0.1140 | 0.9119 |
| spambase | l1norm_layerwise@lr32 | 20 | -0.27 | -0.30 | 8/0/12 | 0.1327 | 0.9119 |
| spambase | taylor_layerwise@lr32 | 20 | -0.22 | -0.12 | 7/0/13 | 0.1650 | 0.9119 |
| spambase | taylor@lr32 | 20 | -0.23 | -0.31 | 5/0/15 | 0.0759 | 0.6827 |

**Holm-significant (<0.05) in favour of ATCP++: 2 of 16; in favour of the competitor: 0.**

## SECONDARY (a) — vs baselines under the original protocol, HIGH compression

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | magnitude_layerwise | 20 | +0.66 | +0.69 | 12/0/8 | 0.2943 | 1.0000 |
| pima | l1norm_layerwise | 20 | +0.62 | +0.12 | 11/0/9 | 0.8695 | 1.0000 |
| pima | taylor_layerwise | 20 | +0.19 | +0.46 | 13/0/7 | 0.8408 | 1.0000 |
| pima | magnitude | 20 | -0.47 | -0.71 | 6/0/14 | 0.1429 | 1.0000 |
| pima | l1norm | 20 | -0.69 | -0.22 | 9/0/11 | 0.2162 | 1.0000 |
| pima | taylor | 20 | +0.30 | +0.58 | 12/0/8 | 0.5958 | 1.0000 |
| vehicle | magnitude_layerwise | 20 | +23.79 | +24.30 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | l1norm_layerwise | 20 | +20.94 | +21.83 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | taylor_layerwise | 20 | +20.78 | +21.27 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | magnitude | 20 | +17.74 | +16.53 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | l1norm | 20 | +12.29 | +12.75 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | taylor | 20 | +22.02 | +22.15 | 20/0/0 | 0.0000 | 0.0000 |
| ionosphere | magnitude_layerwise | 20 | +4.66 | +2.77 | 13/0/7 | 0.0192 | 0.1923 |
| ionosphere | l1norm_layerwise | 20 | +3.40 | +0.35 | 12/0/8 | 0.3488 | 1.0000 |
| ionosphere | taylor_layerwise | 20 | +2.72 | +1.38 | 16/0/4 | 0.0136 | 0.1498 |
| ionosphere | magnitude | 20 | +2.32 | +1.05 | 12/0/8 | 0.0696 | 0.6262 |
| ionosphere | l1norm | 20 | +0.65 | -0.06 | 10/0/10 | 0.6742 | 1.0000 |
| ionosphere | taylor | 20 | +6.38 | +1.83 | 15/0/5 | 0.0121 | 0.1450 |
| spambase | magnitude_layerwise | 20 | -0.44 | -0.40 | 4/0/16 | 0.0037 | 0.0512 |
| spambase | l1norm_layerwise | 20 | -0.44 | -0.47 | 5/0/15 | 0.0049 | 0.0632 |
| spambase | taylor_layerwise | 20 | -0.59 | -0.59 | 4/0/16 | 0.0004 | 0.0063 |
| spambase | magnitude | 20 | -0.58 | -0.55 | 2/0/18 | 0.0000 | 0.0003 |
| spambase | l1norm | 20 | -0.56 | -0.51 | 3/0/17 | 0.0020 | 0.0298 |
| spambase | taylor | 20 | -0.58 | -0.55 | 2/0/18 | 0.0002 | 0.0036 |

**Holm-significant (<0.05) in favour of ATCP++: 6 of 24; in favour of the competitor: 4.**

## SECONDARY (b) — vs tuned baselines, LOW/MID compression (50–80 %)

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | magnitude_layerwise@lr32 | 20 | -1.37 | -0.87 | 6/0/14 | 0.0240 | 0.2635 |
| pima | l1norm_layerwise@lr32 | 20 | -0.91 | -1.06 | 8/0/12 | 0.1650 | 1.0000 |
| pima | taylor_layerwise@lr32 | 20 | -1.06 | -0.91 | 6/0/14 | 0.0094 | 0.1132 |
| pima | taylor@lr32 | 20 | -0.52 | -0.26 | 7/1/12 | 0.2122 | 1.0000 |
| vehicle | magnitude_layerwise@lr32 | 20 | +1.88 | +1.95 | 17/0/3 | 0.0017 | 0.0253 |
| vehicle | l1norm_layerwise@lr32 | 20 | +1.36 | +1.90 | 12/0/8 | 0.0266 | 0.2664 |
| vehicle | taylor_layerwise@lr32 | 20 | +1.32 | +1.18 | 14/0/6 | 0.0583 | 0.5243 |
| vehicle | taylor@lr32 | 20 | +0.43 | +0.21 | 12/0/8 | 0.4980 | 1.0000 |
| ionosphere | magnitude_layerwise@lr32 | 20 | +0.92 | +0.80 | 16/0/4 | 0.0036 | 0.0464 |
| ionosphere | l1norm_layerwise@lr32 | 20 | +0.37 | +0.33 | 11/0/9 | 0.3131 | 1.0000 |
| ionosphere | taylor_layerwise@lr32 | 20 | +1.22 | +1.28 | 17/0/3 | 0.0007 | 0.0113 |
| ionosphere | taylor@lr32 | 20 | +0.94 | +0.71 | 16/1/3 | 0.0019 | 0.0271 |
| spambase | magnitude_layerwise@lr32 | 20 | -0.17 | -0.09 | 8/0/12 | 0.3300 | 1.0000 |
| spambase | l1norm_layerwise@lr32 | 20 | -0.17 | -0.17 | 8/0/12 | 0.4304 | 1.0000 |
| spambase | taylor_layerwise@lr32 | 20 | +0.03 | +0.05 | 11/0/9 | 0.8124 | 1.0000 |
| spambase | taylor@lr32 | 20 | +0.00 | -0.03 | 10/0/10 | 0.9273 | 1.0000 |

**Holm-significant (<0.05) in favour of ATCP++: 4 of 16; in favour of the competitor: 0.**

## ABLATIONS & VARIANTS, HIGH compression

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | atcp_plus_lr1 | 20 | -0.89 | -0.82 | 7/0/13 | 0.1327 | 1.0000 |
| pima | atcp_plus_omp | 0 | +nan | +nan | 0/0/0 | nan | nan |
| pima | atcp_plus_nocomp | 20 | -0.67 | -0.63 | 8/0/12 | 0.1769 | 1.0000 |
| pima | plus_random | 20 | -0.57 | -0.67 | 8/0/12 | 0.1650 | 1.0000 |
| vehicle | atcp_plus_lr1 | 20 | +3.49 | +3.79 | 19/0/1 | 0.0000 | 0.0002 |
| vehicle | atcp_plus_omp | 0 | +nan | +nan | 0/0/0 | nan | nan |
| vehicle | atcp_plus_nocomp | 20 | -0.49 | -0.17 | 10/0/10 | 0.3300 | 1.0000 |
| vehicle | plus_random | 20 | -0.03 | -0.05 | 9/0/11 | 0.8983 | 1.0000 |
| ionosphere | atcp_plus_lr1 | 20 | -0.25 | -0.34 | 8/0/12 | 0.4749 | 1.0000 |
| ionosphere | atcp_plus_omp | 0 | +nan | +nan | 0/0/0 | nan | nan |
| ionosphere | atcp_plus_nocomp | 20 | +0.27 | +0.16 | 10/0/10 | 0.4304 | 1.0000 |
| ionosphere | plus_random | 20 | +0.55 | +0.41 | 11/0/9 | 0.2611 | 1.0000 |
| spambase | atcp_plus_lr1 | 20 | -0.01 | +0.15 | 13/0/7 | 0.8695 | 1.0000 |
| spambase | atcp_plus_omp | 0 | +nan | +nan | 0/0/0 | nan | nan |
| spambase | atcp_plus_nocomp | 20 | -0.32 | -0.36 | 8/0/12 | 0.0637 | 0.7009 |
| spambase | plus_random | 20 | +0.02 | -0.11 | 9/0/11 | 0.7841 | 1.0000 |

**Holm-significant (<0.05) in favour of ATCP++: 1 of 12; in favour of the competitor: 0.**

## Primary summary per dataset (mean over the 4 tuned baselines)

| dataset | mean diff | best single baseline diff | worst |
|---|---|---|---|
| ionosphere | +0.69 | +0.04 | +1.10 |
| pima | -0.50 | -0.91 | -0.09 |
| spambase | -0.25 | -0.27 | -0.22 |
| vehicle | +1.83 | +1.32 | +2.56 |

## Mean test accuracy (%) at realised params reduction


**pima**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 71.6 | 71.9 | 72.7 |
| atcp_plus_lr1 | — | 73.1 | 73.0 | 72.9 |
| magnitude_layerwise@lr32 | — | 73.0 | 72.9 | 72.8 |
| l1norm_layerwise@lr32 | — | 72.6 | 72.1 | 72.4 |
| taylor_layerwise@lr32 | — | 72.7 | 73.0 | 73.2 |
| taylor@lr32 | — | 72.0 | 72.0 | 73.1 |
| magnitude_layerwise | — | 73.6 | 72.0 | 69.8 |
| l1norm_layerwise | — | 72.7 | 72.0 | 70.2 |
| taylor_layerwise | — | 72.9 | 72.4 | 70.4 |
| magnitude | — | 73.7 | 73.6 | 70.8 |
| l1norm | — | 73.1 | 73.2 | 72.2 |
| taylor | — | 73.1 | 72.8 | 70.0 |

**vehicle**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 79.4 | 79.1 | 78.1 |
| atcp_plus_lr1 | — | 78.6 | 76.8 | 72.3 |
| magnitude_layerwise@lr32 | — | 77.5 | 76.7 | 75.1 |
| l1norm_layerwise@lr32 | — | 78.0 | 77.9 | 76.6 |
| taylor_layerwise@lr32 | — | 78.1 | 77.1 | 75.4 |
| taylor@lr32 | — | 79.0 | 78.4 | 75.3 |
| magnitude_layerwise | — | 63.3 | 57.3 | 49.3 |
| l1norm_layerwise | — | 64.3 | 59.9 | 53.1 |
| taylor_layerwise | — | 70.3 | 62.6 | 45.5 |
| magnitude | — | 72.0 | 65.5 | 51.2 |
| l1norm | — | 75.5 | 70.8 | 57.3 |
| taylor | — | 69.1 | 60.9 | 47.1 |

**ionosphere**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 94.5 | 94.0 | — |
| atcp_plus_lr1 | — | 95.2 | 94.3 | — |
| magnitude_layerwise@lr32 | — | 93.4 | 93.3 | — |
| l1norm_layerwise@lr32 | — | 94.2 | 93.9 | — |
| taylor_layerwise@lr32 | — | 93.3 | 93.0 | — |
| taylor@lr32 | — | 93.4 | 92.9 | 92.2 |
| magnitude_layerwise | — | 91.8 | 89.1 | — |
| l1norm_layerwise | — | 91.6 | 90.5 | — |
| taylor_layerwise | — | 93.4 | 91.7 | — |
| magnitude | — | 95.0 | 91.7 | 82.2 |
| l1norm | — | 95.1 | 93.3 | 85.9 |
| taylor | — | 90.8 | 87.5 | 82.8 |

**spambase**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 93.1 | 92.8 | 92.6 | — |
| atcp_plus_lr1 | 93.5 | 93.1 | 92.6 | — |
| magnitude_layerwise@lr32 | — | 92.9 | 92.9 | — |
| l1norm_layerwise@lr32 | — | 92.9 | 92.9 | — |
| taylor_layerwise@lr32 | 92.9 | 92.9 | 92.9 | — |
| taylor@lr32 | 92.9 | 92.9 | 92.9 | 92.8 |
| magnitude_layerwise | — | 93.3 | 93.0 | — |
| l1norm_layerwise | — | 93.2 | 93.0 | — |
| taylor_layerwise | 93.7 | 93.5 | 93.2 | — |
| magnitude | 93.7 | 93.4 | 93.2 | 93.0 |
| l1norm | 93.6 | 93.4 | 93.3 | 91.9 |
| taylor | 93.8 | 93.5 | 93.2 | 93.0 |

## Collapse rate (>10 pts below own dense model), targets >= 90 %

| method | collapse % |
|---|---|
| atcp_plus | 0.0 |
| atcp_plus_nocomp | 0.0 |
| plus_random | 0.0 |
| l1norm_layerwise@lr32 | 0.4 |
| taylor_layerwise@lr32 | 0.8 |
| magnitude_layerwise@lr32 | 1.7 |
| atcp_plus_lr1 | 7.1 |
| taylor@lr32 | 11.7 |
| magnitude@lr32 | 11.7 |
| l1norm@lr32 | 12.9 |
| l1norm_layerwise | 31.2 |
| magnitude_layerwise | 33.8 |
| taylor_layerwise | 33.8 |
| taylor | 41.2 |
| l1norm | 41.7 |
| magnitude | 43.3 |
| random | 47.9 |
