# Low / zero fine-tuning regime — ATCP++ vs baselines (HELD-OUT datasets, test, 20 fresh seeds 400-419)

Accuracy interpolated at realised parameter reduction; diff = ATCP++ minus competitor (accuracy points). ft epochs = total fine-tune epochs after pruning (0 = accuracy straight after pruning).


## fine-tune epochs = 0

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | magnitude_layerwise | 20 | +9.14 | +7.22 | 19/0/1 | 0.0000 | 0.0000 |
| pima | l1norm_layerwise | 20 | +9.01 | +6.93 | 20/0/0 | 0.0000 | 0.0000 |
| pima | taylor_layerwise | 20 | +12.42 | +7.88 | 19/0/1 | 0.0000 | 0.0000 |
| pima | taylor | 20 | +11.53 | +8.47 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | magnitude_layerwise | 20 | +33.59 | +35.63 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | l1norm_layerwise | 20 | +27.48 | +27.06 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | taylor_layerwise | 20 | +36.43 | +39.02 | 20/0/0 | 0.0000 | 0.0000 |
| vehicle | taylor | 20 | +36.37 | +38.41 | 20/0/0 | 0.0000 | 0.0000 |
| ionosphere | magnitude_layerwise | 20 | +19.56 | +15.43 | 20/0/0 | 0.0000 | 0.0000 |
| ionosphere | l1norm_layerwise | 20 | +17.60 | +12.33 | 20/0/0 | 0.0000 | 0.0000 |
| ionosphere | taylor_layerwise | 20 | +17.53 | +16.21 | 20/0/0 | 0.0000 | 0.0000 |
| ionosphere | taylor | 20 | +17.15 | +16.15 | 20/0/0 | 0.0000 | 0.0000 |
| spambase | magnitude_layerwise | 20 | +19.11 | +19.75 | 20/0/0 | 0.0000 | 0.0000 |
| spambase | l1norm_layerwise | 20 | +13.74 | +12.49 | 20/0/0 | 0.0000 | 0.0000 |
| spambase | taylor_layerwise | 20 | +25.75 | +24.90 | 20/0/0 | 0.0000 | 0.0000 |
| spambase | taylor | 20 | +25.08 | +22.58 | 20/0/0 | 0.0000 | 0.0000 |

**Holm-significant for ATCP++: 16 of 16; for a baseline: 0.**

Mean test accuracy (%) at realised reduction 90 / 95:

| dataset | method | 90% | 95% |
|---|---|---|---|
| pima | atcp_plus | 73.3 | 72.2 |
| pima | atcp_plus_nocomp | 67.6 | 64.6 |
| pima | magnitude_layerwise | 63.8 | 63.4 |
| pima | l1norm_layerwise | 63.7 | 64.4 |
| pima | taylor_layerwise | 60.5 | 60.1 |
| pima | taylor | 61.7 | 60.4 |
| vehicle | atcp_plus | 73.4 | 59.5 |
| vehicle | atcp_plus_nocomp | 51.6 | 40.6 |
| vehicle | magnitude_layerwise | 35.9 | 32.0 |
| vehicle | l1norm_layerwise | 42.9 | 37.1 |
| vehicle | taylor_layerwise | 32.5 | 29.2 |
| vehicle | taylor | 32.4 | 29.8 |
| ionosphere | atcp_plus | 92.3 | nan |
| ionosphere | atcp_plus_nocomp | 80.2 | nan |
| ionosphere | magnitude_layerwise | 72.3 | nan |
| ionosphere | l1norm_layerwise | 74.2 | nan |
| ionosphere | taylor_layerwise | 74.5 | nan |
| ionosphere | taylor | 74.8 | 70.8 |
| spambase | atcp_plus | 81.4 | nan |
| spambase | atcp_plus_nocomp | 70.6 | nan |
| spambase | magnitude_layerwise | 64.3 | nan |
| spambase | l1norm_layerwise | 70.6 | nan |
| spambase | taylor_layerwise | 55.9 | nan |
| spambase | taylor | 56.1 | 53.1 |

