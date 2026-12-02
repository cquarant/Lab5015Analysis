# Run 4281, th 10, DUT bar 7, REF8+REF9

Triangle events: 803. Training (disjoint): {8: 16306, 9: 15250}. Walk pol1, phase bins 10. Bootstrap 500 (retrain=True). Core window ±2.0σ.

## Nominal (disjoint training)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 149.4 ± 51.1 | 43.6 ± 2.8 | 38.8 ± 3.6 |
| σ(tDiff)/2, direct corr. (Method A) | 55.9 ± 2.3 | 42.7 ± 1.8 | 35.8 ± 2.2 |
| σ(tDiff)/2, matched corr. | 65.5 ± 2.6 | 46.7 ± 2.0 | 40.7 ± 2.6 |
| σ_R1 (REF8) | 196.0 ± 28.6 | 49.2 ± 2.9 | 42.1 ± 3.3 |
| σ_R2 (REF9) | 202.9 ± 35.5 | 46.7 ± 3.0 | 39.2 ± 3.7 |
| σ_L (DUT) | 168.5 ± 49.1 | 68.7 ± 3.3 | 63.0 ± 3.6 |
| σ_R (DUT channel) | 157.7 ± 43.5 | 76.1 ± 3.3 | 65.6 ± 4.2 |
| cov(tL,tR) [ps²] | 18039 ± 14952 | 894 ± 378 | 833 ± 495 |
| ρ(tL,tR) | 0.679 ± 0.334 | 0.171 ± 0.068 | 0.202 ± 0.108 |
| σ_D − A_direct | 93.6 ± 50.6 | 0.9 ± 3.2 | 2.9 ± 4.2 |
| σ_D − A_matched | 83.9 ± 50.6 | -3.1 ± 3.3 | -1.9 ± 4.6 |
| σ_D / A_matched | 2.281 ± 0.768 | 0.933 ± 0.069 | 0.954 ± 0.118 |
| √((1+ρ)/(1−ρ)) | 2.288 ± 0.777 | 1.188 ± 0.082 | 1.227 ± 0.156 |
| ρ REF8 channels | 0.688 ± 0.082 | -0.129 ± 0.097 | 0.075 ± 0.174 |
| ρ REF9 channels | 0.665 ± 0.105 | -0.096 ± 0.081 | 0.061 ± 0.155 |
| σ(tDiff)/2 REF8 | 85.4 ± 3.0 | 66.5 ± 3.3 | 52.2 ± 4.3 |
| σ(tDiff)/2 REF9 | 97.6 ± 7.3 | 60.8 ± 2.6 | 49.4 ± 4.0 |
| significance z (direct / matched) | 1.85 / 1.66 | 0.30 / -0.95 | 0.70 / -0.41 |

## Cross-check: two-fold inside triangle

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 159.6 ± 45.6 | 47.9 ± 2.3 | 44.4 ± 2.3 |
| σ(tDiff)/2, direct corr. (Method A) | 50.5 ± 1.9 | 39.3 ± 1.5 | 37.4 ± 1.6 |
| σ(tDiff)/2, matched corr. | 64.7 ± 2.5 | 48.9 ± 1.9 | 40.7 ± 2.0 |
| σ_R1 (REF8) | 180.1 ± 30.5 | 43.2 ± 2.7 | 37.2 ± 3.0 |
| σ_R2 (REF9) | 190.1 ± 35.9 | 35.1 ± 2.9 | 27.9 ± 3.2 |
| σ_L (DUT) | 177.2 ± 44.2 | 73.4 ± 2.9 | 64.8 ± 3.5 |
| σ_R (DUT channel) | 167.1 ± 39.6 | 79.4 ± 2.8 | 69.2 ± 3.0 |
| cov(tL,tR) [ps²] | 21302 ± 14526 | 1071 ± 344 | 1190 ± 400 |
| ρ(tL,tR) | 0.719 ± 0.200 | 0.184 ± 0.057 | 0.265 ± 0.077 |
| σ_D − A_direct | 109.1 ± 45.6 | 8.6 ± 2.7 | 7.0 ± 2.7 |
| σ_D − A_matched | 95.0 ± 45.5 | -1.0 ± 3.0 | 3.8 ± 3.1 |
| σ_D / A_matched | 2.469 ± 0.711 | 0.980 ± 0.062 | 1.093 ± 0.077 |
| √((1+ρ)/(1−ρ)) | 2.475 ± 0.719 | 1.204 ± 0.070 | 1.312 ± 0.108 |
| ρ REF8 channels | 0.646 ± 0.110 | -0.245 ± 0.099 | -0.090 ± 0.177 |
| ρ REF9 channels | 0.631 ± 0.126 | -0.306 ± 0.093 | -0.228 ± 0.152 |
| σ(tDiff)/2 REF8 | 84.8 ± 3.0 | 66.1 ± 2.8 | 51.6 ± 4.2 |
| σ(tDiff)/2 REF9 | 96.5 ± 6.9 | 63.6 ± 2.8 | 53.9 ± 3.2 |
| significance z (direct / matched) | 2.39 / 2.09 | 3.13 / -0.32 | 2.61 / 1.23 |

