# Run 4281, th 10, DUT bar 7, REF7+REF8

Triangle events: 871. Training (disjoint): {7: 14227, 8: 16238}. Walk pol1, phase bins 10. Bootstrap 500 (retrain=True). Core window ±2.0σ.

## Nominal (disjoint training)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 201.9 ± 80.1 | 35.5 ± 5.5 | 28.1 ± 6.1 |
| σ(tDiff)/2, direct corr. (Method A) | 61.7 ± 2.6 | 46.6 ± 1.8 | 44.6 ± 2.9 |
| σ(tDiff)/2, matched corr. | 71.7 ± 2.8 | 52.4 ± 2.1 | 47.5 ± 4.0 |
| σ_R1 (REF7) | 244.4 ± 22.3 | 69.4 ± 3.5 | 53.5 ± 4.1 |
| σ_R2 (REF8) | 249.8 ± 30.5 | 59.2 ± 3.8 | 51.2 ± 4.1 |
| σ_L (DUT) | 220.7 ± 82.1 | 72.6 ± 4.2 | 63.1 ± 4.7 |
| σ_R (DUT channel) | 207.7 ± 80.7 | 81.4 ± 4.8 | 71.2 ± 7.3 |
| cov(tL,tR) [ps²] | 35639 ± 34070 | 450 ± 534 | 20 ± 851 |
| ρ(tL,tR) | 0.777 ± 1.188 | 0.076 ± 0.088 | 0.005 ± 0.189 |
| σ_D − A_direct | 140.2 ± 80.3 | -11.1 ± 5.7 | -16.4 ± 6.8 |
| σ_D − A_matched | 130.2 ± 80.2 | -17.0 ± 5.8 | -19.3 ± 7.0 |
| σ_D / A_matched | 2.816 ± 1.134 | 0.677 ± 0.108 | 0.593 ± 0.146 |
| √((1+ρ)/(1−ρ)) | 2.826 ± 1.145 | 1.079 ± 0.095 | 1.005 ± 0.214 |
| ρ REF7 channels | 0.757 ± 0.044 | -0.048 ± 0.097 | 0.469 ± 0.341 |
| ρ REF8 channels | 0.760 ± 0.043 | 0.079 ± 0.081 | 0.242 ± 0.130 |
| σ(tDiff)/2 REF7 | 94.5 ± 2.7 | 81.6 ± 4.5 | 52.4 ± 14.9 |
| σ(tDiff)/2 REF8 | 105.4 ± 9.6 | 66.6 ± 3.1 | 51.3 ± 4.0 |
| significance z (direct / matched) | 1.75 / 1.62 | -1.95 / -2.92 | -2.42 / -2.74 |

## Cross-check: two-fold inside triangle

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 220.3 ± 80.4 | 48.0 ± 3.2 | 45.7 ± 3.6 |
| σ(tDiff)/2, direct corr. (Method A) | 57.5 ± 2.3 | 42.9 ± 1.4 | 37.6 ± 1.7 |
| σ(tDiff)/2, matched corr. | 71.1 ± 2.8 | 52.3 ± 2.2 | 47.3 ± 2.9 |
| σ_R1 (REF7) | 220.6 ± 22.8 | 54.8 ± 2.8 | 48.8 ± 3.2 |
| σ_R2 (REF8) | 229.3 ± 31.6 | 43.9 ± 3.2 | 24.8 ± 5.6 |
| σ_L (DUT) | 236.8 ± 76.1 | 75.9 ± 3.9 | 64.8 ± 4.2 |
| σ_R (DUT channel) | 226.0 ± 73.1 | 87.6 ± 4.1 | 70.5 ± 5.1 |
| cov(tL,tR) [ps²] | 43471 ± 33891 | 1236 ± 488 | 122 ± 617 |
| ρ(tL,tR) | 0.812 ± 0.320 | 0.186 ± 0.068 | 0.027 ± 0.127 |
| σ_D − A_direct | 162.7 ± 80.3 | 5.1 ± 3.4 | 8.1 ± 3.8 |
| σ_D − A_matched | 149.2 ± 80.1 | -4.3 ± 3.7 | -1.6 ± 4.4 |
| σ_D / A_matched | 3.099 ± 1.125 | 0.918 ± 0.070 | 0.967 ± 0.095 |
| √((1+ρ)/(1−ρ)) | 3.107 ± 1.133 | 1.207 ± 0.084 | 1.027 ± 0.140 |
| ρ REF7 channels | 0.721 ± 0.055 | -0.233 ± 0.100 | 0.208 ± 0.375 |
| ρ REF8 channels | 0.728 ± 0.061 | -0.081 ± 0.087 | 0.104 ± 0.201 |
| σ(tDiff)/2 REF7 | 92.3 ± 2.8 | 80.5 ± 4.1 | 55.4 ± 11.2 |
| σ(tDiff)/2 REF8 | 105.0 ± 9.4 | 66.6 ± 3.2 | 52.3 ± 6.0 |
| significance z (direct / matched) | 2.03 / 1.86 | 1.51 / -1.16 | 2.13 / -0.35 |

