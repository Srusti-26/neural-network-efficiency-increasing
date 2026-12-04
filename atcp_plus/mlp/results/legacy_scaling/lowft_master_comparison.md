# Low / zero fine-tuning regime — ATCP++ vs baselines (test, 20 fresh seeds)

Accuracy interpolated at realised parameter reduction; diff = ATCP++ minus competitor (accuracy points). ft epochs = total fine-tune epochs after pruning (0 = accuracy straight after pruning).


## fine-tune epochs = 0

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise | 20 | +26.90 | +30.55 | 20/0/0 | 0.0000 | 0.0000 |
| titanic | l1norm_layerwise | 20 | +23.11 | +28.60 | 20/0/0 | 0.0000 | 0.0000 |
| titanic | taylor_layerwise | 20 | +18.44 | +14.50 | 20/0/0 | 0.0000 | 0.0000 |
| titanic | taylor | 20 | +18.39 | +12.73 | 20/0/0 | 0.0000 | 0.0000 |
| breast_cancer | magnitude_layerwise | 20 | +17.82 | +17.66 | 18/0/2 | 0.0000 | 0.0000 |
| breast_cancer | l1norm_layerwise | 20 | +14.17 | +14.38 | 19/0/1 | 0.0000 | 0.0000 |
| breast_cancer | taylor_layerwise | 20 | +22.86 | +25.26 | 20/0/0 | 0.0000 | 0.0000 |
| breast_cancer | taylor | 20 | +24.54 | +26.33 | 19/0/1 | 0.0000 | 0.0000 |
| banknote | magnitude_layerwise | 20 | +13.07 | +6.39 | 20/0/0 | 0.0000 | 0.0000 |
| banknote | l1norm_layerwise | 20 | +3.56 | +2.46 | 20/0/0 | 0.0000 | 0.0000 |
| banknote | taylor_layerwise | 20 | +17.88 | +15.31 | 20/0/0 | 0.0000 | 0.0000 |
| banknote | taylor | 20 | +15.84 | +9.64 | 20/0/0 | 0.0000 | 0.0000 |
| sonar | magnitude_layerwise | 20 | +15.44 | +15.64 | 18/0/2 | 0.0000 | 0.0000 |
| sonar | l1norm_layerwise | 20 | +11.31 | +13.05 | 19/0/1 | 0.0000 | 0.0000 |
| sonar | taylor_layerwise | 20 | +21.22 | +18.84 | 20/0/0 | 0.0000 | 0.0000 |
| sonar | taylor | 20 | +22.42 | +23.12 | 20/0/0 | 0.0000 | 0.0000 |
| wine | magnitude_layerwise | 20 | +48.90 | +50.00 | 20/0/0 | 0.0000 | 0.0000 |
| wine | l1norm_layerwise | 20 | +49.62 | +54.59 | 20/0/0 | 0.0000 | 0.0000 |
| wine | taylor_layerwise | 20 | +32.91 | +30.97 | 20/0/0 | 0.0000 | 0.0000 |
| wine | taylor | 20 | +34.03 | +33.68 | 20/0/0 | 0.0000 | 0.0000 |
| digits | magnitude_layerwise | 20 | +41.77 | +42.73 | 20/0/0 | 0.0000 | 0.0000 |
| digits | l1norm_layerwise | 20 | +40.41 | +40.73 | 20/0/0 | 0.0000 | 0.0000 |
| digits | taylor_layerwise | 20 | +45.91 | +45.35 | 20/0/0 | 0.0000 | 0.0000 |
| digits | taylor | 20 | +48.26 | +48.21 | 20/0/0 | 0.0000 | 0.0000 |

**Holm-significant for ATCP++: 24 of 24; for a baseline: 0.**

Mean test accuracy (%) at realised reduction 90 / 95:

