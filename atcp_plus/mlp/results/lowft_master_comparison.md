# Low / zero fine-tuning regime — ATCP++ vs baselines (test, 20 fresh seeds)

Accuracy interpolated at realised parameter reduction; diff = ATCP++ minus competitor (accuracy points). ft epochs = total fine-tune epochs after pruning (0 = accuracy straight after pruning).


## fine-tune epochs = 0

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise | 20 | +25.55 | +24.64 | 20/0/0 | 0.0000 | 0.0000 |
| titanic | l1norm_layerwise | 20 | +20.83 | +14.46 | 20/0/0 | 0.0000 | 0.0000 |
| titanic | taylor_layerwise | 20 | +18.14 | +13.82 | 20/0/0 | 0.0000 | 0.0000 |
| titanic | taylor | 20 | +17.81 | +13.70 | 20/0/0 | 0.0000 | 0.0000 |
| breast_cancer | magnitude_layerwise | 20 | +20.62 | +17.61 | 19/0/1 | 0.0000 | 0.0000 |
| breast_cancer | l1norm_layerwise | 20 | +14.95 | +12.22 | 19/0/1 | 0.0000 | 0.0000 |
| breast_cancer | taylor_layerwise | 20 | +20.75 | +20.38 | 20/0/0 | 0.0000 | 0.0000 |
| breast_cancer | taylor | 20 | +26.85 | +28.56 | 20/0/0 | 0.0000 | 0.0000 |
| banknote | magnitude_layerwise | 20 | +13.29 | +6.40 | 20/0/0 | 0.0000 | 0.0000 |
| banknote | l1norm_layerwise | 20 | +3.39 | +2.24 | 20/0/0 | 0.0000 | 0.0000 |
| banknote | taylor_layerwise | 20 | +18.74 | +14.52 | 20/0/0 | 0.0000 | 0.0000 |
| banknote | taylor | 20 | +15.71 | +9.62 | 20/0/0 | 0.0000 | 0.0000 |
| sonar | magnitude_layerwise | 20 | +14.78 | +15.50 | 19/0/1 | 0.0000 | 0.0000 |
| sonar | l1norm_layerwise | 20 | +12.56 | +11.71 | 20/0/0 | 0.0000 | 0.0000 |
| sonar | taylor_layerwise | 20 | +20.12 | +18.92 | 20/0/0 | 0.0000 | 0.0000 |
| sonar | taylor | 20 | +21.59 | +21.99 | 20/0/0 | 0.0000 | 0.0000 |
| wine | magnitude_layerwise | 20 | +49.07 | +49.32 | 20/0/0 | 0.0000 | 0.0000 |
| wine | l1norm_layerwise | 20 | +51.41 | +53.00 | 20/0/0 | 0.0000 | 0.0000 |
| wine | taylor_layerwise | 20 | +33.88 | +32.73 | 20/0/0 | 0.0000 | 0.0000 |
| wine | taylor | 20 | +34.03 | +31.78 | 20/0/0 | 0.0000 | 0.0000 |
| digits | magnitude_layerwise | 20 | +42.34 | +44.10 | 20/0/0 | 0.0000 | 0.0000 |
| digits | l1norm_layerwise | 20 | +40.89 | +42.80 | 20/0/0 | 0.0000 | 0.0000 |
| digits | taylor_layerwise | 20 | +46.55 | +46.94 | 20/0/0 | 0.0000 | 0.0000 |
| digits | taylor | 20 | +48.84 | +49.12 | 20/0/0 | 0.0000 | 0.0000 |

**Holm-significant for ATCP++: 24 of 24; for a baseline: 0.**

Mean test accuracy (%) at realised reduction 90 / 95:

