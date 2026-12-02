# Run 4281, th 10, DUT bar 7, REF7+REF9

Triangle events: 435. Training (disjoint): {7: 14663, 9: 15618}. Walk pol1, phase bins 10. Bootstrap 500 (retrain=True). Core window ±2.0σ.

## Nominal (disjoint training)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 167.5 ± 67.1 | 48.2 ± 3.8 | 45.0 ± 4.4 |
| σ(tDiff)/2, direct corr. (Method A) | 51.8 ± 3.2 | 43.6 ± 2.4 | 41.4 ± 2.1 |
| σ(tDiff)/2, matched corr. | 68.6 ± 2.7 | 61.6 ± 3.4 | 64.5 ± 4.1 |
| σ_R1 (REF7) | 368.9 ± 93.9 | 56.8 ± 4.7 | 45.6 ± 5.0 |
| σ_R2 (REF9) | 277.5 ± 109.8 | 35.1 ± 5.8 | 24.1 ± 7.2 |
| σ_L (DUT) | 183.5 ± 66.9 | 79.6 ± 4.5 | 72.0 ± 5.5 |
| σ_R (DUT channel) | 178.4 ± 62.7 | 94.8 ± 4.8 | 92.4 ± 4.9 |
| cov(tL,tR) [ps²] | 23336 ± 29580 | 73 ± 759 | -1468 ± 973 |
| ρ(tL,tR) | 0.713 ± 1.612 | 0.010 ± 0.103 | -0.221 ± 0.153 |
| σ_D − A_direct | 115.7 ± 66.7 | 4.6 ± 4.3 | 3.6 ± 4.8 |
| σ_D − A_matched | 98.9 ± 66.9 | -13.4 ± 4.9 | -19.5 ± 5.8 |
| σ_D / A_matched | 2.441 ± 0.979 | 0.782 ± 0.074 | 0.697 ± 0.080 |
| √((1+ρ)/(1−ρ)) | 2.443 ± 0.967 | 1.010 ± 0.104 | 0.799 ± 0.133 |
| ρ REF7 channels | 0.885 ± 0.066 | -0.166 ± 0.134 | 0.037 ± 0.270 |
| ρ REF9 channels | 0.712 ± 0.340 | -0.287 ± 0.128 | -0.199 ± 0.288 |
| σ(tDiff)/2 REF7 | 95.3 ± 4.2 | 79.9 ± 5.8 | 66.9 ± 9.4 |
| σ(tDiff)/2 REF9 | 118.0 ± 8.6 | 84.0 ± 5.6 | 72.2 ± 10.1 |
| significance z (direct / matched) | 1.73 / 1.48 | 1.07 / -2.73 | 0.75 / -3.37 |

## Cross-check: two-fold inside triangle

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 171.1 ± 68.5 | 53.8 ± 3.7 | 51.3 ± 4.3 |
| σ(tDiff)/2, direct corr. (Method A) | 52.2 ± 3.2 | 43.8 ± 2.1 | 42.5 ± 1.8 |
| σ(tDiff)/2, matched corr. | 69.6 ± 2.8 | 62.3 ± 2.9 | 61.9 ± 4.2 |
| σ_R1 (REF7) | 369.6 ± 93.6 | 54.3 ± 3.9 | 44.0 ± 4.6 |
| σ_R2 (REF9) | 276.6 ± 111.0 | 30.5 ± 5.2 | 22.1 ± 6.4 |
| σ_L (DUT) | 186.9 ± 69.6 | 77.1 ± 4.3 | 74.3 ± 4.5 |
| σ_R (DUT channel) | 182.5 ± 67.0 | 99.2 ± 5.2 | 94.4 ± 5.4 |
| cov(tL,tR) [ps²] | 24445 ± 30738 | 131 ± 702 | -453 ± 981 |
| ρ(tL,tR) | 0.717 ± 1.552 | 0.017 ± 0.091 | -0.065 ± 0.145 |
| σ_D − A_direct | 118.9 ± 68.6 | 10.0 ± 4.2 | 8.8 ± 4.7 |
| σ_D − A_matched | 101.6 ± 68.5 | -8.5 ± 4.5 | -10.6 ± 6.0 |
| σ_D / A_matched | 2.460 ± 0.991 | 0.864 ± 0.071 | 0.828 ± 0.087 |
| √((1+ρ)/(1−ρ)) | 2.461 ± 0.990 | 1.017 ± 0.096 | 0.937 ± 0.130 |
| ρ REF7 channels | 0.886 ± 0.070 | -0.199 ± 0.133 | -0.077 ± 0.286 |
| ρ REF9 channels | 0.712 ± 0.381 | -0.364 ± 0.133 | -0.317 ± 0.267 |
| σ(tDiff)/2 REF7 | 94.6 ± 4.0 | 80.7 ± 5.0 | 66.3 ± 8.6 |
| σ(tDiff)/2 REF9 | 117.5 ± 8.7 | 82.9 ± 5.2 | 75.3 ± 9.3 |
| significance z (direct / matched) | 1.73 / 1.48 | 2.39 / -1.88 | 1.87 / -1.78 |

