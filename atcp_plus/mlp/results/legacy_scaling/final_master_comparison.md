# ATCP++ v3 — final confirmatory results

Datasets: titanic, breast_cancer, banknote, sonar, wine, digits; 20 fresh seeds (200-219) never used in any design decision. TEST accuracy, interpolated at **realised** parameter reduction; differences = ATCP++ minus competitor in accuracy points, paired by seed. ATCP++ uses fine-tune lr x16; each baseline uses its validation-optimal lr (x32) in PRIMARY.


## PRIMARY — vs baselines with tuned fine-tuning, HIGH compression (85–95 %)

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise@lr32 | 20 | -0.37 | -0.43 | 8/0/12 | 0.4749 | 1.0000 |
| titanic | l1norm_layerwise@lr32 | 20 | -0.50 | -0.48 | 8/0/12 | 0.1769 | 1.0000 |
| titanic | taylor_layerwise@lr32 | 20 | +0.15 | +0.14 | 10/0/10 | 0.9273 | 1.0000 |
| titanic | taylor@lr32 | 20 | -0.23 | -0.29 | 8/0/12 | 0.4980 | 1.0000 |
| breast_cancer | magnitude_layerwise@lr32 | 20 | -0.16 | -0.21 | 9/0/11 | 0.3488 | 1.0000 |
| breast_cancer | l1norm_layerwise@lr32 | 20 | -0.25 | -0.19 | 8/0/12 | 0.1650 | 1.0000 |
| breast_cancer | taylor_layerwise@lr32 | 20 | -0.08 | +0.02 | 10/0/10 | 0.7562 | 1.0000 |
| breast_cancer | taylor@lr32 | 20 | -0.10 | -0.12 | 9/0/11 | 0.7012 | 1.0000 |
| banknote | magnitude_layerwise@lr32 | 20 | +0.00 | +0.00 | 1/19/0 | 0.3173 | 1.0000 |
| banknote | l1norm_layerwise@lr32 | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| banknote | taylor_layerwise@lr32 | 20 | +0.00 | +0.00 | 2/18/0 | 0.1797 | 1.0000 |
| banknote | taylor@lr32 | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| sonar | magnitude_layerwise@lr32 | 20 | +1.41 | +1.84 | 13/0/7 | 0.0826 | 1.0000 |
| sonar | l1norm_layerwise@lr32 | 20 | +1.70 | +1.51 | 12/0/8 | 0.0484 | 0.8235 |
| sonar | taylor_layerwise@lr32 | 20 | +1.45 | +0.49 | 12/0/8 | 0.1650 | 1.0000 |
| sonar | taylor@lr32 | 20 | +0.75 | +1.12 | 11/0/9 | 0.3683 | 1.0000 |
| wine | magnitude_layerwise@lr32 | 20 | +2.57 | +1.35 | 17/1/2 | 0.0011 | 0.0212 |
| wine | l1norm_layerwise@lr32 | 20 | +2.36 | +1.04 | 12/1/7 | 0.0442 | 0.7958 |
| wine | taylor_layerwise@lr32 | 20 | +4.93 | +6.72 | 15/0/5 | 0.0009 | 0.0170 |
| wine | taylor@lr32 | 20 | +1.38 | +0.58 | 12/0/8 | 0.2943 | 1.0000 |
| digits | magnitude_layerwise@lr32 | 20 | +2.17 | +2.14 | 20/0/0 | 0.0000 | 0.0000 |
| digits | l1norm_layerwise@lr32 | 20 | +2.37 | +2.25 | 20/0/0 | 0.0000 | 0.0000 |
| digits | taylor_layerwise@lr32 | 20 | +1.70 | +1.69 | 19/0/1 | 0.0000 | 0.0001 |
| digits | taylor@lr32 | 20 | +2.35 | +2.42 | 20/0/0 | 0.0000 | 0.0000 |

**Holm-significant (<0.05) in favour of ATCP++: 6 of 24; in favour of the competitor: 0.**