## fine-tune epochs = 1

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | magnitude_layerwise | 20 | +7.32 | +6.35 | 19/0/1 | 0.0000 | 0.0001 |
| pima | l1norm_layerwise | 20 | +7.02 | +6.80 | 19/0/1 | 0.0000 | 0.0001 |
| pima | taylor_layerwise | 20 | +10.44 | +6.99 | 20/0/0 | 0.0000 | 0.0001 |
| pima | taylor | 20 | +9.56 | +7.72 | 20/0/0 | 0.0000 | 0.0001 |
| pima | magnitude_layerwise@lr32 | 20 | +1.54 | +0.87 | 14/0/6 | 0.0172 | 0.1375 |
| pima | l1norm_layerwise@lr32 | 20 | +1.15 | -0.21 | 9/0/11 | 0.4749 | 1.0000 |
| pima | taylor_layerwise@lr32 | 20 | +0.26 | -0.02 | 9/0/11 | 0.7012 | 1.0000 |
| pima | taylor@lr32 | 20 | +0.38 | +1.00 | 13/0/7 | 0.3884 | 1.0000 |
| vehicle | magnitude_layerwise | 20 | +35.33 | +36.89 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | l1norm_layerwise | 20 | +29.06 | +28.02 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor_layerwise | 20 | +37.76 | +40.76 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor | 20 | +38.02 | +40.11 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | magnitude_layerwise@lr32 | 20 | +15.09 | +13.29 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | l1norm_layerwise@lr32 | 20 | +11.39 | +9.93 | 19/0/1 | 0.0000 | 0.0001 |
| vehicle | taylor_layerwise@lr32 | 20 | +14.14 | +14.26 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor@lr32 | 20 | +13.91 | +13.74 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | magnitude_layerwise | 20 | +18.32 | +15.73 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | l1norm_layerwise | 20 | +15.71 | +13.59 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | taylor_layerwise | 20 | +13.44 | +12.80 | 19/0/1 | 0.0000 | 0.0001 |
| ionosphere | taylor | 20 | +14.19 | +13.88 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | magnitude_layerwise@lr32 | 20 | +2.11 | -0.47 | 9/0/11 | 0.9563 | 1.0000 |
| ionosphere | l1norm_layerwise@lr32 | 20 | +1.74 | -0.78 | 9/0/11 | 0.5706 | 1.0000 |
| ionosphere | taylor_layerwise@lr32 | 20 | +0.83 | +0.72 | 11/0/9 | 0.2611 | 1.0000 |
| ionosphere | taylor@lr32 | 20 | +1.22 | +0.30 | 11/0/9 | 0.1650 | 1.0000 |
| spambase | magnitude_layerwise | 20 | +8.93 | +7.85 | 20/0/0 | 0.0000 | 0.0001 |
| spambase | l1norm_layerwise | 20 | +8.55 | +6.41 | 20/0/0 | 0.0000 | 0.0001 |
| spambase | taylor_layerwise | 20 | +17.60 | +13.32 | 20/0/0 | 0.0000 | 0.0001 |
| spambase | taylor | 20 | +16.22 | +12.29 | 20/0/0 | 0.0000 | 0.0001 |
| spambase | magnitude_layerwise@lr32 | 20 | -0.75 | -0.65 | 1/0/19 | 0.0000 | 0.0001 |
| spambase | l1norm_layerwise@lr32 | 20 | -0.87 | -0.81 | 0/0/20 | 0.0000 | 0.0001 |
| spambase | taylor_layerwise@lr32 | 20 | -0.52 | -0.59 | 5/0/15 | 0.0136 | 0.1225 |
| spambase | taylor@lr32 | 20 | -0.58 | -0.75 | 2/0/18 | 0.0027 | 0.0271 |

**Holm-significant for ATCP++: 20 of 32; for a baseline: 3.**

Mean test accuracy (%) at realised reduction 90 / 95:

