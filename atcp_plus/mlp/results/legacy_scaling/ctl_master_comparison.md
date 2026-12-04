# Selection vs compensation: ATCP++ (QR selection) vs the SAME pipeline with simpler scores (20 fresh seeds)


## fine-tune epochs = 0

| dataset | vs | mean diff | W/T/L | p | Holm p |
|---|---|---|---|---|---|
| titanic | ctl_magnitude_lr16 | +2.97 | 18/0/2 | 0.0002 | 0.0032 |
| titanic | ctl_taylor_lr16 | +1.69 | 15/0/5 | 0.0017 | 0.0253 |
| titanic | ctl_l1_lr16 | +2.28 | 15/0/5 | 0.0007 | 0.0127 |
| titanic | plus_random | +0.64 | 11/0/9 | 0.4304 | 0.4304 |
| breast_cancer | ctl_magnitude_lr16 | +2.00 | 15/0/5 | 0.0073 | 0.0584 |
| breast_cancer | ctl_taylor_lr16 | +7.35 | 19/0/1 | 0.0000 | 0.0004 |
| breast_cancer | ctl_l1_lr16 | +1.79 | 15/0/5 | 0.0056 | 0.0583 |
| breast_cancer | plus_random | +2.37 | 17/0/3 | 0.0080 | 0.0584 |
| banknote | ctl_magnitude_lr16 | +0.21 | 13/1/6 | 0.0296 | 0.1480 |
| banknote | ctl_taylor_lr16 | +0.22 | 12/4/4 | 0.0339 | 0.1480 |
| banknote | ctl_l1_lr16 | +0.19 | 13/4/3 | 0.0044 | 0.0572 |
| banknote | plus_random | +0.69 | 14/2/4 | 0.0010 | 0.0161 |
| sonar | ctl_magnitude_lr16 | +3.33 | 14/0/6 | 0.0049 | 0.0583 |
| sonar | ctl_taylor_lr16 | +3.39 | 17/0/3 | 0.0037 | 0.0512 |
| sonar | ctl_l1_lr16 | +2.60 | 14/0/6 | 0.0130 | 0.0782 |
| sonar | plus_random | +3.38 | 13/0/7 | 0.0328 | 0.1480 |
| wine | ctl_magnitude_lr16 | +4.50 | 14/0/6 | 0.0049 | 0.0583 |
| wine | ctl_taylor_lr16 | +2.39 | 13/0/7 | 0.1044 | 0.2087 |
| wine | ctl_l1_lr16 | +5.09 | 14/1/5 | 0.0055 | 0.0583 |
| wine | plus_random | +3.82 | 16/1/3 | 0.0008 | 0.0132 |
| digits | ctl_magnitude_lr16 | +7.88 | 19/0/1 | 0.0000 | 0.0001 |
| digits | ctl_taylor_lr16 | +10.58 | 20/0/0 | 0.0000 | 0.0000 |
| digits | ctl_l1_lr16 | +8.60 | 19/0/1 | 0.0000 | 0.0001 |
| digits | plus_random | +10.87 | 19/0/1 | 0.0000 | 0.0001 |

**Holm-significant for QR: 10 of 24; for the simpler score: 0.**

## fine-tune epochs = 1