## Cross-check: archived in-sample corrections

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 209.2 ± 82.7 | 31.4 ± 6.5 | 33.8 ± 6.9 |
| σ(tDiff)/2, direct corr. (Method A) | 67.3 ± 4.3 | 46.2 ± 1.9 | 41.9 ± 2.7 |
| σ(tDiff)/2, matched corr. | 71.7 ± 2.8 | 53.7 ± 2.2 | 47.7 ± 3.1 |
| σ_R1 (REF7) | 238.0 ± 21.9 | 71.2 ± 3.6 | 54.5 ± 4.6 |
| σ_R2 (REF8) | 243.4 ± 30.8 | 62.2 ± 3.6 | 51.0 ± 4.9 |
| σ_L (DUT) | 227.4 ± 81.0 | 70.3 ± 4.6 | 63.7 ± 5.4 |
| σ_R (DUT channel) | 214.9 ± 78.4 | 78.1 ± 4.7 | 69.7 ± 6.3 |
| cov(tL,tR) [ps²] | 38655 ± 33144 | -248 ± 479 | -104 ± 721 |
| ρ(tL,tR) | 0.791 ± 0.928 | -0.045 ± 0.094 | -0.023 ± 0.164 |
| σ_D − A_direct | 141.9 ± 82.9 | -14.7 ± 6.5 | -8.1 ± 7.2 |
| σ_D − A_matched | 137.4 ± 82.8 | -22.3 ± 6.6 | -13.9 ± 7.2 |
| σ_D / A_matched | 2.915 ± 1.159 | 0.585 ± 0.121 | 0.708 ± 0.150 |
| √((1+ρ)/(1−ρ)) | 2.927 ± 1.167 | 0.956 ± 0.089 | 0.977 ± 0.169 |
| ρ REF7 channels | 0.740 ± 0.044 | -0.068 ± 0.089 | 0.316 ± 0.315 |
| ρ REF8 channels | 0.751 ± 0.050 | 0.068 ± 0.074 | 0.212 ± 0.155 |
| σ(tDiff)/2 REF7 | 95.5 ± 2.9 | 83.2 ± 4.3 | 58.0 ± 13.1 |
| σ(tDiff)/2 REF8 | 105.7 ± 9.5 | 67.2 ± 2.9 | 51.0 ± 4.8 |
| significance z (direct / matched) | 1.71 / 1.66 | -2.26 / -3.38 | -1.11 / -1.93 |

## Outliers (triangle events, relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| R1L-R1R | 871 | 189.1 | 163.3 | 12 | 0 | 1 |
| R1L-D | 871 | 352.0 | 119.0 | 39 | 26 | 36 |
| R1R-D | 871 | 308.3 | 117.4 | 39 | 21 | 31 |
| R2L-R2R | 871 | 210.7 | 133.3 | 17 | 3 | 14 |
| R2L-D | 871 | 291.7 | 102.3 | 23 | 9 | 23 |
| R2R-D | 871 | 378.8 | 106.5 | 31 | 21 | 31 |
| D-R1 | 871 | 317.1 | 77.9 | 37 | 22 | 42 |
| D-R2 | 871 | 321.2 | 69.0 | 30 | 16 | 36 |
| R1-R2 | 871 | 349.5 | 91.2 | 58 | 37 | 61 |
| L-R1 | 871 | 328.0 | 98.9 | 36 | 23 | 36 |
| L-R2 | 871 | 334.6 | 95.1 | 28 | 16 | 29 |
| Rch-R1 | 871 | 322.1 | 110.5 | 39 | 22 | 35 |
| Rch-R2 | 871 | 323.5 | 96.7 | 31 | 17 | 32 |
| tDiff_matched | 871 | 143.4 | 104.8 | 9 | 0 | 6 |
| tDiff_direct | 871 | 123.5 | 93.2 | 3 | 0 | 5 |

Archived invalid-phase-bin events (legacy ~1.5 ns shift): {'triangle': 0, 'sample1': 0, 'sample2': 0}
Archived DUT correction mismatch between REF samples: {'rms': 8.04342489457153, 'sigma_eff': 7.900931067465535}

## Hardware flags

- REF7 and REF8 share TOFHIR ASIC [4]: common-mode noise biases sigma_R1, sigma_R2 low and sigma_D high
- DUT L and R are on the same ASIC [7]: ASIC common mode cancels in tL-tR
- All channels 0-255 are in one readout stream (likely a common board clock). Fully common terms cancel in every difference and cannot be measured.