## Cross-check: archived in-sample corrections

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 157.6 ± 50.0 | 40.8 ± 3.2 | 35.4 ± 3.0 |
| σ(tDiff)/2, direct corr. (Method A) | 57.1 ± 2.3 | 43.5 ± 2.0 | 37.0 ± 2.3 |
| σ(tDiff)/2, matched corr. | 66.1 ± 2.6 | 48.3 ± 1.8 | 41.7 ± 2.0 |
| σ_R1 (REF8) | 191.0 ± 26.6 | 53.5 ± 2.8 | 46.6 ± 2.4 |
| σ_R2 (REF9) | 194.3 ± 33.3 | 45.5 ± 3.0 | 35.9 ± 2.9 |
| σ_L (DUT) | 176.4 ± 48.2 | 66.4 ± 3.3 | 62.7 ± 3.6 |
| σ_R (DUT channel) | 165.0 ± 42.9 | 73.8 ± 3.6 | 65.9 ± 3.7 |
| cov(tL,tR) [ps²] | 20420 ± 16099 | 261 ± 367 | 655 ± 435 |
| ρ(tL,tR) | 0.702 ± 0.237 | 0.053 ± 0.072 | 0.158 ± 0.097 |
| σ_D − A_direct | 100.5 ± 49.9 | -2.7 ± 3.4 | -1.6 ± 3.7 |
| σ_D − A_matched | 91.5 ± 49.9 | -7.5 ± 3.4 | -6.4 ± 3.5 |
| σ_D / A_matched | 2.383 ± 0.759 | 0.846 ± 0.068 | 0.847 ± 0.085 |
| √((1+ρ)/(1−ρ)) | 2.388 ± 0.770 | 1.055 ± 0.077 | 1.173 ± 0.124 |
| ρ REF8 channels | 0.665 ± 0.082 | -0.104 ± 0.093 | -0.059 ± 0.177 |
| ρ REF9 channels | 0.640 ± 0.110 | -0.107 ± 0.081 | -0.054 ± 0.183 |
| σ(tDiff)/2 REF8 | 86.6 ± 3.2 | 68.0 ± 3.4 | 57.0 ± 4.5 |
| σ(tDiff)/2 REF9 | 97.8 ± 7.3 | 62.8 ± 2.5 | 52.2 ± 4.0 |
| significance z (direct / matched) | 2.02 / 1.83 | -0.78 / -2.22 | -0.43 / -1.80 |

## Outliers (triangle events, relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| R1L-R1R | 803 | 170.8 | 133.1 | 7 | 0 | 3 |
| R1L-D | 803 | 273.2 | 95.0 | 23 | 15 | 23 |
| R1R-D | 803 | 247.9 | 102.3 | 20 | 9 | 19 |
| R2L-R2R | 803 | 195.3 | 121.7 | 12 | 7 | 10 |
| R2L-D | 803 | 235.7 | 93.3 | 14 | 8 | 14 |
| R2R-D | 803 | 300.8 | 92.8 | 19 | 16 | 20 |
| D-R1 | 803 | 246.5 | 65.7 | 24 | 12 | 29 |
| D-R2 | 803 | 252.0 | 63.9 | 17 | 10 | 29 |
| R1-R2 | 803 | 282.1 | 67.8 | 34 | 14 | 40 |
| L-R1 | 803 | 255.8 | 81.0 | 23 | 11 | 27 |
| L-R2 | 803 | 266.3 | 86.5 | 17 | 10 | 21 |
| Rch-R1 | 803 | 254.3 | 96.0 | 25 | 11 | 25 |
| Rch-R2 | 803 | 254.2 | 83.4 | 18 | 8 | 22 |
| tDiff_matched | 803 | 131.0 | 93.4 | 7 | 0 | 8 |
| tDiff_direct | 803 | 111.7 | 85.3 | 2 | 0 | 4 |

Archived invalid-phase-bin events (legacy ~1.5 ns shift): {'triangle': 0, 'sample1': 0, 'sample2': 0}
Archived DUT correction mismatch between REF samples: {'rms': 9.493895156869185, 'sigma_eff': 7.064276702107918}

## Hardware flags

- REF8 and REF9 share TOFHIR ASIC [4]: common-mode noise biases sigma_R1, sigma_R2 low and sigma_D high
- DUT L and R are on the same ASIC [7]: ASIC common mode cancels in tL-tR
- All channels 0-255 are in one readout stream (likely a common board clock). Fully common terms cancel in every difference and cannot be measured.