| dataset | method | 90% | 95% |
|---|---|---|---|
| titanic | atcp_plus | 79.1 | 77.2 |
| titanic | atcp_plus_nocomp | 68.2 | 60.6 |
| titanic | magnitude_layerwise | 53.0 | 51.6 |
| titanic | l1norm_layerwise | 58.2 | 55.9 |
| titanic | taylor_layerwise | 60.8 | 57.6 |
| titanic | taylor | 61.0 | 58.4 |
| breast_cancer | atcp_plus | 95.6 | nan |
| breast_cancer | atcp_plus_nocomp | 79.9 | nan |
| breast_cancer | magnitude_layerwise | 76.7 | nan |
| breast_cancer | l1norm_layerwise | 83.7 | nan |
| breast_cancer | taylor_layerwise | 77.5 | nan |
| breast_cancer | taylor | 67.7 | 60.4 |
| banknote | atcp_plus | 100.0 | 99.8 |
| banknote | atcp_plus_nocomp | 96.8 | 89.2 |
| banknote | magnitude_layerwise | 87.9 | 80.5 |
| banknote | l1norm_layerwise | 97.4 | 93.5 |
| banknote | taylor_layerwise | 81.9 | 78.0 |
| banknote | taylor | 85.8 | 79.0 |
| sonar | atcp_plus | 82.4 | nan |
| sonar | atcp_plus_nocomp | 67.8 | nan |
| sonar | magnitude_layerwise | 69.7 | nan |
| sonar | l1norm_layerwise | 71.5 | nan |
| sonar | taylor_layerwise | 62.8 | nan |
| sonar | taylor | 60.2 | 54.6 |
| wine | atcp_plus | 94.9 | 93.4 |
| wine | atcp_plus_nocomp | 75.7 | 59.6 |
| wine | magnitude_layerwise | 46.6 | 42.3 |
| wine | l1norm_layerwise | 45.5 | 37.9 |
| wine | taylor_layerwise | 65.0 | 49.1 |
| wine | taylor | 63.6 | 51.7 |
| digits | atcp_plus | 65.8 | nan |
| digits | atcp_plus_nocomp | 27.7 | nan |
| digits | magnitude_layerwise | 27.6 | nan |
| digits | l1norm_layerwise | 29.8 | nan |
| digits | taylor_layerwise | 21.8 | nan |
| digits | taylor | 19.0 | 12.7 |

## fine-tune epochs = 1

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise | 20 | +19.54 | +14.47 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | l1norm_layerwise | 20 | +17.07 | +9.02 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | taylor_layerwise | 20 | +15.15 | +12.89 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | taylor | 20 | +15.27 | +13.11 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | magnitude_layerwise@lr32 | 20 | -0.08 | -0.33 | 9/0/11 | 0.7841 | 1.0000 |
| titanic | l1norm_layerwise@lr32 | 20 | -0.18 | -0.09 | 10/0/10 | 0.6742 | 1.0000 |
| titanic | taylor_layerwise@lr32 | 20 | +0.21 | +0.25 | 14/0/6 | 0.4524 | 1.0000 |
| titanic | taylor@lr32 | 20 | +0.59 | +0.46 | 15/0/5 | 0.0826 | 0.7430 |
| breast_cancer | magnitude_layerwise | 20 | +16.54 | +15.29 | 20/0/0 | 0.0000 | 0.0001 |
| breast_cancer | l1norm_layerwise | 20 | +14.28 | +12.85 | 20/0/0 | 0.0000 | 0.0001 |
| breast_cancer | taylor_layerwise | 20 | +19.99 | +19.66 | 20/0/0 | 0.0000 | 0.0001 |
| breast_cancer | taylor | 20 | +25.00 | +25.53 | 20/0/0 | 0.0000 | 0.0001 |
| breast_cancer | magnitude_layerwise@lr32 | 20 | +0.08 | -0.42 | 8/0/12 | 0.2611 | 1.0000 |
| breast_cancer | l1norm_layerwise@lr32 | 20 | +0.19 | -0.79 | 8/0/12 | 0.2943 | 1.0000 |
| breast_cancer | taylor_layerwise@lr32 | 20 | -0.33 | -0.56 | 7/0/13 | 0.1650 | 1.0000 |
| breast_cancer | taylor@lr32 | 20 | +2.44 | +3.47 | 16/0/4 | 0.0020 | 0.0298 |
| banknote | magnitude_layerwise | 20 | +8.64 | +4.33 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | l1norm_layerwise | 20 | +1.77 | +1.04 | 19/0/1 | 0.0000 | 0.0001 |
| banknote | taylor_layerwise | 20 | +11.99 | +7.24 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | taylor | 20 | +10.89 | +4.55 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | magnitude_layerwise@lr32 | 20 | +0.78 | +0.64 | 19/0/1 | 0.0001 | 0.0010 |
| banknote | l1norm_layerwise@lr32 | 20 | +0.37 | +0.33 | 15/0/5 | 0.0136 | 0.1770 |
| banknote | taylor_layerwise@lr32 | 20 | +0.38 | +0.25 | 17/1/2 | 0.0043 | 0.0598 |
| banknote | taylor@lr32 | 20 | +0.22 | +0.25 | 15/1/4 | 0.0269 | 0.3225 |
| sonar | magnitude_layerwise | 20 | +12.11 | +10.69 | 19/0/1 | 0.0000 | 0.0001 |
| sonar | l1norm_layerwise | 20 | +9.58 | +9.77 | 20/0/0 | 0.0000 | 0.0001 |
| sonar | taylor_layerwise | 20 | +17.33 | +17.75 | 20/0/0 | 0.0000 | 0.0001 |
| sonar | taylor | 20 | +19.07 | +19.47 | 20/0/0 | 0.0000 | 0.0001 |
| sonar | magnitude_layerwise@lr32 | 20 | +1.52 | +0.89 | 14/0/6 | 0.0583 | 0.6408 |
| sonar | l1norm_layerwise@lr32 | 20 | +1.31 | +0.07 | 10/0/10 | 0.2774 | 1.0000 |
| sonar | taylor_layerwise@lr32 | 20 | +2.03 | +1.16 | 14/0/6 | 0.0696 | 0.6958 |
| sonar | taylor@lr32 | 20 | +2.84 | +0.77 | 14/0/6 | 0.0826 | 0.7430 |
| wine | magnitude_layerwise | 20 | +50.01 | +51.64 | 20/0/0 | 0.0000 | 0.0001 |
| wine | l1norm_layerwise | 20 | +51.90 | +55.37 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor_layerwise | 20 | +34.75 | +35.35 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor | 20 | +34.91 | +31.47 | 20/0/0 | 0.0000 | 0.0001 |
| wine | magnitude_layerwise@lr32 | 20 | +35.51 | +36.61 | 20/0/0 | 0.0000 | 0.0001 |
| wine | l1norm_layerwise@lr32 | 20 | +33.54 | +32.94 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor_layerwise@lr32 | 20 | +21.64 | +21.96 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor@lr32 | 20 | +21.10 | +18.67 | 20/0/0 | 0.0000 | 0.0001 |
| digits | magnitude_layerwise | 20 | +49.66 | +50.29 | 20/0/0 | 0.0000 | 0.0001 |
| digits | l1norm_layerwise | 20 | +48.52 | +49.05 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor_layerwise | 20 | +57.18 | +57.66 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor | 20 | +61.79 | +62.81 | 20/0/0 | 0.0000 | 0.0001 |
| digits | magnitude_layerwise@lr32 | 20 | +9.21 | +9.50 | 20/0/0 | 0.0000 | 0.0001 |
| digits | l1norm_layerwise@lr32 | 20 | +9.37 | +9.33 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor_layerwise@lr32 | 20 | +10.58 | +10.90 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor@lr32 | 20 | +13.96 | +14.81 | 20/0/0 | 0.0000 | 0.0001 |