## SECONDARY (a) — vs baselines under the original protocol, HIGH compression

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise | 20 | +0.17 | +0.39 | 12/0/8 | 0.7841 | 1.0000 |
| titanic | l1norm_layerwise | 20 | -0.24 | -0.07 | 9/0/11 | 0.7562 | 1.0000 |
| titanic | taylor_layerwise | 20 | +0.99 | +0.62 | 11/0/9 | 0.1769 | 1.0000 |
| titanic | magnitude | 20 | +0.10 | +0.15 | 11/0/9 | 0.7841 | 1.0000 |
| titanic | l1norm | 20 | -0.47 | -0.42 | 8/0/12 | 0.3300 | 1.0000 |
| titanic | taylor | 20 | +0.23 | +0.17 | 11/0/9 | 0.7841 | 1.0000 |
| breast_cancer | magnitude_layerwise | 20 | +3.59 | +0.87 | 13/0/7 | 0.0153 | 0.1531 |
| breast_cancer | l1norm_layerwise | 20 | +3.79 | +0.02 | 11/0/9 | 0.1769 | 1.0000 |
| breast_cancer | taylor_layerwise | 20 | +3.92 | -0.33 | 7/0/13 | 0.7285 | 1.0000 |
| breast_cancer | magnitude | 20 | +8.07 | +4.87 | 18/0/2 | 0.0000 | 0.0004 |
| breast_cancer | l1norm | 20 | +5.81 | +1.43 | 14/0/6 | 0.0073 | 0.0803 |
| breast_cancer | taylor | 20 | +4.02 | +0.43 | 14/0/6 | 0.0296 | 0.2662 |
| banknote | magnitude_layerwise | 20 | +0.95 | +0.71 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | l1norm_layerwise | 20 | +0.50 | +0.21 | 18/2/0 | 0.0002 | 0.0033 |
| banknote | taylor_layerwise | 20 | +0.54 | +0.26 | 18/2/0 | 0.0002 | 0.0033 |
| banknote | magnitude | 20 | +0.95 | +0.65 | 19/1/0 | 0.0001 | 0.0025 |
| banknote | l1norm | 20 | +0.23 | +0.28 | 17/3/0 | 0.0003 | 0.0039 |
| banknote | taylor | 20 | +0.39 | +0.14 | 17/3/0 | 0.0003 | 0.0039 |
| sonar | magnitude_layerwise | 20 | +5.83 | +5.79 | 19/0/1 | 0.0000 | 0.0004 |
| sonar | l1norm_layerwise | 20 | +4.63 | +2.97 | 16/0/4 | 0.0003 | 0.0039 |
| sonar | taylor_layerwise | 20 | +8.84 | +7.94 | 19/0/1 | 0.0000 | 0.0005 |
| sonar | magnitude | 20 | +5.85 | +6.37 | 18/0/2 | 0.0001 | 0.0025 |
| sonar | l1norm | 20 | +5.13 | +4.02 | 18/0/2 | 0.0003 | 0.0039 |
| sonar | taylor | 20 | +10.38 | +8.32 | 19/0/1 | 0.0000 | 0.0001 |
| wine | magnitude_layerwise | 20 | +29.60 | +27.32 | 20/0/0 | 0.0000 | 0.0001 |
| wine | l1norm_layerwise | 20 | +29.89 | +32.32 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor_layerwise | 20 | +24.53 | +23.60 | 20/0/0 | 0.0000 | 0.0001 |
| wine | magnitude | 20 | +23.69 | +22.85 | 20/0/0 | 0.0000 | 0.0001 |
| wine | l1norm | 20 | +22.58 | +21.72 | 19/0/1 | 0.0000 | 0.0001 |
| wine | taylor | 20 | +28.06 | +27.08 | 20/0/0 | 0.0000 | 0.0001 |
| digits | magnitude_layerwise | 20 | +19.04 | +18.82 | 20/0/0 | 0.0000 | 0.0001 |
| digits | l1norm_layerwise | 20 | +17.95 | +18.26 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor_layerwise | 20 | +20.76 | +21.54 | 20/0/0 | 0.0000 | 0.0001 |
| digits | magnitude | 20 | +21.39 | +21.34 | 20/0/0 | 0.0000 | 0.0001 |
| digits | l1norm | 20 | +21.84 | +22.61 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor | 20 | +24.61 | +24.15 | 20/0/0 | 0.0000 | 0.0001 |

**Holm-significant (<0.05) in favour of ATCP++: 25 of 36; in favour of the competitor: 0.**