| dataset | method | 90% | 95% |
|---|---|---|---|
| pima | atcp_plus | 73.2 | 72.9 |
| pima | atcp_plus_nocomp | 72.9 | 70.7 |
| pima | magnitude_layerwise | 65.9 | 65.0 |
| pima | l1norm_layerwise | 66.0 | 66.1 |
| pima | taylor_layerwise | 62.7 | 61.6 |
| pima | taylor | 63.8 | 62.2 |
| pima | magnitude_layerwise@lr32 | 72.0 | 70.2 |
| pima | l1norm_layerwise@lr32 | 72.3 | 70.8 |
| pima | taylor_layerwise@lr32 | 73.3 | 71.5 |
| pima | taylor@lr32 | 73.5 | 71.5 |
| vehicle | atcp_plus | 73.8 | 70.0 |
| vehicle | atcp_plus_nocomp | 68.2 | 57.8 |
| vehicle | magnitude_layerwise | 38.5 | 33.7 |
| vehicle | l1norm_layerwise | 45.2 | 39.6 |
| vehicle | taylor_layerwise | 35.6 | 30.1 |
| vehicle | taylor | 35.1 | 30.6 |
| vehicle | magnitude_layerwise@lr32 | 59.8 | 52.3 |
| vehicle | l1norm_layerwise@lr32 | 63.6 | 56.4 |
| vehicle | taylor_layerwise@lr32 | 61.6 | 49.6 |
| vehicle | taylor@lr32 | 61.5 | 51.7 |
| ionosphere | atcp_plus | 92.7 | nan |
| ionosphere | atcp_plus_nocomp | 92.6 | nan |
| ionosphere | magnitude_layerwise | 73.9 | nan |
| ionosphere | l1norm_layerwise | 76.5 | nan |
| ionosphere | taylor_layerwise | 79.2 | nan |
| ionosphere | taylor | 78.2 | 72.6 |
| ionosphere | magnitude_layerwise@lr32 | 90.5 | nan |
| ionosphere | l1norm_layerwise@lr32 | 91.0 | nan |
| ionosphere | taylor_layerwise@lr32 | 92.5 | nan |
| ionosphere | taylor@lr32 | 91.5 | 85.5 |
| spambase | atcp_plus | 91.7 | nan |
| spambase | atcp_plus_nocomp | 93.0 | nan |
| spambase | magnitude_layerwise | 85.1 | nan |
| spambase | l1norm_layerwise | 85.3 | nan |
| spambase | taylor_layerwise | 74.1 | nan |
| spambase | taylor | 74.5 | 68.0 |
| spambase | magnitude_layerwise@lr32 | 92.5 | nan |
| spambase | l1norm_layerwise@lr32 | 92.6 | nan |
| spambase | taylor_layerwise@lr32 | 92.3 | nan |
| spambase | taylor@lr32 | 92.3 | 92.3 |

## fine-tune epochs = 3

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| pima | magnitude_layerwise | 20 | +6.04 | +6.71 | 19/0/1 | 0.0000 | 0.0001 |
| pima | l1norm_layerwise | 20 | +4.89 | +4.74 | 18/0/2 | 0.0000 | 0.0002 |
| pima | taylor_layerwise | 20 | +6.95 | +6.98 | 19/0/1 | 0.0000 | 0.0001 |
| pima | taylor | 20 | +6.91 | +6.28 | 19/0/1 | 0.0000 | 0.0001 |
| pima | magnitude_layerwise@lr32 | 20 | -0.61 | -0.80 | 6/0/14 | 0.2774 | 1.0000 |
| pima | l1norm_layerwise@lr32 | 20 | -0.10 | -0.19 | 10/0/10 | 0.8695 | 1.0000 |
| pima | taylor_layerwise@lr32 | 20 | -0.82 | -1.18 | 7/0/13 | 0.0296 | 0.2366 |
| pima | taylor@lr32 | 20 | -1.22 | -0.88 | 5/0/15 | 0.0020 | 0.0218 |
| vehicle | magnitude_layerwise | 20 | +34.80 | +33.96 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | l1norm_layerwise | 20 | +29.97 | +29.98 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor_layerwise | 20 | +34.61 | +35.78 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor | 20 | +36.25 | +37.73 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | magnitude_layerwise@lr32 | 20 | +7.54 | +6.02 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | l1norm_layerwise@lr32 | 20 | +5.78 | +4.50 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor_layerwise@lr32 | 20 | +7.81 | +7.51 | 20/0/0 | 0.0000 | 0.0001 |
| vehicle | taylor@lr32 | 20 | +6.90 | +7.13 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | magnitude_layerwise | 20 | +16.63 | +14.51 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | l1norm_layerwise | 20 | +14.62 | +6.83 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | taylor_layerwise | 20 | +9.69 | +8.14 | 20/0/0 | 0.0000 | 0.0001 |
| ionosphere | taylor | 20 | +10.53 | +6.35 | 19/0/1 | 0.0000 | 0.0001 |
| ionosphere | magnitude_layerwise@lr32 | 20 | +0.39 | +0.33 | 12/0/8 | 0.2774 | 1.0000 |
| ionosphere | l1norm_layerwise@lr32 | 20 | +0.30 | -0.40 | 9/0/11 | 0.2305 | 1.0000 |
| ionosphere | taylor_layerwise@lr32 | 20 | +0.53 | +0.60 | 11/0/9 | 0.3488 | 1.0000 |
| ionosphere | taylor@lr32 | 20 | +0.23 | +0.16 | 10/0/10 | 0.8408 | 1.0000 |
| spambase | magnitude_layerwise | 20 | +1.75 | +1.53 | 19/0/1 | 0.0000 | 0.0001 |
| spambase | l1norm_layerwise | 20 | +1.31 | +1.11 | 16/0/4 | 0.0001 | 0.0011 |
| spambase | taylor_layerwise | 20 | +2.37 | +1.90 | 20/0/0 | 0.0000 | 0.0001 |
| spambase | taylor | 20 | +2.40 | +1.86 | 19/0/1 | 0.0000 | 0.0001 |
| spambase | magnitude_layerwise@lr32 | 20 | -0.39 | -0.30 | 6/0/14 | 0.0009 | 0.0102 |
| spambase | l1norm_layerwise@lr32 | 20 | -0.40 | -0.33 | 3/0/17 | 0.0020 | 0.0218 |
| spambase | taylor_layerwise@lr32 | 20 | -0.39 | -0.34 | 4/0/16 | 0.0094 | 0.0849 |
| spambase | taylor@lr32 | 20 | -0.18 | -0.25 | 7/0/13 | 0.1231 | 0.8616 |

