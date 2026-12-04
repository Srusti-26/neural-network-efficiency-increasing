# ATCP++ v3 — final confirmatory results

Datasets: titanic, breast_cancer, banknote, sonar, wine, digits; 20 fresh seeds (200-219) never used in any design decision. TEST accuracy, interpolated at **realised** parameter reduction; differences = ATCP++ minus competitor in accuracy points, paired by seed. ATCP++ uses fine-tune lr x16; each baseline uses its validation-optimal lr (x32) in PRIMARY.


## PRIMARY — vs baselines with tuned fine-tuning, HIGH compression (85–95 %)

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise@lr32 | 20 | -0.77 | -0.76 | 5/0/15 | 0.0064 | 0.1086 |
| titanic | l1norm_layerwise@lr32 | 20 | -0.60 | -0.82 | 8/0/12 | 0.0897 | 0.6279 |
| titanic | taylor_layerwise@lr32 | 20 | -0.65 | -0.52 | 7/0/13 | 0.0441 | 0.4405 |
| titanic | taylor@lr32 | 20 | -0.44 | -0.85 | 8/0/12 | 0.2455 | 1.0000 |
| breast_cancer | magnitude_layerwise@lr32 | 20 | -0.36 | -0.34 | 6/0/14 | 0.0266 | 0.3996 |
| breast_cancer | l1norm_layerwise@lr32 | 20 | -0.50 | -0.38 | 5/0/15 | 0.0037 | 0.0658 |
| breast_cancer | taylor_layerwise@lr32 | 20 | -0.04 | -0.16 | 8/0/12 | 0.8983 | 1.0000 |
| breast_cancer | taylor@lr32 | 20 | -0.42 | -0.61 | 6/0/14 | 0.0400 | 0.4399 |
| banknote | magnitude_layerwise@lr32 | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| banknote | l1norm_layerwise@lr32 | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| banknote | taylor_layerwise@lr32 | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| banknote | taylor@lr32 | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| sonar | magnitude_layerwise@lr32 | 20 | +1.67 | +2.03 | 13/0/7 | 0.0266 | 0.3996 |
| sonar | l1norm_layerwise@lr32 | 20 | +1.49 | +1.59 | 18/0/2 | 0.0023 | 0.0442 |
| sonar | taylor_layerwise@lr32 | 20 | +1.93 | +1.61 | 15/0/5 | 0.0266 | 0.3996 |
| sonar | taylor@lr32 | 20 | +1.67 | +1.73 | 14/0/6 | 0.0328 | 0.3996 |
| wine | magnitude_layerwise@lr32 | 20 | +3.99 | +1.62 | 15/1/4 | 0.0070 | 0.1122 |
| wine | l1norm_layerwise@lr32 | 20 | +2.73 | +0.85 | 14/0/6 | 0.0637 | 0.5735 |
| wine | taylor_layerwise@lr32 | 20 | +5.31 | +5.77 | 18/0/2 | 0.0001 | 0.0021 |
| wine | taylor@lr32 | 20 | +2.34 | +1.24 | 14/0/6 | 0.0696 | 0.5735 |
| digits | magnitude_layerwise@lr32 | 20 | +2.27 | +1.98 | 19/0/1 | 0.0000 | 0.0001 |
| digits | l1norm_layerwise@lr32 | 20 | +2.01 | +1.99 | 19/0/1 | 0.0000 | 0.0001 |
| digits | taylor_layerwise@lr32 | 20 | +2.18 | +2.14 | 18/0/2 | 0.0000 | 0.0004 |
| digits | taylor@lr32 | 20 | +2.95 | +2.65 | 20/0/0 | 0.0000 | 0.0000 |

**Holm-significant (<0.05) in favour of ATCP++: 6 of 24; in favour of the competitor: 0.**