## SECONDARY (b) — vs tuned baselines, LOW/MID compression (50–80 %)

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise@lr32 | 20 | -0.89 | -0.74 | 6/0/14 | 0.0240 | 0.3114 |
| titanic | l1norm_layerwise@lr32 | 20 | -1.22 | -1.36 | 3/0/17 | 0.0049 | 0.0826 |
| titanic | taylor_layerwise@lr32 | 20 | -0.73 | -0.77 | 4/0/16 | 0.0215 | 0.3008 |
| titanic | taylor@lr32 | 20 | -0.85 | -0.79 | 4/0/16 | 0.0153 | 0.2450 |
| breast_cancer | magnitude_layerwise@lr32 | 20 | -0.04 | +0.00 | 10/2/8 | 0.8107 | 1.0000 |
| breast_cancer | l1norm_layerwise@lr32 | 20 | -0.11 | -0.15 | 8/1/11 | 0.4938 | 1.0000 |
| breast_cancer | taylor_layerwise@lr32 | 20 | -0.16 | -0.15 | 7/1/12 | 0.5730 | 1.0000 |
| breast_cancer | taylor@lr32 | 20 | -0.14 | -0.37 | 9/0/11 | 0.6141 | 1.0000 |
| banknote | magnitude_layerwise@lr32 | 0 | +nan | +nan | 0/0/0 | nan | nan |
| banknote | l1norm_layerwise@lr32 | 0 | +nan | +nan | 0/0/0 | nan | nan |
| banknote | taylor_layerwise@lr32 | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| banknote | taylor@lr32 | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| sonar | magnitude_layerwise@lr32 | 20 | +1.07 | +0.42 | 11/1/8 | 0.2431 | 1.0000 |
| sonar | l1norm_layerwise@lr32 | 20 | +1.93 | +1.91 | 12/1/7 | 0.0269 | 0.3223 |
| sonar | taylor_layerwise@lr32 | 20 | +0.90 | +1.85 | 12/0/8 | 0.2943 | 1.0000 |
| sonar | taylor@lr32 | 20 | +0.78 | +0.67 | 12/0/8 | 0.2548 | 1.0000 |
| wine | magnitude_layerwise@lr32 | 20 | +2.97 | +2.22 | 17/1/2 | 0.0004 | 0.0076 |
| wine | l1norm_layerwise@lr32 | 20 | +1.44 | +1.39 | 14/1/5 | 0.0175 | 0.2627 |
| wine | taylor_layerwise@lr32 | 20 | +0.43 | -0.18 | 7/2/11 | 0.6630 | 1.0000 |
| wine | taylor@lr32 | 20 | +0.59 | +0.00 | 9/5/6 | 0.3475 | 1.0000 |
| digits | magnitude_layerwise@lr32 | 20 | +2.35 | +2.19 | 19/0/1 | 0.0000 | 0.0002 |
| digits | l1norm_layerwise@lr32 | 20 | +2.47 | +2.44 | 20/0/0 | 0.0000 | 0.0000 |
| digits | taylor_layerwise@lr32 | 20 | +2.00 | +1.83 | 19/0/1 | 0.0000 | 0.0001 |
| digits | taylor@lr32 | 20 | +1.68 | +1.60 | 20/0/0 | 0.0000 | 0.0000 |

**Holm-significant (<0.05) in favour of ATCP++: 5 of 22; in favour of the competitor: 0.**