**Holm-significant for ATCP++: 20 of 32; for a baseline: 3.**

Mean test accuracy (%) at realised reduction 90 / 95:

| dataset | method | 90% | 95% |
|---|---|---|---|
| pima | atcp_plus | 72.7 | 72.9 |
| pima | atcp_plus_nocomp | 73.0 | 73.2 |
| pima | magnitude_layerwise | 66.9 | 66.0 |
| pima | l1norm_layerwise | 68.2 | 67.0 |
| pima | taylor_layerwise | 66.1 | 64.4 |
| pima | taylor | 66.4 | 64.1 |
| pima | magnitude_layerwise@lr32 | 73.4 | 73.5 |
| pima | l1norm_layerwise@lr32 | 72.9 | 72.9 |
| pima | taylor_layerwise@lr32 | 73.5 | 74.0 |
| pima | taylor@lr32 | 73.8 | 74.5 |
| vehicle | atcp_plus | 75.9 | 74.1 |
| vehicle | atcp_plus_nocomp | 74.2 | 69.4 |
| vehicle | magnitude_layerwise | 42.0 | 36.9 |
| vehicle | l1norm_layerwise | 46.6 | 42.5 |
| vehicle | taylor_layerwise | 43.2 | 32.0 |
| vehicle | taylor | 40.8 | 32.7 |
| vehicle | magnitude_layerwise@lr32 | 69.1 | 65.5 |
| vehicle | l1norm_layerwise@lr32 | 70.5 | 68.0 |
| vehicle | taylor_layerwise@lr32 | 69.3 | 62.8 |
| vehicle | taylor@lr32 | 70.6 | 63.8 |
| ionosphere | atcp_plus | 94.1 | nan |
| ionosphere | atcp_plus_nocomp | 93.3 | nan |
| ionosphere | magnitude_layerwise | 76.8 | nan |
| ionosphere | l1norm_layerwise | 78.9 | nan |
| ionosphere | taylor_layerwise | 84.6 | nan |
| ionosphere | taylor | 83.2 | 75.4 |
| ionosphere | magnitude_layerwise@lr32 | 93.5 | nan |
| ionosphere | l1norm_layerwise@lr32 | 93.6 | nan |
| ionosphere | taylor_layerwise@lr32 | 93.4 | nan |
| ionosphere | taylor@lr32 | 93.8 | 91.3 |
| spambase | atcp_plus | 92.5 | nan |
| spambase | atcp_plus_nocomp | 93.1 | nan |
| spambase | magnitude_layerwise | 90.8 | nan |
| spambase | l1norm_layerwise | 91.3 | nan |
| spambase | taylor_layerwise | 90.0 | nan |
| spambase | taylor | 90.1 | 86.9 |
| spambase | magnitude_layerwise@lr32 | 93.0 | nan |
| spambase | l1norm_layerwise@lr32 | 92.9 | nan |
| spambase | taylor_layerwise@lr32 | 92.9 | nan |
| spambase | taylor@lr32 | 92.7 | 92.5 |
