# Low / zero fine-tuning regime — ATCP++ vs baselines (HELD-OUT datasets, test, 20 fresh seeds 400-419)

Accuracy interpolated at realised parameter reduction; diff = ATCP++ minus competitor (accuracy points). ft epochs = total fine-tune epochs after pruning (0 = accuracy straight after pruning).


## fine-tune epochs = 0

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | magnitude_layerwise | 20 | +8.67 | +6.68 | 19/0/1 | 0.0000 | 0.0000 |
| pima | l1norm_layerwise | 20 | +8.42 | +8.04 | 20/0/0 | 0.0000 | 0.0000 |
| pima | taylor_layerwise | 20 | +11.57 | +7.74 | 20/0/0 | 0.0000 | 0.0000 |
| pima | taylor | 20 | +11.35 | +7.56 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | magnitude_layerwise | 20 | +34.20 | +34.17 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | l1norm_layerwise | 20 | +28.72 | +26.05 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | taylor_layerwise | 20 | +34.58 | +37.14 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | taylor | 20 | +36.47 | +36.75 | 20/0/0 | 0.0000 | 0.0000 |
| ionosphere | magnitude_layerwise | 20 | +19.68 | +16.83 | 19/0/1 | 0.0000 | 0.0000 |
| ionosphere | l1norm_layerwise | 20 | +16.75 | +11.60 | 19/0/1 | 0.0000 | 0.0000 |
| ionosphere | taylor_layerwise | 20 | +17.40 | +15.89 | 20/0/0 | 0.0000 | 0.0000 |
| ionosphere | taylor | 20 | +18.01 | +15.93 | 20/0/0 | 0.0000 | 0.0000 |
| spambase | magnitude_layerwise | 20 | +17.44 | +18.78 | 20/0/0 | 0.0000 | 0.0000 |
| spambase | l1norm_layerwise | 20 | +14.46 | +14.55 | 20/0/0 | 0.0000 | 0.0000 |
| spambase | taylor_layerwise | 20 | +26.39 | +23.85 | 20/0/0 | 0.0000 | 0.0000 |
| spambase | taylor | 20 | +25.35 | +22.72 | 20/0/0 | 0.0000 | 0.0000 |

**Holm-significant for ATCP++: 16 of 16; for a baseline: 0.**

Mean test accuracy (%) at realised reduction 90 / 95:

| dataset | method | 90% | 95% |
|---|---|---|---|
| pima | atcp_plus | 73.0 | 71.8 |
| pima | atcp_plus_nocomp | 66.3 | 62.7 |
| pima | magnitude_layerwise | 64.0 | 63.6 |
| pima | l1norm_layerwise | 64.3 | 64.1 |
| pima | taylor_layerwise | 60.9 | 60.8 |
| pima | taylor | 61.3 | 60.9 |
| vehicle | atcp_plus | 72.6 | 58.9 |
| vehicle | atcp_plus_nocomp | 53.0 | 40.9 |
| vehicle | magnitude_layerwise | 34.7 | 30.5 |
| vehicle | l1norm_layerwise | 40.5 | 35.7 |
| vehicle | taylor_layerwise | 34.1 | 29.3 |
| vehicle | taylor | 30.9 | 29.7 |
| ionosphere | atcp_plus | 92.9 | nan |
| ionosphere | atcp_plus_nocomp | 79.3 | nan |
| ionosphere | magnitude_layerwise | 72.8 | nan |
| ionosphere | l1norm_layerwise | 75.7 | nan |
| ionosphere | taylor_layerwise | 75.3 | nan |
| ionosphere | taylor | 74.6 | 70.8 |
| spambase | atcp_plus | 80.7 | nan |
| spambase | atcp_plus_nocomp | 70.8 | nan |
| spambase | magnitude_layerwise | 65.3 | nan |
| spambase | l1norm_layerwise | 68.7 | nan |
| spambase | taylor_layerwise | 54.5 | nan |
| spambase | taylor | 55.5 | 51.1 |