## SECONDARY (a) — vs baselines under the original protocol, HIGH compression

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise | 20 | -0.28 | -0.69 | 8/0/12 | 0.5459 | 1.0000 |
| titanic | l1norm_layerwise | 20 | -0.91 | -1.50 | 6/0/14 | 0.0400 | 0.2399 |
| titanic | taylor_layerwise | 20 | +1.23 | +0.21 | 12/0/8 | 0.5459 | 1.0000 |
| titanic | magnitude | 20 | -0.43 | -0.78 | 8/0/12 | 0.3884 | 1.0000 |
| titanic | l1norm | 20 | -0.96 | -1.14 | 7/0/13 | 0.0240 | 0.2156 |
| titanic | taylor | 20 | -0.87 | -1.46 | 5/0/15 | 0.0296 | 0.2366 |
| breast_cancer | magnitude_layerwise | 20 | +4.43 | +0.69 | 13/0/7 | 0.0136 | 0.1362 |
| breast_cancer | l1norm_layerwise | 20 | +3.43 | -0.06 | 9/0/11 | 0.4304 | 1.0000 |
| breast_cancer | taylor_layerwise | 20 | +2.15 | +0.15 | 11/0/9 | 0.3300 | 1.0000 |
| breast_cancer | magnitude | 20 | +7.69 | +3.14 | 18/0/2 | 0.0001 | 0.0024 |
| breast_cancer | l1norm | 20 | +5.64 | +1.07 | 13/0/7 | 0.0296 | 0.2366 |
| breast_cancer | taylor | 20 | +4.82 | +1.04 | 15/0/5 | 0.0037 | 0.0439 |
| banknote | magnitude_layerwise | 20 | +0.87 | +0.76 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | l1norm_layerwise | 20 | +0.37 | +0.12 | 19/1/0 | 0.0001 | 0.0024 |
| banknote | taylor_layerwise | 20 | +0.52 | +0.26 | 19/1/0 | 0.0001 | 0.0024 |
| banknote | magnitude | 20 | +1.03 | +0.73 | 20/0/0 | 0.0001 | 0.0017 |
| banknote | l1norm | 20 | +0.23 | +0.25 | 17/3/0 | 0.0003 | 0.0040 |
| banknote | taylor | 20 | +0.42 | +0.22 | 17/3/0 | 0.0003 | 0.0040 |
| sonar | magnitude_layerwise | 20 | +5.35 | +4.43 | 17/0/3 | 0.0000 | 0.0010 |
| sonar | l1norm_layerwise | 20 | +4.29 | +2.14 | 15/0/5 | 0.0121 | 0.1329 |
| sonar | taylor_layerwise | 20 | +9.83 | +8.44 | 20/0/0 | 0.0000 | 0.0001 |
| sonar | magnitude | 20 | +6.09 | +6.22 | 17/0/3 | 0.0001 | 0.0024 |
| sonar | l1norm | 20 | +5.79 | +5.02 | 18/0/2 | 0.0000 | 0.0008 |
| sonar | taylor | 20 | +11.90 | +8.79 | 19/0/1 | 0.0000 | 0.0001 |
| wine | magnitude_layerwise | 20 | +31.96 | +32.49 | 20/0/0 | 0.0000 | 0.0001 |
| wine | l1norm_layerwise | 20 | +29.63 | +33.11 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor_layerwise | 20 | +25.63 | +25.77 | 20/0/0 | 0.0000 | 0.0001 |
| wine | magnitude | 20 | +26.05 | +23.48 | 20/0/0 | 0.0000 | 0.0001 |
| wine | l1norm | 20 | +21.96 | +24.14 | 19/0/1 | 0.0000 | 0.0001 |
| wine | taylor | 20 | +29.18 | +27.54 | 20/0/0 | 0.0000 | 0.0001 |
| digits | magnitude_layerwise | 20 | +19.13 | +18.47 | 20/0/0 | 0.0000 | 0.0001 |
| digits | l1norm_layerwise | 20 | +18.40 | +18.92 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor_layerwise | 20 | +20.18 | +20.18 | 20/0/0 | 0.0000 | 0.0001 |
| digits | magnitude | 20 | +21.60 | +21.57 | 20/0/0 | 0.0000 | 0.0001 |
| digits | l1norm | 20 | +21.69 | +21.33 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor | 20 | +24.86 | +25.18 | 20/0/0 | 0.0000 | 0.0001 |

**Holm-significant (<0.05) in favour of ATCP++: 25 of 36; in favour of the competitor: 0.**