| dataset | method | 90% | 95% |
|---|---|---|---|
| titanic | atcp_plus | 79.4 | 77.8 |
| titanic | atcp_plus_nocomp | 70.1 | 62.3 |
| titanic | magnitude_layerwise | 51.4 | 51.3 |
| titanic | l1norm_layerwise | 55.9 | 54.6 |
| titanic | taylor_layerwise | 60.8 | 58.0 |
| titanic | taylor | 60.9 | 58.0 |
| breast_cancer | atcp_plus | 95.6 | nan |
| breast_cancer | atcp_plus_nocomp | 80.7 | nan |
| breast_cancer | magnitude_layerwise | 81.5 | nan |
| breast_cancer | l1norm_layerwise | 85.1 | nan |
| breast_cancer | taylor_layerwise | 73.3 | nan |
| breast_cancer | taylor | 70.8 | 61.1 |
| banknote | atcp_plus | 100.0 | 99.8 |
| banknote | atcp_plus_nocomp | 96.1 | 88.4 |
| banknote | magnitude_layerwise | 88.0 | 81.1 |
| banknote | l1norm_layerwise | 97.3 | 93.0 |
| banknote | taylor_layerwise | 82.7 | 78.9 |
| banknote | taylor | 85.3 | 79.6 |
| sonar | atcp_plus | 83.0 | nan |
| sonar | atcp_plus_nocomp | 67.4 | nan |
| sonar | magnitude_layerwise | 69.3 | nan |
| sonar | l1norm_layerwise | 74.1 | nan |
| sonar | taylor_layerwise | 62.5 | nan |
| sonar | taylor | 60.0 | 54.2 |
| wine | atcp_plus | 95.6 | 93.1 |
| wine | atcp_plus_nocomp | 77.4 | 57.5 |
| wine | magnitude_layerwise | 47.7 | 41.6 |
| wine | l1norm_layerwise | 47.2 | 40.8 |
| wine | taylor_layerwise | 67.0 | 49.2 |
| wine | taylor | 63.6 | 52.4 |
| digits | atcp_plus | 65.3 | nan |
| digits | atcp_plus_nocomp | 26.5 | nan |
| digits | magnitude_layerwise | 27.5 | nan |
| digits | l1norm_layerwise | 29.6 | nan |
| digits | taylor_layerwise | 21.8 | nan |
| digits | taylor | 19.0 | 14.2 |