**Holm-significant for ATCP++: 34 of 48; for a baseline: 0.**

Mean test accuracy (%) at realised reduction 90 / 95:

| dataset | method | 90% | 95% |
|---|---|---|---|
| titanic | atcp_plus | 79.0 | 78.9 |
| titanic | atcp_plus_nocomp | 79.4 | 77.4 |
| titanic | magnitude_layerwise | 60.1 | 56.2 |
| titanic | l1norm_layerwise | 62.4 | 60.3 |
| titanic | taylor_layerwise | 64.5 | 60.1 |
| titanic | taylor | 64.9 | 59.7 |
| titanic | magnitude_layerwise@lr32 | 79.5 | 78.0 |
| titanic | l1norm_layerwise@lr32 | 79.5 | 78.2 |
| titanic | taylor_layerwise@lr32 | 79.1 | 77.6 |
| titanic | taylor@lr32 | 78.5 | 78.0 |
| breast_cancer | atcp_plus | 97.1 | nan |
| breast_cancer | atcp_plus_nocomp | 95.5 | nan |
| breast_cancer | magnitude_layerwise | 84.1 | nan |
| breast_cancer | l1norm_layerwise | 86.2 | nan |
| breast_cancer | taylor_layerwise | 78.8 | nan |
| breast_cancer | taylor | 71.1 | 65.0 |
| breast_cancer | magnitude_layerwise@lr32 | 98.0 | nan |
| breast_cancer | l1norm_layerwise@lr32 | 97.8 | nan |
| breast_cancer | taylor_layerwise@lr32 | 98.3 | nan |
| breast_cancer | taylor@lr32 | 97.3 | 80.2 |
| banknote | atcp_plus | 99.8 | 99.8 |
| banknote | atcp_plus_nocomp | 99.8 | 98.8 |
| banknote | magnitude_layerwise | 92.1 | 86.8 |
| banknote | l1norm_layerwise | 98.7 | 95.6 |
| banknote | taylor_layerwise | 88.6 | 84.5 |
| banknote | taylor | 90.4 | 84.1 |
| banknote | magnitude_layerwise@lr32 | 99.2 | 98.6 |
| banknote | l1norm_layerwise@lr32 | 99.5 | 99.3 |
| banknote | taylor_layerwise@lr32 | 99.5 | 99.3 |
| banknote | taylor@lr32 | 99.7 | 99.4 |
| sonar | atcp_plus | 81.4 | nan |
| sonar | atcp_plus_nocomp | 78.4 | nan |
| sonar | magnitude_layerwise | 70.9 | nan |
| sonar | l1norm_layerwise | 73.3 | nan |
| sonar | taylor_layerwise | 64.1 | nan |
| sonar | taylor | 61.2 | 54.9 |
| sonar | magnitude_layerwise@lr32 | 81.6 | nan |
| sonar | l1norm_layerwise@lr32 | 81.0 | nan |
| sonar | taylor_layerwise@lr32 | 80.6 | nan |
| sonar | taylor@lr32 | 79.3 | 69.6 |
| wine | atcp_plus | 96.5 | 95.5 |
| wine | atcp_plus_nocomp | 87.2 | 67.2 |
| wine | magnitude_layerwise | 47.3 | 42.9 |
| wine | l1norm_layerwise | 46.2 | 39.7 |
| wine | taylor_layerwise | 65.8 | 49.8 |
| wine | taylor | 64.6 | 51.9 |
| wine | magnitude_layerwise@lr32 | 63.5 | 54.8 |
| wine | l1norm_layerwise@lr32 | 64.7 | 58.0 |
| wine | taylor_layerwise@lr32 | 81.0 | 60.3 |
| wine | taylor@lr32 | 80.0 | 63.8 |
| digits | atcp_plus | 84.6 | nan |
| digits | atcp_plus_nocomp | 66.6 | nan |
| digits | magnitude_layerwise | 38.9 | nan |
| digits | l1norm_layerwise | 40.8 | nan |
| digits | taylor_layerwise | 27.7 | nan |
| digits | taylor | 22.6 | 14.9 |
| digits | magnitude_layerwise@lr32 | 83.5 | nan |
| digits | l1norm_layerwise@lr32 | 82.8 | nan |
| digits | taylor_layerwise@lr32 | 82.0 | nan |
| digits | taylor@lr32 | 71.9 | 41.7 |