## SECONDARY (b) — vs tuned baselines, LOW/MID compression (50–80 %)

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise@lr32 | 20 | -1.13 | -0.95 | 6/0/14 | 0.0076 | 0.1139 |
| titanic | l1norm_layerwise@lr32 | 20 | -1.32 | -1.33 | 5/0/15 | 0.0020 | 0.0318 |
| titanic | taylor_layerwise@lr32 | 20 | -1.07 | -0.76 | 2/0/18 | 0.0006 | 0.0105 |
| titanic | taylor@lr32 | 20 | -1.14 | -1.48 | 6/0/14 | 0.0153 | 0.1991 |
| breast_cancer | magnitude_layerwise@lr32 | 20 | -0.19 | +0.00 | 10/0/10 | 0.6274 | 1.0000 |
| breast_cancer | l1norm_layerwise@lr32 | 20 | -0.28 | -0.42 | 8/0/12 | 0.1614 | 1.0000 |
| breast_cancer | taylor_layerwise@lr32 | 20 | -0.12 | -0.27 | 7/0/13 | 0.2178 | 1.0000 |
| breast_cancer | taylor@lr32 | 20 | +0.02 | +0.01 | 10/1/9 | 0.9038 | 1.0000 |
| banknote | magnitude_layerwise@lr32 | 0 | +nan | +nan | 0/0/0 | nan | nan |
| banknote | l1norm_layerwise@lr32 | 0 | +nan | +nan | 0/0/0 | nan | nan |
| banknote | taylor_layerwise@lr32 | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| banknote | taylor@lr32 | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| sonar | magnitude_layerwise@lr32 | 20 | +1.50 | +2.42 | 15/0/5 | 0.0637 | 0.7647 |
| sonar | l1norm_layerwise@lr32 | 20 | +0.95 | +0.46 | 10/1/9 | 0.2598 | 1.0000 |
| sonar | taylor_layerwise@lr32 | 20 | +1.15 | -0.74 | 9/0/11 | 0.3045 | 1.0000 |
| sonar | taylor@lr32 | 20 | +0.28 | +0.00 | 9/2/9 | 0.8107 | 1.0000 |
| wine | magnitude_layerwise@lr32 | 20 | +3.08 | +1.39 | 16/2/2 | 0.0006 | 0.0106 |
| wine | l1norm_layerwise@lr32 | 20 | +1.68 | +1.07 | 12/3/5 | 0.0092 | 0.1287 |
| wine | taylor_layerwise@lr32 | 20 | +0.60 | +1.21 | 12/1/7 | 0.1638 | 1.0000 |
| wine | taylor@lr32 | 20 | +0.77 | +0.00 | 9/7/4 | 0.1064 | 1.0000 |
| digits | magnitude_layerwise@lr32 | 20 | +2.46 | +2.29 | 20/0/0 | 0.0000 | 0.0000 |
| digits | l1norm_layerwise@lr32 | 20 | +2.40 | +2.22 | 19/0/1 | 0.0000 | 0.0001 |
| digits | taylor_layerwise@lr32 | 20 | +2.41 | +2.26 | 20/0/0 | 0.0000 | 0.0000 |
| digits | taylor@lr32 | 20 | +2.44 | +2.27 | 20/0/0 | 0.0000 | 0.0000 |

**Holm-significant (<0.05) in favour of ATCP++: 5 of 22; in favour of the competitor: 2.**

## ABLATIONS & VARIANTS, HIGH compression

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | atcp_plus_lr1 | 20 | -0.90 | -0.98 | 6/0/14 | 0.0121 | 0.2295 |
| titanic | atcp_plus_omp | 20 | -0.01 | -0.24 | 9/0/11 | 1.0000 | 1.0000 |
| titanic | atcp_plus_nocomp | 20 | -0.54 | -0.45 | 6/0/14 | 0.0484 | 0.8719 |
| titanic | plus_random | 20 | +0.27 | +0.24 | 11/0/9 | 0.4091 | 1.0000 |
| breast_cancer | atcp_plus_lr1 | 20 | -0.29 | -0.44 | 7/0/13 | 0.0673 | 1.0000 |
| breast_cancer | atcp_plus_omp | 20 | -0.25 | -0.14 | 6/0/14 | 0.0929 | 1.0000 |
| breast_cancer | atcp_plus_nocomp | 20 | -0.63 | -0.65 | 2/1/17 | 0.0005 | 0.0102 |
| breast_cancer | plus_random | 20 | -0.21 | -0.41 | 7/0/13 | 0.2611 | 1.0000 |
| banknote | atcp_plus_lr1 | 20 | +0.00 | +0.00 | 1/19/0 | 0.3173 | 1.0000 |
| banknote | atcp_plus_omp | 20 | +0.00 | +0.00 | 1/19/0 | 0.3173 | 1.0000 |
| banknote | atcp_plus_nocomp | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| banknote | plus_random | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| sonar | atcp_plus_lr1 | 20 | +1.02 | +1.34 | 15/0/5 | 0.0532 | 0.9039 |
| sonar | atcp_plus_omp | 20 | +1.12 | +0.63 | 12/0/8 | 0.0897 | 1.0000 |
| sonar | atcp_plus_nocomp | 20 | -1.35 | -1.45 | 5/0/15 | 0.0076 | 0.1519 |
| sonar | plus_random | 20 | +0.55 | +0.22 | 10/0/10 | 0.4524 | 1.0000 |
| wine | atcp_plus_lr1 | 20 | +0.55 | +0.62 | 10/4/6 | 0.1548 | 1.0000 |
| wine | atcp_plus_omp | 20 | -0.32 | -0.66 | 4/3/13 | 0.2270 | 1.0000 |
| wine | atcp_plus_nocomp | 20 | -0.03 | +0.00 | 6/5/9 | 0.7980 | 1.0000 |
| wine | plus_random | 20 | +1.41 | +0.62 | 11/0/9 | 0.6407 | 1.0000 |
| digits | atcp_plus_lr1 | 20 | +5.10 | +4.84 | 20/0/0 | 0.0000 | 0.0000 |
| digits | atcp_plus_omp | 20 | +0.00 | -0.08 | 9/0/11 | 0.7285 | 1.0000 |
| digits | atcp_plus_nocomp | 20 | +1.67 | +1.44 | 18/0/2 | 0.0000 | 0.0003 |
| digits | plus_random | 20 | +1.04 | +1.06 | 17/0/3 | 0.0023 | 0.0488 |