## fine-tune epochs = 1

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | magnitude_layerwise | 20 | +6.96 | +6.34 | 19/0/1 | 0.0000 | 0.0001 |
| pima | l1norm_layerwise | 20 | +5.97 | +5.54 | 20/0/0 | 0.0000 | 0.0001 |
| pima | taylor_layerwise | 20 | +9.33 | +7.08 | 20/0/0 | 0.0000 | 0.0001 |
| pima | taylor | 20 | +9.15 | +6.59 | 20/0/0 | 0.0000 | 0.0001 |
| pima | magnitude_layerwise@lr32 | 20 | +1.33 | +0.46 | 13/0/7 | 0.0826 | 0.6604 |
| pima | l1norm_layerwise@lr32 | 20 | +0.26 | +0.28 | 11/0/9 | 0.6215 | 1.0000 |
| pima | taylor_layerwise@lr32 | 20 | -0.12 | -0.24 | 10/0/10 | 0.8983 | 1.0000 |
| pima | taylor@lr32 | 20 | -0.34 | +0.24 | 11/0/9 | 0.6742 | 1.0000 |
| vehicle | magnitude_layerwise | 20 | +36.77 | +35.95 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | l1norm_layerwise | 20 | +31.55 | +30.47 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor_layerwise | 20 | +36.97 | +38.16 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor | 20 | +39.67 | +40.66 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | magnitude_layerwise@lr32 | 20 | +15.95 | +15.90 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | l1norm_layerwise@lr32 | 20 | +11.72 | +11.32 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor_layerwise@lr32 | 20 | +14.60 | +14.49 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor@lr32 | 20 | +13.97 | +13.45 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | magnitude_layerwise | 20 | +16.98 | +13.20 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | l1norm_layerwise | 20 | +14.33 | +9.03 | 19/0/1 | 0.0000 | 0.0001 |
| ionosphere | taylor_layerwise | 20 | +13.02 | +10.95 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | taylor | 20 | +14.33 | +12.80 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | magnitude_layerwise@lr32 | 20 | +1.02 | -0.46 | 9/0/11 | 0.5958 | 1.0000 |
| ionosphere | l1norm_layerwise@lr32 | 20 | +0.00 | -1.31 | 8/0/12 | 0.2774 | 1.0000 |
| ionosphere | taylor_layerwise@lr32 | 20 | +0.70 | +0.43 | 13/0/7 | 0.3118 | 1.0000 |
| ionosphere | taylor@lr32 | 20 | +1.46 | +0.06 | 11/0/9 | 0.5459 | 1.0000 |
| spambase | magnitude_layerwise | 20 | +8.63 | +8.36 | 20/0/0 | 0.0000 | 0.0001 |
| spambase | l1norm_layerwise | 20 | +7.89 | +6.72 | 20/0/0 | 0.0000 | 0.0001 |
| spambase | taylor_layerwise | 20 | +17.60 | +11.97 | 20/0/0 | 0.0000 | 0.0001 |
| spambase | taylor | 20 | +14.08 | +10.11 | 20/0/0 | 0.0000 | 0.0001 |
| spambase | magnitude_layerwise@lr32 | 20 | -0.75 | -0.77 | 3/0/17 | 0.0003 | 0.0026 |
| spambase | l1norm_layerwise@lr32 | 20 | -0.85 | -0.93 | 1/0/19 | 0.0000 | 0.0001 |
| spambase | taylor_layerwise@lr32 | 20 | -0.60 | -0.77 | 4/0/16 | 0.0049 | 0.0437 |
| spambase | taylor@lr32 | 20 | -0.81 | -0.74 | 2/0/18 | 0.0000 | 0.0001 |

**Holm-significant for ATCP++: 20 of 32; for a baseline: 4.**

Mean test accuracy (%) at realised reduction 90 / 95:

| dataset | method | 90% | 95% |
|---|---|---|---|
| pima | atcp_plus | 72.8 | 72.4 |
| pima | atcp_plus_nocomp | 73.2 | 71.0 |
| pima | magnitude_layerwise | 65.8 | 65.1 |
| pima | l1norm_layerwise | 66.8 | 66.1 |
| pima | taylor_layerwise | 63.2 | 62.9 |
| pima | taylor | 63.3 | 63.1 |
| pima | magnitude_layerwise@lr32 | 71.6 | 70.1 |
| pima | l1norm_layerwise@lr32 | 72.7 | 71.4 |
| pima | taylor_layerwise@lr32 | 73.1 | 71.6 |
| pima | taylor@lr32 | 73.6 | 71.9 |
| vehicle | atcp_plus | 74.4 | 70.4 |
| vehicle | atcp_plus_nocomp | 68.0 | 57.1 |
| vehicle | magnitude_layerwise | 38.0 | 32.1 |
| vehicle | l1norm_layerwise | 43.0 | 37.9 |
| vehicle | taylor_layerwise | 37.5 | 30.2 |
| vehicle | taylor | 33.3 | 30.2 |
| vehicle | magnitude_layerwise@lr32 | 59.9 | 51.3 |
| vehicle | l1norm_layerwise@lr32 | 63.9 | 56.4 |
| vehicle | taylor_layerwise@lr32 | 61.4 | 50.3 |
| vehicle | taylor@lr32 | 62.1 | 51.9 |
| ionosphere | atcp_plus | 92.6 | nan |
| ionosphere | atcp_plus_nocomp | 92.6 | nan |
| ionosphere | magnitude_layerwise | 75.1 | nan |
| ionosphere | l1norm_layerwise | 77.8 | nan |
| ionosphere | taylor_layerwise | 79.6 | nan |
| ionosphere | taylor | 78.0 | 72.3 |
| ionosphere | magnitude_layerwise@lr32 | 91.6 | nan |
| ionosphere | l1norm_layerwise@lr32 | 92.7 | nan |
| ionosphere | taylor_layerwise@lr32 | 92.6 | nan |
| ionosphere | taylor@lr32 | 91.2 | 85.2 |
| spambase | atcp_plus | 91.6 | nan |
| spambase | atcp_plus_nocomp | 92.9 | nan |
| spambase | magnitude_layerwise | 84.9 | nan |
| spambase | l1norm_layerwise | 85.5 | nan |
| spambase | taylor_layerwise | 73.8 | nan |
| spambase | taylor | 76.9 | 67.7 |
| spambase | magnitude_layerwise@lr32 | 92.4 | nan |
| spambase | l1norm_layerwise@lr32 | 92.5 | nan |
| spambase | taylor_layerwise@lr32 | 92.3 | nan |
| spambase | taylor@lr32 | 92.5 | 92.3 |

## fine-tune epochs = 3

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | magnitude_layerwise | 20 | +5.86 | +6.38 | 19/0/1 | 0.0000 | 0.0001 |
| pima | l1norm_layerwise | 20 | +4.54 | +4.69 | 20/0/0 | 0.0000 | 0.0001 |
| pima | taylor_layerwise | 20 | +5.56 | +5.63 | 20/0/0 | 0.0000 | 0.0001 |
| pima | taylor | 20 | +6.44 | +6.07 | 19/0/1 | 0.0000 | 0.0001 |
| pima | magnitude_layerwise@lr32 | 20 | -0.94 | -0.99 | 6/0/14 | 0.0362 | 0.2294 |
| pima | l1norm_layerwise@lr32 | 20 | -0.42 | -0.43 | 4/0/16 | 0.0328 | 0.2294 |
| pima | taylor_layerwise@lr32 | 20 | -1.52 | -2.04 | 4/0/16 | 0.0153 | 0.1378 |
| pima | taylor@lr32 | 20 | -1.40 | -1.15 | 4/0/16 | 0.0056 | 0.0614 |
| vehicle | magnitude_layerwise | 20 | +35.42 | +34.55 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | l1norm_layerwise | 20 | +31.19 | +30.67 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor_layerwise | 20 | +34.32 | +34.31 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor | 20 | +36.80 | +38.19 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | magnitude_layerwise@lr32 | 20 | +6.51 | +6.83 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | l1norm_layerwise@lr32 | 20 | +5.08 | +4.90 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor_layerwise@lr32 | 20 | +7.60 | +7.44 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor@lr32 | 20 | +6.67 | +7.11 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | magnitude_layerwise | 20 | +15.06 | +12.56 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | l1norm_layerwise | 20 | +12.85 | +5.53 | 18/0/2 | 0.0000 | 0.0001 |
| ionosphere | taylor_layerwise | 20 | +9.89 | +9.44 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | taylor | 20 | +11.20 | +7.34 | 19/0/1 | 0.0000 | 0.0001 |
| ionosphere | magnitude_layerwise@lr32 | 20 | +0.19 | +0.30 | 11/0/9 | 0.6477 | 1.0000 |
| ionosphere | l1norm_layerwise@lr32 | 20 | -0.43 | -0.70 | 6/0/14 | 0.0759 | 0.3034 |
| ionosphere | taylor_layerwise@lr32 | 20 | +0.42 | +0.91 | 12/0/8 | 0.3118 | 0.9354 |
| ionosphere | taylor@lr32 | 20 | +0.10 | -0.33 | 8/0/12 | 0.9273 | 1.0000 |
| spambase | magnitude_layerwise | 20 | +1.79 | +1.68 | 19/0/1 | 0.0000 | 0.0001 |
| spambase | l1norm_layerwise | 20 | +1.62 | +1.61 | 19/0/1 | 0.0000 | 0.0001 |
| spambase | taylor_layerwise | 20 | +2.38 | +1.93 | 20/0/0 | 0.0000 | 0.0001 |
| spambase | taylor | 20 | +2.16 | +1.33 | 19/0/1 | 0.0000 | 0.0001 |
| spambase | magnitude_layerwise@lr32 | 20 | -0.32 | -0.36 | 5/0/15 | 0.0266 | 0.2131 |
| spambase | l1norm_layerwise@lr32 | 20 | -0.38 | -0.35 | 4/0/16 | 0.0056 | 0.0614 |
| spambase | taylor_layerwise@lr32 | 20 | -0.33 | -0.29 | 8/0/12 | 0.0441 | 0.2294 |
| spambase | taylor@lr32 | 20 | -0.42 | -0.53 | 4/0/16 | 0.0020 | 0.0238 |