| dataset | vs | mean diff | W/T/L | p | Holm p |
|---|---|---|---|---|---|
| titanic | ctl_magnitude_lr16 | +0.16 | 11/1/8 | 0.4749 | 1.0000 |
| titanic | ctl_taylor_lr16 | +0.07 | 7/0/13 | 0.5217 | 1.0000 |
| titanic | ctl_l1_lr16 | +0.50 | 15/0/5 | 0.0400 | 0.6398 |
| titanic | plus_random | -0.06 | 9/0/11 | 0.8408 | 1.0000 |
| breast_cancer | ctl_magnitude_lr16 | +0.06 | 11/0/9 | 0.8695 | 1.0000 |
| breast_cancer | ctl_taylor_lr16 | +0.00 | 11/0/9 | 0.9854 | 1.0000 |
| breast_cancer | ctl_l1_lr16 | -0.17 | 9/0/11 | 0.5217 | 1.0000 |
| breast_cancer | plus_random | +0.30 | 11/0/9 | 0.2958 | 1.0000 |
| banknote | ctl_magnitude_lr16 | -0.06 | 10/2/8 | 0.8617 | 1.0000 |
| banknote | ctl_taylor_lr16 | +0.22 | 12/3/5 | 0.1024 | 1.0000 |
| banknote | ctl_l1_lr16 | -0.04 | 9/3/8 | 0.9058 | 1.0000 |
| banknote | plus_random | +0.21 | 17/0/3 | 0.0040 | 0.0808 |
| sonar | ctl_magnitude_lr16 | +0.49 | 9/0/11 | 0.5958 | 1.0000 |
| sonar | ctl_taylor_lr16 | +1.05 | 12/0/8 | 0.1536 | 1.0000 |
| sonar | ctl_l1_lr16 | +1.13 | 15/0/5 | 0.0759 | 1.0000 |
| sonar | plus_random | +2.06 | 12/0/8 | 0.1140 | 1.0000 |
| wine | ctl_magnitude_lr16 | +2.66 | 14/2/4 | 0.0108 | 0.1842 |
| wine | ctl_taylor_lr16 | +1.55 | 12/2/6 | 0.1330 | 1.0000 |
| wine | ctl_l1_lr16 | +3.73 | 16/1/3 | 0.0048 | 0.0921 |
| wine | plus_random | +3.30 | 14/1/5 | 0.0089 | 0.1603 |
| digits | ctl_magnitude_lr16 | +2.68 | 17/0/3 | 0.0001 | 0.0025 |
| digits | ctl_taylor_lr16 | +3.57 | 17/0/3 | 0.0005 | 0.0111 |
| digits | ctl_l1_lr16 | +2.78 | 16/0/4 | 0.0012 | 0.0266 |
| digits | plus_random | +3.45 | 16/0/4 | 0.0014 | 0.0301 |

**Holm-significant for QR: 4 of 24; for the simpler score: 0.**

## fine-tune epochs = 3

| dataset | vs | mean diff | W/T/L | p | Holm p |
|---|---|---|---|---|---|
| titanic | ctl_magnitude_lr16 | -0.36 | 9/0/11 | 0.3683 | 1.0000 |
| titanic | ctl_taylor_lr16 | +0.48 | 15/0/5 | 0.1536 | 1.0000 |
| titanic | ctl_l1_lr16 | +0.05 | 10/0/10 | 0.7285 | 1.0000 |
| titanic | plus_random | -0.21 | 10/0/10 | 0.7841 | 1.0000 |
| breast_cancer | ctl_magnitude_lr16 | -0.26 | 5/0/15 | 0.0825 | 1.0000 |
| breast_cancer | ctl_taylor_lr16 | +0.44 | 14/0/6 | 0.0419 | 0.7537 |
| breast_cancer | ctl_l1_lr16 | -0.07 | 8/0/12 | 0.4897 | 1.0000 |
| breast_cancer | plus_random | -0.01 | 9/0/11 | 0.8983 | 1.0000 |
| banknote | ctl_magnitude_lr16 | +0.03 | 6/11/3 | 0.1352 | 1.0000 |
| banknote | ctl_taylor_lr16 | +0.04 | 8/9/3 | 0.0323 | 0.6144 |
| banknote | ctl_l1_lr16 | +0.04 | 7/10/3 | 0.0463 | 0.7868 |
| banknote | plus_random | +0.03 | 11/7/2 | 0.0041 | 0.0870 |
| sonar | ctl_magnitude_lr16 | +0.96 | 14/0/6 | 0.3118 | 1.0000 |
| sonar | ctl_taylor_lr16 | +0.21 | 11/0/9 | 0.5706 | 1.0000 |
| sonar | ctl_l1_lr16 | +0.80 | 13/0/7 | 0.2305 | 1.0000 |
| sonar | plus_random | +0.87 | 15/0/5 | 0.3118 | 1.0000 |
| wine | ctl_magnitude_lr16 | +0.63 | 11/1/8 | 0.3981 | 1.0000 |
| wine | ctl_taylor_lr16 | +0.42 | 11/1/8 | 0.6290 | 1.0000 |
| wine | ctl_l1_lr16 | +0.45 | 10/1/9 | 0.6725 | 1.0000 |
| wine | plus_random | +1.83 | 16/0/4 | 0.0646 | 1.0000 |
| digits | ctl_magnitude_lr16 | +1.62 | 17/0/3 | 0.0012 | 0.0266 |
| digits | ctl_taylor_lr16 | +1.71 | 16/0/4 | 0.0049 | 0.0972 |
| digits | ctl_l1_lr16 | +1.74 | 17/0/3 | 0.0002 | 0.0050 |
| digits | plus_random | +2.29 | 16/0/4 | 0.0007 | 0.0163 |

**Holm-significant for QR: 3 of 24; for the simpler score: 0.**