**Holm-significant (<0.05) in favour of ATCP++: 3 of 24; in favour of the competitor: 1.**

## Primary summary per dataset (mean over the 4 tuned baselines)

| dataset | mean diff | best single baseline diff | worst |
|---|---|---|---|
| banknote | +0.00 | +0.00 | +0.00 |
| breast_cancer | -0.33 | -0.50 | -0.04 |
| digits | +2.35 | +2.01 | +2.95 |
| sonar | +1.69 | +1.49 | +1.93 |
| titanic | -0.61 | -0.77 | -0.44 |
| wine | +3.60 | +2.34 | +5.31 |

## Mean test accuracy (%) at realised params reduction


**titanic**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 78.4 | 78.3 | 78.8 |
| atcp_plus_omp | — | 78.6 | 78.5 | 78.4 |
| atcp_plus_lr1 | — | 79.4 | 79.4 | 79.3 |
| magnitude_layerwise@lr32 | — | 79.6 | 79.2 | 79.3 |
| l1norm_layerwise@lr32 | — | 79.8 | 79.0 | 79.0 |
| taylor_layerwise@lr32 | — | 79.5 | 79.2 | 79.0 |
| taylor@lr32 | — | 79.4 | 78.9 | 78.9 |
| magnitude_layerwise | — | 80.6 | 79.6 | 76.5 |
| l1norm_layerwise | — | 80.3 | 79.8 | 78.3 |
| taylor_layerwise | — | 79.7 | 78.0 | 74.9 |
| magnitude | — | 79.9 | 80.0 | 76.9 |
| l1norm | — | 79.9 | 79.8 | 78.8 |
| taylor | — | 80.2 | 80.2 | 77.9 |

**breast_cancer**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 97.2 | 97.1 | 97.3 | — |
| atcp_plus_omp | 97.3 | 97.4 | 97.5 | — |
| atcp_plus_lr1 | 98.2 | 97.8 | 97.5 | — |
| magnitude_layerwise@lr32 | 96.3 | 97.4 | 97.5 | — |
| l1norm_layerwise@lr32 | — | 97.4 | 97.8 | — |
| taylor_layerwise@lr32 | — | 97.2 | 97.1 | — |
| taylor@lr32 | 97.0 | 97.3 | 97.8 | 97.7 |
| magnitude_layerwise | 98.2 | 97.1 | 95.4 | — |
| l1norm_layerwise | — | 97.3 | 96.0 | — |
| taylor_layerwise | — | 97.8 | 97.1 | — |
| magnitude | 98.3 | 96.0 | 90.1 | 79.3 |
| l1norm | 98.5 | 97.7 | 92.3 | 81.0 |
| taylor | 98.3 | 97.4 | 92.4 | 86.0 |

