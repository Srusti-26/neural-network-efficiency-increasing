# Selection vs compensation: ATCP++ (QR selection) vs the SAME pipeline with simpler scores (20 fresh seeds)


## fine-tune epochs = 0

| dataset | vs | mean diff | W/T/L | p | Holm p |
|---|---|---|---|---|---|
| titanic | ctl_magnitude_lr16 | +2.69 | 18/0/2 | 0.0000 | 0.0005 |
| titanic | ctl_taylor_lr16 | +1.69 | 14/0/6 | 0.0014 | 0.0215 |
| titanic | ctl_l1_lr16 | +2.18 | 16/0/4 | 0.0017 | 0.0237 |
| titanic | plus_random | +0.47 | 11/0/9 | 0.5958 | 0.5958 |
| breast_cancer | ctl_magnitude_lr16 | +2.07 | 16/0/4 | 0.0037 | 0.0402 |
| breast_cancer | ctl_taylor_lr16 | +7.22 | 20/0/0 | 0.0000 | 0.0000 |
| breast_cancer | ctl_l1_lr16 | +2.66 | 18/0/2 | 0.0003 | 0.0055 |
| breast_cancer | plus_random | +2.61 | 16/0/4 | 0.0027 | 0.0353 |
| banknote | ctl_magnitude_lr16 | +0.22 | 14/1/5 | 0.0093 | 0.0560 |
| banknote | ctl_taylor_lr16 | +0.15 | 14/4/2 | 0.0032 | 0.0381 |
| banknote | ctl_l1_lr16 | +0.18 | 14/4/2 | 0.0052 | 0.0486 |
| banknote | plus_random | +0.66 | 15/3/2 | 0.0005 | 0.0080 |
| sonar | ctl_magnitude_lr16 | +2.32 | 15/0/5 | 0.0583 | 0.1818 |
| sonar | ctl_taylor_lr16 | +3.57 | 19/0/1 | 0.0000 | 0.0005 |
| sonar | ctl_l1_lr16 | +1.94 | 15/0/5 | 0.0441 | 0.1818 |
| sonar | plus_random | +2.97 | 12/1/7 | 0.0586 | 0.1818 |
| wine | ctl_magnitude_lr16 | +3.95 | 13/1/6 | 0.0079 | 0.0554 |
| wine | ctl_taylor_lr16 | +3.34 | 12/1/7 | 0.0364 | 0.1818 |
| wine | ctl_l1_lr16 | +4.38 | 14/0/6 | 0.0049 | 0.0486 |
| wine | plus_random | +3.70 | 14/2/4 | 0.0065 | 0.0519 |
| digits | ctl_magnitude_lr16 | +8.04 | 20/0/0 | 0.0000 | 0.0000 |
| digits | ctl_taylor_lr16 | +10.76 | 20/0/0 | 0.0000 | 0.0000 |
| digits | ctl_l1_lr16 | +9.14 | 19/0/1 | 0.0000 | 0.0001 |
| digits | plus_random | +11.36 | 19/0/1 | 0.0000 | 0.0001 |

**Holm-significant for QR: 16 of 24; for the simpler score: 0.**

## fine-tune epochs = 1