**Holm-significant for ATCP++: 20 of 32; for a baseline: 1.**

Mean test accuracy (%) at realised reduction 90 / 95:

| dataset | method | 90% | 95% |
|---|---|---|---|
| pima | atcp_plus | 72.3 | 72.6 |
| pima | atcp_plus_nocomp | 73.2 | 73.2 |
| pima | magnitude_layerwise | 66.7 | 65.9 |
| pima | l1norm_layerwise | 68.2 | 66.8 |
| pima | taylor_layerwise | 67.0 | 65.8 |
| pima | taylor | 66.1 | 64.9 |
| pima | magnitude_layerwise@lr32 | 73.4 | 73.4 |
| pima | l1norm_layerwise@lr32 | 72.9 | 72.8 |
| pima | taylor_layerwise@lr32 | 73.9 | 74.1 |
| pima | taylor@lr32 | 73.7 | 74.1 |
| vehicle | atcp_plus | 76.2 | 74.0 |
| vehicle | atcp_plus_nocomp | 74.2 | 69.3 |
| vehicle | magnitude_layerwise | 41.6 | 36.3 |
| vehicle | l1norm_layerwise | 45.4 | 41.4 |
| vehicle | taylor_layerwise | 43.4 | 32.6 |
| vehicle | taylor | 40.3 | 32.2 |
| vehicle | magnitude_layerwise@lr32 | 70.3 | 66.3 |
| vehicle | l1norm_layerwise@lr32 | 71.3 | 68.6 |
| vehicle | taylor_layerwise@lr32 | 69.9 | 62.5 |
| vehicle | taylor@lr32 | 70.5 | 64.8 |
| ionosphere | atcp_plus | 93.8 | nan |
| ionosphere | atcp_plus_nocomp | 92.9 | nan |
| ionosphere | magnitude_layerwise | 78.1 | nan |
| ionosphere | l1norm_layerwise | 80.5 | nan |
| ionosphere | taylor_layerwise | 84.1 | nan |
| ionosphere | taylor | 82.3 | 74.2 |
| ionosphere | magnitude_layerwise@lr32 | 93.5 | nan |
| ionosphere | l1norm_layerwise@lr32 | 94.1 | nan |
| ionosphere | taylor_layerwise@lr32 | 93.3 | nan |
| ionosphere | taylor@lr32 | 93.7 | 91.5 |
| spambase | atcp_plus | 92.4 | nan |
| spambase | atcp_plus_nocomp | 93.0 | nan |
| spambase | magnitude_layerwise | 90.7 | nan |
| spambase | l1norm_layerwise | 90.9 | nan |
| spambase | taylor_layerwise | 89.9 | nan |
| spambase | taylor | 90.3 | 87.4 |
| spambase | magnitude_layerwise@lr32 | 92.7 | nan |
| spambase | l1norm_layerwise@lr32 | 92.8 | nan |
| spambase | taylor_layerwise@lr32 | 92.8 | nan |
| spambase | taylor@lr32 | 92.9 | 92.7 |
