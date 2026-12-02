# Run 4281, th 10, DUT bar 7, REF8+REF9

Triangle events: 803. Training (disjoint): {8: 16306, 9: 15250}. Walk pol3, phase bins 10. Bootstrap 200 (retrain=True). Core window ±2.0σ.

## Nominal (disjoint training)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 148.3 ± 54.6 | 41.3 ± 3.2 | 35.4 ± 4.1 |
| σ(tDiff)/2, direct corr. (Method A) | 58.8 ± 3.0 | 41.6 ± 1.7 | 35.5 ± 2.3 |
| σ(tDiff)/2, matched corr. | 65.6 ± 2.6 | 46.6 ± 2.0 | 40.6 ± 2.7 |
| σ_R1 (REF8) | 196.4 ± 28.3 | 52.3 ± 3.0 | 45.3 ± 3.2 |
| σ_R2 (REF9) | 203.8 ± 37.7 | 49.6 ± 2.8 | 41.8 ± 3.7 |
| σ_L (DUT) | 167.2 ± 51.2 | 67.3 ± 3.5 | 59.0 ± 4.3 |
| σ_R (DUT channel) | 156.9 ± 45.6 | 74.1 ± 3.2 | 62.9 ± 4.5 |
| cov(tL,tR) [ps²] | 17679 ± 15387 | 662 ± 352 | 429 ± 551 |
| ρ(tL,tR) | 0.674 ± 0.351 | 0.133 ± 0.069 | 0.116 ± 0.134 |
| σ_D − A_direct | 89.4 ± 54.0 | -0.3 ± 3.4 | -0.0 ± 5.0 |
| σ_D − A_matched | 82.7 ± 53.9 | -5.3 ± 3.6 | -5.1 ± 5.1 |
| σ_D / A_matched | 2.260 ± 0.815 | 0.885 ± 0.075 | 0.874 ± 0.128 |
| √((1+ρ)/(1−ρ)) | 2.266 ± 0.824 | 1.143 ± 0.078 | 1.123 ± 0.173 |
| ρ REF8 channels | 0.686 ± 0.080 | -0.109 ± 0.096 | 0.088 ± 0.190 |
| ρ REF9 channels | 0.664 ± 0.110 | -0.111 ± 0.085 | -0.152 ± 0.151 |
| σ(tDiff)/2 REF8 | 86.0 ± 3.1 | 66.7 ± 3.4 | 53.9 ± 5.4 |
| σ(tDiff)/2 REF9 | 97.6 ± 7.4 | 62.8 ± 2.8 | 53.1 ± 3.6 |
| significance z (direct / matched) | 1.66 / 1.53 | -0.09 / -1.48 | -0.01 / -1.01 |

## Cross-check: two-fold inside triangle

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 159.0 ± 47.7 | 47.7 ± 2.4 | 42.3 ± 2.3 |
| σ(tDiff)/2, direct corr. (Method A) | 50.5 ± 2.1 | 38.1 ± 1.4 | 36.0 ± 1.5 |
| σ(tDiff)/2, matched corr. | 65.2 ± 2.6 | 49.1 ± 2.0 | 40.7 ± 1.8 |
| σ_R1 (REF8) | 180.1 ± 31.2 | 43.0 ± 2.4 | 37.8 ± 2.5 |
| σ_R2 (REF9) | 190.0 ± 34.4 | 34.3 ± 2.9 | 29.5 ± 2.9 |
| σ_L (DUT) | 176.5 ± 46.2 | 74.2 ± 3.1 | 68.8 ± 3.0 |
| σ_R (DUT channel) | 167.1 ± 41.0 | 80.6 ± 3.1 | 73.2 ± 3.8 |
| cov(tL,tR) [ps²] | 21035 ± 15116 | 1187 ± 377 | 1723 ± 431 |
| ρ(tL,tR) | 0.713 ± 0.214 | 0.198 ± 0.059 | 0.342 ± 0.071 |
| σ_D − A_direct | 108.6 ± 47.6 | 9.6 ± 2.7 | 6.3 ± 2.8 |
| σ_D − A_matched | 93.8 ± 47.7 | -1.4 ± 3.1 | 1.6 ± 2.7 |
| σ_D / A_matched | 2.439 ± 0.741 | 0.972 ± 0.063 | 1.040 ± 0.069 |
| √((1+ρ)/(1−ρ)) | 2.444 ± 0.749 | 1.222 ± 0.075 | 1.429 ± 0.114 |
| ρ REF8 channels | 0.641 ± 0.114 | -0.260 ± 0.104 | -0.115 ± 0.172 |
| ρ REF9 channels | 0.633 ± 0.122 | -0.286 ± 0.099 | -0.149 ± 0.131 |
| σ(tDiff)/2 REF8 | 85.3 ± 3.1 | 67.9 ± 3.3 | 53.0 ± 4.2 |
| σ(tDiff)/2 REF9 | 96.1 ± 6.7 | 63.6 ± 2.6 | 53.2 ± 2.7 |
| significance z (direct / matched) | 2.28 / 1.97 | 3.51 / -0.45 | 2.26 / 0.59 |