## fine-tune epochs = 3

| dataset | vs | n | mean diff | median | W/T/L | p | Holm p |
|---|---|---|---|---|---|---|---|
| titanic | magnitude_layerwise | 20 | +13.07 | +9.03 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | l1norm_layerwise | 20 | +13.62 | +6.31 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | taylor_layerwise | 20 | +10.61 | +9.83 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | taylor | 20 | +11.23 | +8.55 | 20/0/0 | 0.0000 | 0.0001 |
| titanic | magnitude_layerwise@lr32 | 20 | -0.78 | -0.77 | 6/0/14 | 0.0637 | 0.8921 |
| titanic | l1norm_layerwise@lr32 | 20 | -0.69 | -0.22 | 9/0/11 | 0.2162 | 1.0000 |
| titanic | taylor_layerwise@lr32 | 20 | -0.03 | +0.03 | 11/0/9 | 0.8695 | 1.0000 |
| titanic | taylor@lr32 | 20 | -0.37 | -0.34 | 8/0/12 | 0.5217 | 1.0000 |
| breast_cancer | magnitude_layerwise | 20 | +13.88 | +12.06 | 18/0/2 | 0.0000 | 0.0007 |
| breast_cancer | l1norm_layerwise | 20 | +12.62 | +10.06 | 19/0/1 | 0.0000 | 0.0004 |
| breast_cancer | taylor_layerwise | 20 | +17.45 | +15.27 | 19/0/1 | 0.0000 | 0.0001 |
| breast_cancer | taylor | 20 | +21.50 | +18.71 | 20/0/0 | 0.0000 | 0.0001 |
| breast_cancer | magnitude_layerwise@lr32 | 20 | -0.69 | -0.69 | 5/0/15 | 0.0085 | 0.1273 |
| breast_cancer | l1norm_layerwise@lr32 | 20 | -0.68 | -0.57 | 5/0/15 | 0.0014 | 0.0229 |
| breast_cancer | taylor_layerwise@lr32 | 20 | -0.16 | -0.31 | 8/0/12 | 0.2455 | 1.0000 |
| breast_cancer | taylor@lr32 | 20 | -0.06 | -0.58 | 7/0/13 | 0.1893 | 1.0000 |
| banknote | magnitude_layerwise | 20 | +2.65 | +1.62 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | l1norm_layerwise | 20 | +1.13 | +1.07 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | taylor_layerwise | 20 | +5.62 | +3.66 | 20/0/0 | 0.0000 | 0.0001 |
| banknote | taylor | 20 | +5.26 | +1.77 | 18/0/2 | 0.0000 | 0.0002 |
| banknote | magnitude_layerwise@lr32 | 20 | +0.05 | +0.01 | 12/5/3 | 0.0993 | 1.0000 |
| banknote | l1norm_layerwise@lr32 | 20 | +0.00 | +0.00 | 9/7/4 | 0.3437 | 1.0000 |
| banknote | taylor_layerwise@lr32 | 20 | +0.23 | +0.00 | 8/9/3 | 0.0752 | 0.9779 |
| banknote | taylor@lr32 | 20 | +0.04 | +0.00 | 6/9/5 | 0.4763 | 1.0000 |
| sonar | magnitude_layerwise | 20 | +12.98 | +10.78 | 20/0/0 | 0.0000 | 0.0001 |
| sonar | l1norm_layerwise | 20 | +10.12 | +7.21 | 20/0/0 | 0.0000 | 0.0001 |
| sonar | taylor_layerwise | 20 | +16.55 | +18.18 | 20/0/0 | 0.0000 | 0.0001 |
| sonar | taylor | 20 | +18.97 | +21.09 | 20/0/0 | 0.0000 | 0.0001 |
| sonar | magnitude_layerwise@lr32 | 20 | +0.14 | -0.19 | 9/0/11 | 0.7285 | 1.0000 |
| sonar | l1norm_layerwise@lr32 | 20 | +0.46 | -0.09 | 9/0/11 | 0.6215 | 1.0000 |
| sonar | taylor_layerwise@lr32 | 20 | +0.55 | +0.46 | 11/0/9 | 0.7012 | 1.0000 |
| sonar | taylor@lr32 | 20 | +0.21 | -0.59 | 9/0/11 | 1.0000 | 1.0000 |
| wine | magnitude_layerwise | 20 | +47.48 | +48.32 | 20/0/0 | 0.0000 | 0.0001 |
| wine | l1norm_layerwise | 20 | +49.13 | +51.21 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor_layerwise | 20 | +34.08 | +33.72 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor | 20 | +34.75 | +32.08 | 20/0/0 | 0.0000 | 0.0001 |
| wine | magnitude_layerwise@lr32 | 20 | +24.58 | +25.89 | 20/0/0 | 0.0000 | 0.0001 |
| wine | l1norm_layerwise@lr32 | 20 | +21.21 | +22.70 | 20/0/0 | 0.0000 | 0.0001 |
| wine | taylor_layerwise@lr32 | 20 | +11.58 | +12.02 | 18/0/2 | 0.0000 | 0.0003 |
| wine | taylor@lr32 | 20 | +11.42 | +13.06 | 18/0/2 | 0.0000 | 0.0005 |
| digits | magnitude_layerwise | 20 | +42.09 | +42.04 | 20/0/0 | 0.0000 | 0.0001 |
| digits | l1norm_layerwise | 20 | +41.81 | +41.70 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor_layerwise | 20 | +49.23 | +50.16 | 20/0/0 | 0.0000 | 0.0001 |
| digits | taylor | 20 | +56.90 | +56.61 | 20/0/0 | 0.0000 | 0.0001 |
| digits | magnitude_layerwise@lr32 | 20 | +3.47 | +3.23 | 18/0/2 | 0.0000 | 0.0002 |
| digits | l1norm_layerwise@lr32 | 20 | +2.98 | +3.12 | 19/0/1 | 0.0000 | 0.0001 |
| digits | taylor_layerwise@lr32 | 20 | +3.20 | +3.27 | 18/0/2 | 0.0000 | 0.0007 |
| digits | taylor@lr32 | 20 | +4.32 | +3.95 | 17/0/3 | 0.0000 | 0.0005 |