**banknote**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 100.0 | 100.0 | 100.0 |
| atcp_plus_omp | — | 100.0 | 100.0 | 100.0 |
| atcp_plus_lr1 | — | 100.0 | 100.0 | 100.0 |
| magnitude_layerwise@lr32 | — | — | 100.0 | 100.0 |
| l1norm_layerwise@lr32 | — | — | 100.0 | 100.0 |
| taylor_layerwise@lr32 | — | 100.0 | 100.0 | 100.0 |
| taylor@lr32 | — | 100.0 | 100.0 | 100.0 |
| magnitude_layerwise | — | — | 99.3 | 98.3 |
| l1norm_layerwise | — | — | 99.7 | 99.3 |
| taylor_layerwise | — | 99.8 | 99.6 | 99.1 |
| magnitude | — | 99.7 | 99.3 | 98.1 |
| l1norm | — | 100.0 | 100.0 | 99.3 |
| taylor | — | 99.9 | 99.7 | 99.2 |

**sonar**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 85.3 | 86.3 | 85.8 | — |
| atcp_plus_omp | 85.7 | 86.0 | 84.6 | — |
| atcp_plus_lr1 | 87.2 | 86.0 | 84.8 | — |
| magnitude_layerwise@lr32 | — | 84.8 | 83.9 | — |
| l1norm_layerwise@lr32 | — | 85.3 | 84.4 | — |
| taylor_layerwise@lr32 | — | 85.1 | 83.7 | — |
| taylor@lr32 | 86.1 | 84.9 | 84.1 | 83.8 |
| magnitude_layerwise | — | 84.0 | 81.6 | — |
| l1norm_layerwise | — | 84.6 | 82.4 | — |
| taylor_layerwise | — | 81.9 | 77.4 | — |
| magnitude | 86.0 | 84.7 | 79.4 | 71.5 |
| l1norm | 85.9 | 84.8 | 80.0 | 70.0 |
| taylor | 86.5 | 81.2 | 73.2 | 65.8 |

**wine**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 96.8 | 96.5 | 96.0 |
| atcp_plus_omp | — | 97.4 | 97.3 | 95.6 |
| atcp_plus_lr1 | — | 96.3 | 95.9 | 95.6 |
| magnitude_layerwise@lr32 | — | 93.7 | 93.1 | 91.0 |
| l1norm_layerwise@lr32 | — | 95.1 | 94.2 | 92.4 |
| taylor_layerwise@lr32 | — | 96.2 | 96.2 | 81.7 |
| taylor@lr32 | — | 96.0 | 95.4 | 91.1 |
| magnitude_layerwise | — | 70.1 | 67.4 | 58.8 |
| l1norm_layerwise | — | 71.6 | 71.1 | 59.6 |
| taylor_layerwise | — | 85.7 | 76.3 | 58.0 |
| magnitude | — | 84.7 | 74.4 | 60.2 |
| l1norm | — | 87.5 | 79.0 | 63.9 |
| taylor | — | 79.6 | 69.4 | 60.3 |

**digits**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 97.1 | 96.9 | 92.8 | — |
| atcp_plus_omp | 97.2 | 96.5 | 92.9 | — |
| atcp_plus_lr1 | 97.1 | 95.8 | 87.2 | — |
| magnitude_layerwise@lr32 | — | 93.7 | 92.2 | — |
| l1norm_layerwise@lr32 | — | 93.9 | 92.7 | — |
| taylor_layerwise@lr32 | — | 93.7 | 92.0 | — |
| taylor@lr32 | 94.5 | 94.6 | 91.6 | 76.1 |
| magnitude_layerwise | — | 90.0 | 83.8 | — |
| l1norm_layerwise | — | 90.5 | 84.8 | — |
| taylor_layerwise | — | 89.0 | 81.6 | — |
| magnitude | 96.7 | 92.6 | 71.3 | 36.5 |
| l1norm | 96.8 | 92.5 | 71.4 | 35.7 |
| taylor | 96.4 | 90.1 | 67.1 | 37.6 |

## Collapse rate (>10 pts below own dense model), targets >= 90 %

| method | collapse % |
|---|---|
| atcp_plus | 0.8 |
| atcp_plus_omp | 1.1 |
| plus_random | 2.8 |
| atcp_plus_nocomp | 4.7 |
| l1norm_layerwise@lr32 | 8.3 |
| magnitude_layerwise@lr32 | 8.6 |
| taylor_layerwise@lr32 | 13.6 |
| atcp_plus_lr1 | 17.5 |
| magnitude@lr32 | 23.9 |
| l1norm@lr32 | 23.9 |
| taylor@lr32 | 24.7 |
| l1norm_layerwise | 42.2 |
| magnitude_layerwise | 52.8 |
| taylor_layerwise | 55.6 |
| l1norm | 55.8 |
| taylor | 63.3 |
| magnitude | 65.8 |
| random | 71.1 |