## Cross-check: archived in-sample corrections

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 157.6 ± 50.0 | 40.8 ± 3.0 | 35.4 ± 2.9 |
| σ(tDiff)/2, direct corr. (Method A) | 57.1 ± 2.1 | 43.5 ± 2.1 | 37.0 ± 2.3 |
| σ(tDiff)/2, matched corr. | 66.1 ± 2.4 | 48.3 ± 1.9 | 41.7 ± 2.0 |
| σ_R1 (REF8) | 191.0 ± 26.7 | 53.5 ± 2.8 | 46.6 ± 2.2 |
| σ_R2 (REF9) | 194.3 ± 30.9 | 45.5 ± 3.1 | 35.9 ± 3.0 |
| σ_L (DUT) | 176.4 ± 47.7 | 66.4 ± 3.5 | 62.7 ± 3.8 |
| σ_R (DUT channel) | 165.0 ± 43.0 | 73.8 ± 3.3 | 65.9 ± 3.9 |
| cov(tL,tR) [ps²] | 20420 ± 15567 | 261 ± 367 | 655 ± 434 |
| ρ(tL,tR) | 0.702 ± 0.246 | 0.053 ± 0.073 | 0.158 ± 0.094 |
| σ_D − A_direct | 100.5 ± 49.8 | -2.7 ± 3.2 | -1.6 ± 3.6 |
| σ_D − A_matched | 91.5 ± 49.8 | -7.5 ± 3.2 | -6.4 ± 3.4 |
| σ_D / A_matched | 2.383 ± 0.753 | 0.846 ± 0.065 | 0.847 ± 0.081 |
| √((1+ρ)/(1−ρ)) | 2.388 ± 0.763 | 1.055 ± 0.077 | 1.173 ± 0.120 |
| ρ REF8 channels | 0.665 ± 0.078 | -0.104 ± 0.085 | -0.059 ± 0.179 |
| ρ REF9 channels | 0.640 ± 0.099 | -0.107 ± 0.078 | -0.054 ± 0.190 |
| σ(tDiff)/2 REF8 | 86.6 ± 3.1 | 68.0 ± 3.4 | 57.0 ± 4.6 |
| σ(tDiff)/2 REF9 | 97.8 ± 7.3 | 62.8 ± 2.6 | 52.2 ± 4.0 |
| significance z (direct / matched) | 2.02 / 1.84 | -0.83 / -2.31 | -0.45 / -1.89 |

## Outliers (triangle events, relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| R1L-R1R | 803 | 172.0 | 133.5 | 9 | 0 | 3 |
| R1L-D | 803 | 273.7 | 98.0 | 23 | 15 | 23 |
| R1R-D | 803 | 246.9 | 99.4 | 19 | 9 | 19 |
| R2L-R2R | 803 | 195.2 | 125.5 | 11 | 6 | 10 |
| R2L-D | 803 | 236.9 | 93.1 | 14 | 8 | 14 |
| R2R-D | 803 | 299.8 | 94.4 | 19 | 16 | 19 |
| D-R1 | 803 | 246.1 | 66.6 | 24 | 12 | 29 |
| D-R2 | 803 | 252.0 | 64.5 | 17 | 10 | 29 |
| R1-R2 | 803 | 283.0 | 72.1 | 34 | 14 | 39 |
| L-R1 | 803 | 255.2 | 82.7 | 23 | 11 | 26 |
| L-R2 | 803 | 266.3 | 86.0 | 17 | 11 | 20 |
| Rch-R1 | 803 | 254.2 | 94.8 | 25 | 11 | 25 |
| Rch-R2 | 803 | 254.4 | 84.7 | 18 | 8 | 21 |
| tDiff_matched | 803 | 131.2 | 93.2 | 7 | 0 | 9 |
| tDiff_direct | 803 | 117.7 | 83.2 | 6 | 0 | 11 |

Archived invalid-phase-bin events (legacy ~1.5 ns shift): {'triangle': 0, 'sample1': 0, 'sample2': 0}
Archived DUT correction mismatch between REF samples: {'rms': 9.493895156869185, 'sigma_eff': 7.064276702107918}

## Hardware flags

- REF8 and REF9 share TOFHIR ASIC [4]: common-mode noise biases sigma_R1, sigma_R2 low and sigma_D high
- DUT L and R are on the same ASIC [7]: ASIC common mode cancels in tL-tR
- All channels 0-255 are in one readout stream (likely a common board clock). Fully common terms cancel in every difference and cannot be measured.
