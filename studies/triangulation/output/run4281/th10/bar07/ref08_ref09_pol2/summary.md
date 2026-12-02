# Run 4281, th 10, DUT bar 7, REF8+REF9

Triangle events: 803. Training (disjoint): {8: 16306, 9: 15250}. Walk pol2, phase bins 10. Bootstrap 200 (retrain=True). Core window ±2.0σ.

## Nominal (disjoint training)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 146.3 ± 55.2 | 40.5 ± 3.2 | 37.9 ± 4.2 |
| σ(tDiff)/2, direct corr. (Method A) | 55.6 ± 2.3 | 42.4 ± 1.9 | 35.8 ± 2.3 |
| σ(tDiff)/2, matched corr. | 66.1 ± 2.6 | 47.0 ± 2.0 | 40.3 ± 2.7 |
| σ_R1 (REF8) | 198.7 ± 28.1 | 52.7 ± 2.9 | 43.1 ± 3.3 |
| σ_R2 (REF9) | 205.6 ± 37.5 | 49.2 ± 2.9 | 41.6 ± 3.7 |
| σ_L (DUT) | 165.7 ± 51.6 | 67.2 ± 3.4 | 59.8 ± 4.2 |
| σ_R (DUT channel) | 155.3 ± 46.0 | 73.7 ± 3.2 | 64.0 ± 4.1 |
| cov(tL,tR) [ps²] | 17047 ± 15342 | 567 ± 327 | 586 ± 505 |
| ρ(tL,tR) | 0.662 ± 0.388 | 0.114 ± 0.064 | 0.153 ± 0.123 |
| σ_D − A_direct | 90.7 ± 54.5 | -1.9 ± 3.5 | 2.1 ± 4.8 |
| σ_D − A_matched | 80.2 ± 54.5 | -6.5 ± 3.5 | -2.4 ± 5.1 |
| σ_D / A_matched | 2.214 ± 0.818 | 0.862 ± 0.073 | 0.940 ± 0.129 |
| √((1+ρ)/(1−ρ)) | 2.219 ± 0.829 | 1.122 ± 0.072 | 1.167 ± 0.159 |
| ρ REF8 channels | 0.694 ± 0.077 | -0.107 ± 0.098 | 0.048 ± 0.207 |
| ρ REF9 channels | 0.670 ± 0.106 | -0.081 ± 0.089 | -0.150 ± 0.165 |
| σ(tDiff)/2 REF8 | 85.7 ± 3.1 | 67.0 ± 3.4 | 53.5 ± 5.4 |
| σ(tDiff)/2 REF9 | 97.6 ± 7.5 | 62.2 ± 2.6 | 52.7 ± 3.9 |
| significance z (direct / matched) | 1.67 / 1.47 | -0.54 / -1.85 | 0.44 / -0.47 |

## Cross-check: two-fold inside triangle

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 155.6 ± 48.2 | 47.2 ± 2.6 | 44.6 ± 2.5 |
| σ(tDiff)/2, direct corr. (Method A) | 51.2 ± 2.0 | 39.7 ± 1.5 | 37.6 ± 1.1 |
| σ(tDiff)/2, matched corr. | 65.5 ± 2.6 | 49.4 ± 1.9 | 40.5 ± 2.0 |
| σ_R1 (REF8) | 182.9 ± 31.5 | 42.8 ± 2.5 | 36.3 ± 2.9 |
| σ_R2 (REF9) | 192.3 ± 34.2 | 34.1 ± 3.1 | 28.9 ± 3.5 |
| σ_L (DUT) | 173.6 ± 46.4 | 73.8 ± 3.0 | 65.1 ± 3.5 |
| σ_R (DUT channel) | 163.9 ± 41.2 | 80.5 ± 3.0 | 70.4 ± 3.2 |
| cov(tL,tR) [ps²] | 19926 ± 14883 | 1087 ± 382 | 1315 ± 424 |
| ρ(tL,tR) | 0.700 ± 0.236 | 0.183 ± 0.061 | 0.287 ± 0.077 |
| σ_D − A_direct | 104.4 ± 48.2 | 7.5 ± 3.0 | 7.0 ± 2.8 |
| σ_D − A_matched | 90.1 ± 48.3 | -2.2 ± 3.3 | 4.1 ± 3.1 |
| σ_D / A_matched | 2.377 ± 0.747 | 0.956 ± 0.066 | 1.101 ± 0.078 |
| √((1+ρ)/(1−ρ)) | 2.382 ± 0.754 | 1.203 ± 0.076 | 1.344 ± 0.112 |
| ρ REF8 channels | 0.656 ± 0.109 | -0.247 ± 0.104 | -0.123 ± 0.207 |
| ρ REF9 channels | 0.640 ± 0.117 | -0.258 ± 0.094 | -0.293 ± 0.152 |
| σ(tDiff)/2 REF8 | 84.5 ± 3.2 | 66.0 ± 3.2 | 51.3 ± 4.7 |
| σ(tDiff)/2 REF9 | 95.9 ± 6.7 | 63.5 ± 2.8 | 54.3 ± 3.0 |
| significance z (direct / matched) | 2.17 / 1.87 | 2.53 / -0.66 | 2.53 / 1.32 |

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
| R1L-R1R | 803 | 171.4 | 134.1 | 8 | 0 | 3 |
| R1L-D | 803 | 274.1 | 97.4 | 23 | 15 | 23 |
| R1R-D | 803 | 247.7 | 100.1 | 19 | 9 | 19 |
| R2L-R2R | 803 | 195.2 | 124.4 | 11 | 7 | 10 |
| R2L-D | 803 | 236.8 | 93.9 | 14 | 8 | 14 |
| R2R-D | 803 | 300.6 | 93.7 | 19 | 16 | 20 |
| D-R1 | 803 | 246.8 | 66.5 | 24 | 12 | 29 |
| D-R2 | 803 | 252.4 | 63.7 | 17 | 10 | 29 |
| R1-R2 | 803 | 285.9 | 72.1 | 35 | 16 | 40 |
| L-R1 | 803 | 255.9 | 82.6 | 23 | 11 | 27 |
| L-R2 | 803 | 266.8 | 86.2 | 18 | 10 | 20 |
| Rch-R1 | 803 | 255.0 | 94.9 | 25 | 11 | 25 |
| Rch-R2 | 803 | 254.8 | 84.1 | 19 | 8 | 23 |
| tDiff_matched | 803 | 132.2 | 93.9 | 7 | 0 | 9 |
| tDiff_direct | 803 | 111.2 | 84.8 | 2 | 0 | 5 |

Archived invalid-phase-bin events (legacy ~1.5 ns shift): {'triangle': 0, 'sample1': 0, 'sample2': 0}
Archived DUT correction mismatch between REF samples: {'rms': 9.493895156869185, 'sigma_eff': 7.064276702107918}

## Hardware flags

- REF8 and REF9 share TOFHIR ASIC [4]: common-mode noise biases sigma_R1, sigma_R2 low and sigma_D high
- DUT L and R are on the same ASIC [7]: ASIC common mode cancels in tL-tR
- All channels 0-255 are in one readout stream (likely a common board clock). Fully common terms cancel in every difference and cannot be measured.