**Holm-significant for ATCP++: 32 of 48; for a baseline: 1.**

Mean test accuracy (%) at realised reduction 90 / 95:

| dataset | method | 90% | 95% |
|---|---|---|---|
| titanic | atcp_plus | 79.0 | 78.9 |
| titanic | atcp_plus_nocomp | 79.0 | 79.6 |
| titanic | magnitude_layerwise | 66.9 | 63.0 |
| titanic | l1norm_layerwise | 66.0 | 63.9 |
| titanic | taylor_layerwise | 69.6 | 64.0 |
| titanic | taylor | 69.5 | 63.3 |
| titanic | magnitude_layerwise@lr32 | 79.8 | 79.8 |
| titanic | l1norm_layerwise@lr32 | 79.8 | 79.5 |
| titanic | taylor_layerwise@lr32 | 79.0 | 79.0 |
| titanic | taylor@lr32 | 79.5 | 79.1 |
| breast_cancer | atcp_plus | 97.4 | nan |
| breast_cancer | atcp_plus_nocomp | 98.1 | nan |
| breast_cancer | magnitude_layerwise | 87.7 | nan |
| breast_cancer | l1norm_layerwise | 88.3 | nan |
| breast_cancer | taylor_layerwise | 81.1 | nan |
| breast_cancer | taylor | 75.2 | 67.8 |
| breast_cancer | magnitude_layerwise@lr32 | 98.0 | nan |
| breast_cancer | l1norm_layerwise@lr32 | 98.1 | nan |
| breast_cancer | taylor_layerwise@lr32 | 97.6 | nan |
| breast_cancer | taylor@lr32 | 97.9 | 95.0 |
| banknote | atcp_plus | 100.0 | 100.0 |
| banknote | atcp_plus_nocomp | 100.0 | 99.9 |
| banknote | magnitude_layerwise | 97.8 | 95.3 |
| banknote | l1norm_layerwise | 99.2 | 97.6 |
| banknote | taylor_layerwise | 95.0 | 91.8 |
| banknote | taylor | 96.0 | 90.9 |
| banknote | magnitude_layerwise@lr32 | 99.9 | 99.9 |
| banknote | l1norm_layerwise@lr32 | 100.0 | 100.0 |
| banknote | taylor_layerwise@lr32 | 99.7 | 99.7 |
| banknote | taylor@lr32 | 100.0 | 99.9 |
| sonar | atcp_plus | 84.1 | nan |
| sonar | atcp_plus_nocomp | 84.8 | nan |
| sonar | magnitude_layerwise | 72.7 | nan |
| sonar | l1norm_layerwise | 75.6 | nan |
| sonar | taylor_layerwise | 68.2 | nan |
| sonar | taylor | 64.3 | 56.7 |
| sonar | magnitude_layerwise@lr32 | 84.3 | nan |
| sonar | l1norm_layerwise@lr32 | 84.0 | nan |
| sonar | taylor_layerwise@lr32 | 84.0 | nan |
| sonar | taylor@lr32 | 84.1 | 81.4 |
| wine | atcp_plus | 96.6 | 96.5 |
| wine | atcp_plus_nocomp | 92.0 | 73.9 |
| wine | magnitude_layerwise | 50.7 | 45.3 |
| wine | l1norm_layerwise | 49.9 | 42.4 |
| wine | taylor_layerwise | 67.2 | 50.4 |
| wine | taylor | 64.9 | 52.9 |
| wine | magnitude_layerwise@lr32 | 74.4 | 66.4 |
| wine | l1norm_layerwise@lr32 | 77.9 | 70.0 |
| wine | taylor_layerwise@lr32 | 90.0 | 75.0 |
| wine | taylor@lr32 | 89.4 | 76.8 |
| digits | atcp_plus | 89.6 | nan |
| digits | atcp_plus_nocomp | 82.2 | nan |
| digits | magnitude_layerwise | 53.6 | nan |
| digits | l1norm_layerwise | 54.4 | nan |
| digits | taylor_layerwise | 43.0 | nan |
| digits | taylor | 31.1 | 18.6 |
| digits | magnitude_layerwise@lr32 | 89.6 | nan |
| digits | l1norm_layerwise@lr32 | 90.5 | nan |
| digits | taylor_layerwise@lr32 | 90.5 | nan |
| digits | taylor@lr32 | 88.4 | 59.9 |