## ABLATIONS & VARIANTS, HIGH compression

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | atcp_plus_lr1 | 20 | -0.41 | -0.00 | 10/0/10 | 0.3118 | 1.0000 |
| titanic | atcp_plus_omp | 20 | +0.07 | +0.12 | 11/0/9 | 0.5217 | 1.0000 |
| titanic | atcp_plus_nocomp | 20 | -0.11 | -0.04 | 9/0/11 | 0.5217 | 1.0000 |
| titanic | plus_random | 20 | +0.11 | +0.38 | 13/0/7 | 0.4304 | 1.0000 |
| breast_cancer | atcp_plus_lr1 | 20 | -0.32 | -0.38 | 5/0/15 | 0.0637 | 1.0000 |
| breast_cancer | atcp_plus_omp | 20 | +0.01 | +0.08 | 12/0/8 | 0.7794 | 1.0000 |
| breast_cancer | atcp_plus_nocomp | 20 | -0.57 | -0.59 | 5/0/15 | 0.0080 | 0.1606 |
| breast_cancer | plus_random | 20 | -0.25 | -0.11 | 8/0/12 | 0.2305 | 1.0000 |
| banknote | atcp_plus_lr1 | 20 | +0.00 | +0.00 | 1/19/0 | 0.3173 | 1.0000 |
| banknote | atcp_plus_omp | 20 | +0.00 | +0.00 | 1/19/0 | 0.3173 | 1.0000 |
| banknote | atcp_plus_nocomp | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| banknote | plus_random | 20 | +0.00 | +0.00 | 0/20/0 | 1.0000 | 1.0000 |
| sonar | atcp_plus_lr1 | 20 | +1.55 | +1.57 | 15/0/5 | 0.0027 | 0.0597 |
| sonar | atcp_plus_omp | 20 | +0.73 | +0.80 | 11/0/9 | 0.3488 | 1.0000 |
| sonar | atcp_plus_nocomp | 20 | -0.80 | -0.42 | 6/0/14 | 0.1327 | 1.0000 |
| sonar | plus_random | 20 | +1.22 | +0.20 | 13/0/7 | 0.1769 | 1.0000 |
| wine | atcp_plus_lr1 | 20 | +1.04 | +0.27 | 12/1/7 | 0.1474 | 1.0000 |
| wine | atcp_plus_omp | 20 | +0.02 | +0.06 | 10/3/7 | 0.9622 | 1.0000 |
| wine | atcp_plus_nocomp | 20 | +0.06 | +0.00 | 7/5/8 | 1.0000 | 1.0000 |
| wine | plus_random | 20 | +1.12 | +0.77 | 11/0/9 | 0.4438 | 1.0000 |
| digits | atcp_plus_lr1 | 20 | +4.51 | +4.60 | 20/0/0 | 0.0000 | 0.0000 |
| digits | atcp_plus_omp | 20 | -0.23 | -0.19 | 7/0/13 | 0.2611 | 1.0000 |
| digits | atcp_plus_nocomp | 20 | +1.31 | +1.32 | 17/0/3 | 0.0000 | 0.0008 |
| digits | plus_random | 20 | +0.88 | +1.10 | 15/0/5 | 0.0056 | 0.1172 |

**Holm-significant (<0.05) in favour of ATCP++: 2 of 24; in favour of the competitor: 0.**

## Primary summary per dataset (mean over the 4 tuned baselines)

| dataset | mean diff | best single baseline diff | worst |
|---|---|---|---|
| banknote | +0.00 | +0.00 | +0.00 |
| breast_cancer | -0.15 | -0.25 | -0.08 |
| digits | +2.15 | +1.70 | +2.37 |
| sonar | +1.33 | +0.75 | +1.70 |
| titanic | -0.24 | -0.50 | +0.15 |
| wine | +2.81 | +1.38 | +4.93 |

## Mean test accuracy (%) at realised params reduction


**titanic**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 78.7 | 79.0 | 79.1 |
| atcp_plus_omp | — | 78.8 | 78.9 | 78.9 |
| atcp_plus_lr1 | — | 79.5 | 79.5 | 79.3 |
| magnitude_layerwise@lr32 | — | 79.6 | 79.4 | 79.2 |
| l1norm_layerwise@lr32 | — | 79.9 | 79.7 | 79.0 |
| taylor_layerwise@lr32 | — | 79.4 | 78.9 | 78.6 |
| taylor@lr32 | — | 79.4 | 79.4 | 78.9 |
| magnitude_layerwise | — | 80.9 | 79.8 | 76.2 |
| l1norm_layerwise | — | 80.3 | 79.7 | 78.0 |
| taylor_layerwise | — | 79.5 | 78.8 | 75.8 |
| magnitude | — | 79.8 | 80.0 | 77.0 |
| l1norm | — | 79.7 | 79.8 | 79.0 |
| taylor | — | 79.9 | 79.7 | 77.0 |

**breast_cancer**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 97.3 | 97.1 | 97.3 | — |
| atcp_plus_omp | 97.0 | 97.2 | 97.3 | — |
| atcp_plus_lr1 | 98.1 | 97.8 | 97.6 | — |
| magnitude_layerwise@lr32 | 98.0 | 97.2 | 97.4 | — |
| l1norm_layerwise@lr32 | — | 97.3 | 97.5 | — |
| taylor_layerwise@lr32 | — | 97.3 | 97.3 | — |
| taylor@lr32 | 97.3 | 97.4 | 97.3 | 97.5 |
| magnitude_layerwise | 98.2 | 97.1 | 95.4 | — |
| l1norm_layerwise | — | 97.3 | 95.8 | — |
| taylor_layerwise | — | 96.6 | 94.2 | — |
| magnitude | 98.2 | 96.1 | 89.9 | 77.8 |
| l1norm | 98.4 | 97.7 | 92.1 | 81.0 |
| taylor | 98.3 | 97.4 | 93.7 | 86.4 |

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
| magnitude_layerwise | — | — | 99.2 | 98.3 |
| l1norm_layerwise | — | — | 99.6 | 99.1 |
| taylor_layerwise | — | 99.8 | 99.5 | 99.1 |
| magnitude | — | 99.7 | 99.3 | 98.3 |
| l1norm | — | 100.0 | 100.0 | 99.3 |
| taylor | — | 99.9 | 99.7 | 99.3 |