## fine-tune epochs = 1

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise | 20 | +19.65 | +15.92 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | l1norm_layerwise | 20 | +17.84 | +12.28 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | taylor_layerwise | 20 | +14.80 | +13.54 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | taylor | 20 | +15.23 | +12.58 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | magnitude_layerwise@lr32 | 20 | +0.05 | -0.48 | 7/0/13 | 0.9563 | 1.0000 |
| titanic | l1norm_layerwise@lr32 | 20 | -0.79 | -1.00 | 5/0/15 | 0.0759 | 0.6068 |
| titanic | taylor_layerwise@lr32 | 20 | -0.01 | +0.37 | 12/0/8 | 0.6742 | 1.0000 |
| titanic | taylor@lr32 | 20 | +0.20 | +0.41 | 13/0/7 | 0.2943 | 1.0000 |
| breast_cancer | magnitude_layerwise | 20 | +16.10 | +15.89 | 19/0/1 | 0.0000 | 0.0001 |
| breast_cancer | l1norm_layerwise | 20 | +13.42 | +12.47 | 20/0/0 | 0.0000 | 0.0001 |
| breast_cancer | taylor_layerwise | 20 | +22.63 | +22.34 | 20/0/0 | 0.0000 | 0.0001 |
| breast_cancer | taylor | 20 | +23.10 | +20.08 | 20/0/0 | 0.0000 | 0.0001 |
| breast_cancer | magnitude_layerwise@lr32 | 20 | +0.21 | -0.30 | 7/0/13 | 0.3884 | 1.0000 |
| breast_cancer | l1norm_layerwise@lr32 | 20 | +0.27 | -0.37 | 8/0/12 | 0.5958 | 1.0000 |
| breast_cancer | taylor_layerwise@lr32 | 20 | -0.16 | +0.06 | 10/0/10 | 0.7285 | 1.0000 |
| breast_cancer | taylor@lr32 | 20 | +2.38 | +2.28 | 15/0/5 | 0.0056 | 0.0726 |
| banknote | magnitude_layerwise | 20 | +8.26 | +3.23 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | l1norm_layerwise | 20 | +1.84 | +1.10 | 19/0/1 | 0.0000 | 0.0002 |
| banknote | taylor_layerwise | 20 | +11.20 | +7.08 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | taylor | 20 | +11.07 | +4.55 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | magnitude_layerwise@lr32 | 20 | +0.70 | +0.59 | 19/0/1 | 0.0005 | 0.0077 |
| banknote | l1norm_layerwise@lr32 | 20 | +0.35 | +0.27 | 15/0/5 | 0.0107 | 0.1176 |
| banknote | taylor_layerwise@lr32 | 20 | +0.38 | +0.24 | 15/0/5 | 0.0064 | 0.0767 |
| banknote | taylor@lr32 | 20 | +0.24 | +0.27 | 13/1/6 | 0.0586 | 0.5272 |
| sonar | magnitude_layerwise | 20 | +12.79 | +10.22 | 19/0/1 | 0.0000 | 0.0008 |
| sonar | l1norm_layerwise | 20 | +8.79 | +9.23 | 18/0/2 | 0.0000 | 0.0002 |
| sonar | taylor_layerwise | 20 | +18.21 | +16.86 | 20/0/0 | 0.0000 | 0.0001 |
| sonar | taylor | 20 | +20.17 | +21.15 | 20/0/0 | 0.0000 | 0.0001 |
| sonar | magnitude_layerwise@lr32 | 20 | +3.50 | +2.95 | 16/0/4 | 0.0014 | 0.0215 |
| sonar | l1norm_layerwise@lr32 | 20 | +1.80 | +0.64 | 13/0/7 | 0.0973 | 0.6812 |
| sonar | taylor_layerwise@lr32 | 20 | +3.20 | +3.12 | 17/0/3 | 0.0037 | 0.0512 |
| sonar | taylor@lr32 | 20 | +4.00 | +2.54 | 14/0/6 | 0.0266 | 0.2664 |
| wine | magnitude_layerwise | 20 | +49.51 | +51.64 | 20/0/0 | 0.0000 | 0.0001 |
| wine | l1norm_layerwise | 20 | +49.74 | +53.16 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor_layerwise | 20 | +33.39 | +32.95 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor | 20 | +34.71 | +30.72 | 20/0/0 | 0.0000 | 0.0001 |
| wine | magnitude_layerwise@lr32 | 20 | +34.13 | +32.63 | 20/0/0 | 0.0000 | 0.0001 |
| wine | l1norm_layerwise@lr32 | 20 | +34.77 | +32.83 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor_layerwise@lr32 | 20 | +20.83 | +21.54 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor@lr32 | 20 | +21.49 | +22.11 | 20/0/0 | 0.0000 | 0.0001 |
| digits | magnitude_layerwise | 20 | +49.34 | +51.12 | 20/0/0 | 0.0000 | 0.0001 |
| digits | l1norm_layerwise | 20 | +48.80 | +49.18 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor_layerwise | 20 | +57.25 | +58.88 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor | 20 | +61.82 | +63.28 | 20/0/0 | 0.0000 | 0.0001 |
| digits | magnitude_layerwise@lr32 | 20 | +9.28 | +9.52 | 20/0/0 | 0.0000 | 0.0001 |
| digits | l1norm_layerwise@lr32 | 20 | +9.34 | +8.78 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor_layerwise@lr32 | 20 | +10.90 | +10.97 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor@lr32 | 20 | +13.27 | +12.50 | 20/0/0 | 0.0000 | 0.0001 |

**Holm-significant for ATCP++: 34 of 48; for a baseline: 0.**

Mean test accuracy (%) at realised reduction 90 / 95:

| dataset | method | 90% | 95% |
|---|---|---|---|
| titanic | atcp_plus | 78.9 | 78.7 |
| titanic | atcp_plus_nocomp | 79.6 | 78.0 |
| titanic | magnitude_layerwise | 59.6 | 56.2 |
| titanic | l1norm_layerwise | 61.6 | 59.0 |
| titanic | taylor_layerwise | 64.8 | 60.3 |
| titanic | taylor | 65.0 | 59.3 |
| titanic | magnitude_layerwise@lr32 | 79.2 | 77.8 |
| titanic | l1norm_layerwise@lr32 | 79.9 | 79.0 |
| titanic | taylor_layerwise@lr32 | 79.1 | 77.9 |
| titanic | taylor@lr32 | 78.5 | 78.8 |
| breast_cancer | atcp_plus | 97.2 | nan |
| breast_cancer | atcp_plus_nocomp | 95.7 | nan |
| breast_cancer | magnitude_layerwise | 84.4 | nan |
| breast_cancer | l1norm_layerwise | 87.4 | nan |
| breast_cancer | taylor_layerwise | 74.1 | nan |
| breast_cancer | taylor | 73.6 | 66.6 |
| breast_cancer | magnitude_layerwise@lr32 | 98.0 | nan |
| breast_cancer | l1norm_layerwise@lr32 | 97.8 | nan |
| breast_cancer | taylor_layerwise@lr32 | 98.0 | nan |
| breast_cancer | taylor@lr32 | 97.1 | 81.9 |
| banknote | atcp_plus | 99.8 | 99.8 |
| banknote | atcp_plus_nocomp | 99.8 | 98.8 |
| banknote | magnitude_layerwise | 92.4 | 87.5 |
| banknote | l1norm_layerwise | 98.7 | 95.3 |
| banknote | taylor_layerwise | 89.3 | 85.4 |
| banknote | taylor | 89.9 | 84.5 |
| banknote | magnitude_layerwise@lr32 | 99.2 | 98.7 |
| banknote | l1norm_layerwise@lr32 | 99.5 | 99.3 |
| banknote | taylor_layerwise@lr32 | 99.5 | 99.3 |
| banknote | taylor@lr32 | 99.7 | 99.4 |
| sonar | atcp_plus | 82.0 | nan |
| sonar | atcp_plus_nocomp | 79.1 | nan |
| sonar | magnitude_layerwise | 70.9 | nan |
| sonar | l1norm_layerwise | 75.5 | nan |
| sonar | taylor_layerwise | 64.4 | nan |
| sonar | taylor | 61.1 | 54.6 |
| sonar | magnitude_layerwise@lr32 | 79.5 | nan |
| sonar | l1norm_layerwise@lr32 | 80.5 | nan |
| sonar | taylor_layerwise@lr32 | 80.1 | nan |
| sonar | taylor@lr32 | 78.6 | 68.6 |
| wine | atcp_plus | 96.8 | 94.7 |
| wine | atcp_plus_nocomp | 87.8 | 66.2 |
| wine | magnitude_layerwise | 48.5 | 42.1 |
| wine | l1norm_layerwise | 48.4 | 42.0 |
| wine | taylor_layerwise | 68.4 | 49.0 |
| wine | taylor | 64.0 | 53.2 |
| wine | magnitude_layerwise@lr32 | 63.7 | 57.9 |
| wine | l1norm_layerwise@lr32 | 63.1 | 57.3 |
| wine | taylor_layerwise@lr32 | 82.5 | 59.7 |
| wine | taylor@lr32 | 78.9 | 64.4 |
| digits | atcp_plus | 84.8 | nan |
| digits | atcp_plus_nocomp | 65.9 | nan |
| digits | magnitude_layerwise | 39.3 | nan |
| digits | l1norm_layerwise | 40.2 | nan |
| digits | taylor_layerwise | 27.9 | nan |
| digits | taylor | 22.5 | 16.4 |
| digits | magnitude_layerwise@lr32 | 83.7 | nan |
| digits | l1norm_layerwise@lr32 | 84.0 | nan |
| digits | taylor_layerwise@lr32 | 82.1 | nan |
| digits | taylor@lr32 | 72.9 | 42.3 |