## Cross-check: archived in-sample corrections

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 168.2 ± 66.0 | 49.0 ± 4.4 | 44.0 ± 5.4 |
| σ(tDiff)/2, direct corr. (Method A) | 65.8 ± 7.8 | 52.5 ± 2.3 | 52.1 ± 2.1 |
| σ(tDiff)/2, matched corr. | 68.7 ± 2.7 | 61.2 ± 3.2 | 64.1 ± 3.8 |
| σ_R1 (REF7) | 369.4 ± 93.1 | 60.4 ± 4.8 | 50.2 ± 4.8 |
| σ_R2 (REF9) | 277.7 ± 109.7 | 32.8 ± 6.4 | 14.8 ± 7.3 |
| σ_L (DUT) | 183.9 ± 66.9 | 79.4 ± 4.7 | 73.9 ± 6.2 |
| σ_R (DUT channel) | 179.6 ± 63.5 | 95.3 ± 5.0 | 90.4 ± 4.9 |
| cov(tL,tR) [ps²] | 23595 ± 29793 | 193 ± 736 | -1415 ± 923 |
| ρ(tL,tR) | 0.714 ± 1.109 | 0.026 ± 0.100 | -0.212 ± 0.145 |
| σ_D − A_direct | 102.4 ± 66.7 | -3.5 ± 4.8 | -8.1 ± 5.7 |
| σ_D − A_matched | 99.5 ± 65.6 | -12.2 ± 5.2 | -20.1 ± 6.4 |
| σ_D / A_matched | 2.447 ± 0.957 | 0.800 ± 0.080 | 0.686 ± 0.093 |
| √((1+ρ)/(1−ρ)) | 2.450 ± 0.956 | 1.026 ± 0.101 | 0.806 ± 0.128 |
| ρ REF7 channels | 0.884 ± 0.073 | -0.116 ± 0.125 | 0.050 ± 0.229 |
| ρ REF9 channels | 0.714 ± 0.361 | -0.308 ± 0.117 | -0.176 ± 0.265 |
| σ(tDiff)/2 REF7 | 95.9 ± 4.1 | 80.2 ± 5.2 | 67.2 ± 7.4 |
| σ(tDiff)/2 REF9 | 117.7 ± 8.3 | 84.5 ± 5.0 | 73.9 ± 9.0 |
| significance z (direct / matched) | 1.54 / 1.52 | -0.73 / -2.37 | -1.40 / -3.15 |

## Outliers (triangle events, relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| R1L-R1R | 435 | 190.5 | 159.8 | 7 | 0 | 0 |
| R1L-D | 435 | 441.6 | 108.5 | 25 | 19 | 24 |
| R1R-D | 435 | 389.1 | 121.6 | 24 | 18 | 23 |
| R2L-R2R | 435 | 235.9 | 168.0 | 13 | 6 | 8 |
| R2L-D | 435 | 313.7 | 110.9 | 9 | 4 | 9 |
| R2R-D | 435 | 373.5 | 119.7 | 20 | 13 | 19 |
| D-R1 | 435 | 405.1 | 74.5 | 24 | 18 | 25 |
| D-R2 | 435 | 324.1 | 59.6 | 16 | 6 | 23 |
| R1-R2 | 435 | 461.6 | 66.8 | 22 | 13 | 29 |
| L-R1 | 435 | 410.7 | 99.6 | 24 | 19 | 24 |
| L-R2 | 435 | 334.2 | 85.0 | 16 | 7 | 18 |
| Rch-R1 | 435 | 411.1 | 112.6 | 24 | 17 | 24 |
| Rch-R2 | 435 | 328.3 | 98.7 | 18 | 6 | 18 |
| tDiff_matched | 435 | 137.2 | 123.2 | 1 | 0 | 0 |
| tDiff_direct | 435 | 103.5 | 87.2 | 1 | 0 | 1 |

Archived invalid-phase-bin events (legacy ~1.5 ns shift): {'triangle': 0, 'sample1': 0, 'sample2': 0}
Archived DUT correction mismatch between REF samples: {'rms': 8.37700466344314, 'sigma_eff': 8.037747893629898}

## Hardware flags

- REF7 and REF9 share TOFHIR ASIC [4]: common-mode noise biases sigma_R1, sigma_R2 low and sigma_D high
- DUT L and R are on the same ASIC [7]: ASIC common mode cancels in tL-tR
- All channels 0-255 are in one readout stream (likely a common board clock). Fully common terms cancel in every difference and cannot be measured.