**sonar**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 85.5 | 86.3 | 86.0 | — |
| atcp_plus_omp | 84.8 | 85.3 | 85.3 | — |
| atcp_plus_lr1 | 86.3 | 85.6 | 84.3 | — |
| magnitude_layerwise@lr32 | — | 85.3 | 84.3 | — |
| l1norm_layerwise@lr32 | — | 84.4 | 84.4 | — |
| taylor_layerwise@lr32 | — | 85.4 | 84.6 | — |
| taylor@lr32 | 85.0 | 85.3 | 85.4 | 83.8 |
| magnitude_layerwise | — | 84.0 | 81.2 | — |
| l1norm_layerwise | — | 84.4 | 82.1 | — |
| taylor_layerwise | — | 82.4 | 78.7 | — |
| magnitude | 86.5 | 84.7 | 79.9 | 71.8 |
| l1norm | 85.8 | 84.9 | 80.9 | 71.9 |
| taylor | 86.7 | 82.3 | 75.0 | 67.1 |

**wine**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | — | 97.0 | 96.8 | 95.9 |
| atcp_plus_omp | — | 96.8 | 96.6 | 96.1 |
| atcp_plus_lr1 | — | 96.0 | 95.6 | 95.0 |
| magnitude_layerwise@lr32 | — | 94.0 | 94.0 | 93.7 |
| l1norm_layerwise@lr32 | — | 95.6 | 95.2 | 92.2 |
| taylor_layerwise@lr32 | — | 96.6 | 96.8 | 82.1 |
| taylor@lr32 | — | 96.7 | 96.5 | 92.2 |
| magnitude_layerwise | — | 70.8 | 69.1 | 62.7 |
| l1norm_layerwise | — | 71.6 | 70.5 | 60.0 |
| taylor_layerwise | — | 87.0 | 78.5 | 57.5 |
| magnitude | — | 86.0 | 76.9 | 63.0 |
| l1norm | — | 87.3 | 78.6 | 63.1 |
| taylor | — | 81.1 | 71.5 | 60.1 |

**digits**

| method | 60% | 80% | 90% | 95% |
|---|---|---|---|---|
| atcp_plus | 97.1 | 96.8 | 92.7 | — |
| atcp_plus_omp | 96.9 | 96.4 | 93.0 | — |
| atcp_plus_lr1 | 97.1 | 95.6 | 87.8 | — |
| magnitude_layerwise@lr32 | — | 93.6 | 91.9 | — |
| l1norm_layerwise@lr32 | — | 93.6 | 92.0 | — |
| taylor_layerwise@lr32 | — | 94.2 | 92.7 | — |
| taylor@lr32 | 95.6 | 94.9 | 92.3 | 76.2 |
| magnitude_layerwise | — | 90.1 | 84.2 | — |
| l1norm_layerwise | — | 90.8 | 85.4 | — |
| taylor_layerwise | — | 88.8 | 81.1 | — |
| magnitude | 96.5 | 92.5 | 71.9 | 34.8 |
| l1norm | 96.6 | 91.5 | 71.1 | 37.3 |
| taylor | 96.5 | 90.4 | 67.2 | 37.7 |

## Collapse rate (>10 pts below own dense model), targets >= 90 %

| method | collapse % |
|---|---|
| atcp_plus | 0.0 |
| atcp_plus_omp | 1.1 |
| plus_random | 2.8 |
| atcp_plus_nocomp | 4.7 |
| magnitude_layerwise@lr32 | 6.9 |
| l1norm_layerwise@lr32 | 9.2 |
| taylor_layerwise@lr32 | 14.4 |
| atcp_plus_lr1 | 16.7 |
| magnitude@lr32 | 23.6 |
| l1norm@lr32 | 23.6 |
| taylor@lr32 | 23.9 |
| l1norm_layerwise | 44.2 |
| magnitude_layerwise | 50.0 |
| taylor_layerwise | 54.4 |
| l1norm | 57.2 |
| taylor | 63.3 |
| magnitude | 66.1 |
| random | 70.0 |