## fine-tune epochs = 3

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise | 20 | +13.37 | +8.13 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | l1norm_layerwise | 20 | +13.61 | +6.58 | 19/0/1 | 0.0000 | 0.0001 |
| titanic | taylor_layerwise | 20 | +11.11 | +8.68 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | taylor | 20 | +11.08 | +8.58 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | magnitude_layerwise@lr32 | 20 | -0.36 | -0.22 | 9/0/11 | 0.4091 | 1.0000 |
| titanic | l1norm_layerwise@lr32 | 20 | -0.28 | -0.08 | 10/0/10 | 0.4524 | 1.0000 |
| titanic | taylor_layerwise@lr32 | 20 | +0.17 | +0.08 | 13/0/7 | 0.6215 | 1.0000 |
| titanic | taylor@lr32 | 20 | -0.16 | -0.43 | 10/0/10 | 0.6742 | 1.0000 |
| breast_cancer | magnitude_layerwise | 20 | +13.50 | +12.28 | 19/0/1 | 0.0000 | 0.0002 |
| breast_cancer | l1norm_layerwise | 20 | +9.85 | +8.17 | 20/0/0 | 0.0000 | 0.0001 |
| breast_cancer | taylor_layerwise | 20 | +19.25 | +17.96 | 19/0/1 | 0.0000 | 0.0001 |
| breast_cancer | taylor | 20 | +21.93 | +18.76 | 20/0/0 | 0.0001 | 0.0015 |
| breast_cancer | magnitude_layerwise@lr32 | 20 | -0.75 | -0.84 | 1/0/19 | 0.0004 | 0.0063 |
| breast_cancer | l1norm_layerwise@lr32 | 20 | -0.76 | -0.89 | 4/0/16 | 0.0005 | 0.0072 |
| breast_cancer | taylor_layerwise@lr32 | 20 | -0.16 | -0.18 | 9/0/11 | 0.4091 | 1.0000 |
| breast_cancer | taylor@lr32 | 20 | -0.37 | -0.46 | 5/0/15 | 0.0107 | 0.1390 |
| banknote | magnitude_layerwise | 20 | +2.76 | +1.72 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | l1norm_layerwise | 20 | +1.24 | +1.11 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | taylor_layerwise | 20 | +5.37 | +3.12 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | taylor | 20 | +6.19 | +1.77 | 19/0/1 | 0.0000 | 0.0001 |
| banknote | magnitude_layerwise@lr32 | 20 | +0.12 | +0.01 | 12/7/1 | 0.0030 | 0.0416 |
| banknote | l1norm_layerwise@lr32 | 20 | +0.03 | +0.00 | 8/10/2 | 0.0279 | 0.3069 |
| banknote | taylor_layerwise@lr32 | 20 | +0.29 | +0.00 | 8/10/2 | 0.0217 | 0.2609 |
| banknote | taylor@lr32 | 20 | +0.05 | +0.00 | 5/12/3 | 0.0921 | 0.9209 |
| sonar | magnitude_layerwise | 20 | +11.38 | +9.97 | 19/0/1 | 0.0000 | 0.0003 |
| sonar | l1norm_layerwise | 20 | +7.98 | +6.87 | 18/0/2 | 0.0000 | 0.0002 |
| sonar | taylor_layerwise | 20 | +16.66 | +15.58 | 20/0/0 | 0.0000 | 0.0001 |
| sonar | taylor | 20 | +19.43 | +19.35 | 20/0/0 | 0.0000 | 0.0001 |
| sonar | magnitude_layerwise@lr32 | 20 | -0.18 | -0.05 | 10/0/10 | 0.8408 | 1.0000 |
| sonar | l1norm_layerwise@lr32 | 20 | -0.42 | -0.72 | 7/0/13 | 0.4980 | 1.0000 |
| sonar | taylor_layerwise@lr32 | 20 | -0.84 | -1.17 | 8/0/12 | 0.3884 | 1.0000 |
| sonar | taylor@lr32 | 20 | +0.61 | +0.36 | 12/0/8 | 0.4524 | 1.0000 |
| wine | magnitude_layerwise | 20 | +46.52 | +45.71 | 20/0/0 | 0.0000 | 0.0001 |
| wine | l1norm_layerwise | 20 | +47.02 | +52.09 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor_layerwise | 20 | +31.91 | +31.81 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor | 20 | +34.11 | +28.06 | 20/0/0 | 0.0000 | 0.0001 |
| wine | magnitude_layerwise@lr32 | 20 | +24.38 | +27.84 | 20/0/0 | 0.0000 | 0.0001 |
| wine | l1norm_layerwise@lr32 | 20 | +21.60 | +24.09 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor_layerwise@lr32 | 20 | +11.39 | +10.97 | 19/0/1 | 0.0000 | 0.0001 |
| wine | taylor@lr32 | 20 | +10.66 | +11.93 | 17/0/3 | 0.0000 | 0.0005 |
| digits | magnitude_layerwise | 20 | +42.23 | +42.58 | 20/0/0 | 0.0000 | 0.0001 |
| digits | l1norm_layerwise | 20 | +41.60 | +41.11 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor_layerwise | 20 | +49.77 | +50.00 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor | 20 | +57.75 | +56.99 | 20/0/0 | 0.0000 | 0.0001 |
| digits | magnitude_layerwise@lr32 | 20 | +3.27 | +3.27 | 18/0/2 | 0.0000 | 0.0003 |
| digits | l1norm_layerwise@lr32 | 20 | +3.60 | +3.13 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor_layerwise@lr32 | 20 | +3.63 | +4.01 | 18/0/2 | 0.0000 | 0.0002 |
| digits | taylor@lr32 | 20 | +5.12 | +5.00 | 20/0/0 | 0.0000 | 0.0001 |