| dataset | vs | mean diff | W/T/L | p | Holm p |
|---|---|---|---|---|---|
| titanic | ctl_magnitude_lr16 | +0.30 | 12/0/8 | 0.2774 | 1.0000 |
| titanic | ctl_taylor_lr16 | +0.50 | 10/0/10 | 0.2774 | 1.0000 |
| titanic | ctl_l1_lr16 | +0.36 | 14/0/6 | 0.0826 | 1.0000 |
| titanic | plus_random | -0.02 | 11/0/9 | 0.8695 | 1.0000 |
| breast_cancer | ctl_magnitude_lr16 | +0.22 | 12/1/7 | 0.2432 | 1.0000 |
| breast_cancer | ctl_taylor_lr16 | +0.11 | 11/0/9 | 0.7012 | 1.0000 |
| breast_cancer | ctl_l1_lr16 | -0.11 | 9/1/10 | 0.7172 | 1.0000 |
| breast_cancer | plus_random | +0.19 | 11/0/9 | 0.6742 | 1.0000 |
| banknote | ctl_magnitude_lr16 | -0.06 | 10/4/6 | 0.5694 | 1.0000 |
| banknote | ctl_taylor_lr16 | +0.11 | 13/3/4 | 0.0720 | 1.0000 |
| banknote | ctl_l1_lr16 | -0.02 | 10/1/9 | 0.7475 | 1.0000 |
| banknote | plus_random | +0.20 | 17/0/3 | 0.0023 | 0.0465 |
| sonar | ctl_magnitude_lr16 | +0.16 | 8/0/12 | 0.9563 | 1.0000 |
| sonar | ctl_taylor_lr16 | -0.30 | 12/0/8 | 0.9273 | 1.0000 |
| sonar | ctl_l1_lr16 | +0.37 | 10/0/10 | 0.9563 | 1.0000 |
| sonar | plus_random | +0.96 | 9/0/11 | 0.7012 | 1.0000 |
| wine | ctl_magnitude_lr16 | +2.87 | 14/2/4 | 0.0061 | 0.1091 |
| wine | ctl_taylor_lr16 | +1.39 | 11/1/8 | 0.2120 | 1.0000 |
| wine | ctl_l1_lr16 | +2.51 | 12/0/8 | 0.0859 | 1.0000 |
| wine | plus_random | +3.45 | 14/3/3 | 0.0049 | 0.0922 |
| digits | ctl_magnitude_lr16 | +2.14 | 17/0/3 | 0.0004 | 0.0095 |
| digits | ctl_taylor_lr16 | +3.79 | 16/0/4 | 0.0004 | 0.0095 |
| digits | ctl_l1_lr16 | +3.21 | 17/0/3 | 0.0004 | 0.0095 |
| digits | plus_random | +3.43 | 16/0/4 | 0.0012 | 0.0254 |

**Holm-significant for QR: 5 of 24; for the simpler score: 0.**

## fine-tune epochs = 3

| dataset | vs | mean diff | W/T/L | p | Holm p |
|---|---|---|---|---|---|
| titanic | ctl_magnitude_lr16 | -0.39 | 8/0/12 | 0.1536 | 1.0000 |
| titanic | ctl_taylor_lr16 | +0.33 | 10/0/10 | 0.5706 | 1.0000 |
| titanic | ctl_l1_lr16 | +0.16 | 8/0/12 | 0.8983 | 1.0000 |
| titanic | plus_random | -0.27 | 9/0/11 | 0.5459 | 1.0000 |
| breast_cancer | ctl_magnitude_lr16 | -0.08 | 10/1/9 | 0.7782 | 1.0000 |
| breast_cancer | ctl_taylor_lr16 | +0.34 | 13/1/6 | 0.1165 | 1.0000 |
| breast_cancer | ctl_l1_lr16 | +0.10 | 13/1/6 | 0.3760 | 1.0000 |
| breast_cancer | plus_random | -0.09 | 8/0/12 | 0.6742 | 1.0000 |
| banknote | ctl_magnitude_lr16 | +0.00 | 6/10/4 | 0.6421 | 1.0000 |
| banknote | ctl_taylor_lr16 | +0.03 | 11/5/4 | 0.0682 | 1.0000 |
| banknote | ctl_l1_lr16 | -0.02 | 3/12/5 | 0.5730 | 1.0000 |
| banknote | plus_random | +0.01 | 8/8/4 | 0.3668 | 1.0000 |
| sonar | ctl_magnitude_lr16 | +0.76 | 12/0/8 | 0.3884 | 1.0000 |
| sonar | ctl_taylor_lr16 | +0.26 | 12/0/8 | 0.4980 | 1.0000 |
| sonar | ctl_l1_lr16 | +0.68 | 12/0/8 | 0.4524 | 1.0000 |
| sonar | plus_random | +1.40 | 13/0/7 | 0.0973 | 1.0000 |
| wine | ctl_magnitude_lr16 | +1.24 | 13/1/6 | 0.0834 | 1.0000 |
| wine | ctl_taylor_lr16 | +0.74 | 10/2/8 | 0.2667 | 1.0000 |
| wine | ctl_l1_lr16 | +1.07 | 9/5/6 | 0.2011 | 1.0000 |
| wine | plus_random | +2.06 | 15/1/4 | 0.0486 | 0.9725 |
| digits | ctl_magnitude_lr16 | +1.32 | 14/0/6 | 0.0266 | 0.5595 |
| digits | ctl_taylor_lr16 | +1.73 | 15/0/5 | 0.0094 | 0.2265 |
| digits | ctl_l1_lr16 | +1.25 | 14/0/6 | 0.0153 | 0.3522 |
| digits | plus_random | +1.81 | 14/0/6 | 0.0172 | 0.3780 |

**Holm-significant for QR: 0 of 24; for the simpler score: 0.**