**Holm-significant for ATCP++: 33 of 48; for a baseline: 2.**

Mean test accuracy (%) at realised reduction 90 / 95:

| dataset | method | 90% | 95% |
|---|---|---|---|
| titanic | atcp_plus | 79.3 | 78.9 |
| titanic | atcp_plus_nocomp | 79.7 | 80.1 |
| titanic | magnitude_layerwise | 66.6 | 63.0 |
| titanic | l1norm_layerwise | 66.0 | 64.4 |
| titanic | taylor_layerwise | 69.1 | 64.1 |
| titanic | taylor | 70.4 | 62.7 |
| titanic | magnitude_layerwise@lr32 | 79.4 | 79.7 |
| titanic | l1norm_layerwise@lr32 | 79.5 | 79.3 |
| titanic | taylor_layerwise@lr32 | 79.0 | 79.0 |
| titanic | taylor@lr32 | 79.4 | 79.1 |
| breast_cancer | atcp_plus | 97.4 | nan |
| breast_cancer | atcp_plus_nocomp | 98.3 | nan |
| breast_cancer | magnitude_layerwise | 87.0 | nan |
| breast_cancer | l1norm_layerwise | 91.7 | nan |
| breast_cancer | taylor_layerwise | 78.8 | nan |
| breast_cancer | taylor | 75.0 | 66.4 |
| breast_cancer | magnitude_layerwise@lr32 | 98.1 | nan |
| breast_cancer | l1norm_layerwise@lr32 | 98.1 | nan |
| breast_cancer | taylor_layerwise@lr32 | 97.4 | nan |
| breast_cancer | taylor@lr32 | 97.9 | 96.7 |
| banknote | atcp_plus | 100.0 | 100.0 |
| banknote | atcp_plus_nocomp | 100.0 | 99.9 |
| banknote | magnitude_layerwise | 97.7 | 95.3 |
| banknote | l1norm_layerwise | 99.2 | 97.4 |
| banknote | taylor_layerwise | 95.2 | 92.3 |
| banknote | taylor | 94.7 | 90.9 |
| banknote | magnitude_layerwise@lr32 | 99.9 | 99.8 |
| banknote | l1norm_layerwise@lr32 | 100.0 | 100.0 |
| banknote | taylor_layerwise@lr32 | 99.7 | 99.7 |
| banknote | taylor@lr32 | 100.0 | 99.9 |
| sonar | atcp_plus | 83.6 | nan |
| sonar | atcp_plus_nocomp | 84.4 | nan |
| sonar | magnitude_layerwise | 74.3 | nan |
| sonar | l1norm_layerwise | 77.9 | nan |
| sonar | taylor_layerwise | 67.6 | nan |
| sonar | taylor | 63.3 | 56.4 |
| sonar | magnitude_layerwise@lr32 | 84.2 | nan |
| sonar | l1norm_layerwise@lr32 | 84.5 | nan |
| sonar | taylor_layerwise@lr32 | 85.3 | nan |
| sonar | taylor@lr32 | 83.3 | 80.5 |
| wine | atcp_plus | 96.4 | 96.0 |
| wine | atcp_plus_nocomp | 92.1 | 73.1 |
| wine | magnitude_layerwise | 51.9 | 45.0 |
| wine | l1norm_layerwise | 51.4 | 45.0 |
| wine | taylor_layerwise | 70.6 | 49.9 |
| wine | taylor | 64.4 | 54.7 |
| wine | magnitude_layerwise@lr32 | 74.5 | 66.2 |
| wine | l1norm_layerwise@lr32 | 77.9 | 68.3 |
| wine | taylor_layerwise@lr32 | 91.6 | 72.1 |
| wine | taylor@lr32 | 89.8 | 77.1 |
| digits | atcp_plus | 89.9 | nan |
| digits | atcp_plus_nocomp | 82.5 | nan |
| digits | magnitude_layerwise | 54.4 | nan |
| digits | l1norm_layerwise | 55.5 | nan |
| digits | taylor_layerwise | 43.8 | nan |
| digits | taylor | 30.3 | 19.4 |
| digits | magnitude_layerwise@lr32 | 90.4 | nan |
| digits | l1norm_layerwise@lr32 | 90.0 | nan |
| digits | taylor_layerwise@lr32 | 90.6 | nan |
| digits | taylor@lr32 | 87.2 | 60.9 |
