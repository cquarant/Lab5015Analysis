# Run 4281, th 10, DUT bar 7, REF8+REF9

Triangle events: 745. Training (disjoint): {8: 16306, 9: 15250}. Walk pol1, phase bins 10. Bootstrap 200 (retrain=True). Core window ±2.0σ.

## Nominal (disjoint training)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 40.8 ± 3.1 | 39.6 ± 2.9 | 36.6 ± 3.9 |
| σ(tDiff)/2, direct corr. (Method A) | 50.7 ± 1.9 | 41.8 ± 1.8 | 36.4 ± 2.3 |
| σ(tDiff)/2, matched corr. | 59.6 ± 2.2 | 45.9 ± 2.1 | 40.6 ± 3.1 |
| σ_R1 (REF8) | 56.2 ± 2.5 | 45.2 ± 2.6 | 43.1 ± 3.3 |
| σ_R2 (REF9) | 53.4 ± 3.3 | 42.1 ± 3.0 | 39.8 ± 3.6 |
| σ_L (DUT) | 66.7 ± 3.3 | 61.2 ± 3.0 | 60.5 ± 3.7 |
| σ_R (DUT channel) | 77.3 ± 3.6 | 69.8 ± 3.2 | 63.1 ± 4.3 |
| cov(tL,tR) [ps²] | -1884 ± 317 | 106 ± 334 | 522 ± 526 |
| ρ(tL,tR) | -0.365 ± 0.068 | 0.025 ± 0.080 | 0.137 ± 0.127 |
| σ_D − A_direct | -9.9 ± 3.4 | -2.1 ± 3.3 | 0.2 ± 4.4 |
| σ_D − A_matched | -18.8 ± 3.4 | -6.2 ± 3.3 | -4.0 ± 4.6 |
| σ_D / A_matched | 0.685 ± 0.052 | 0.865 ± 0.069 | 0.901 ± 0.120 |
| √((1+ρ)/(1−ρ)) | 0.682 ± 0.053 | 1.025 ± 0.082 | 1.147 ± 0.173 |
| ρ REF8 channels | -0.314 ± 0.052 | -0.259 ± 0.102 | -0.005 ± 0.196 |
| ρ REF9 channels | -0.292 ± 0.063 | -0.147 ± 0.084 | 0.092 ± 0.165 |
| σ(tDiff)/2 REF8 | 77.7 ± 2.5 | 63.7 ± 3.1 | 54.0 ± 5.2 |
| σ(tDiff)/2 REF9 | 71.9 ± 2.4 | 58.1 ± 2.3 | 48.7 ± 4.3 |
| significance z (direct / matched) | -2.92 / -5.59 | -0.65 / -1.90 | 0.06 / -0.86 |

## Cross-check: two-fold inside triangle

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 49.7 ± 2.5 | 43.8 ± 2.3 | 42.8 ± 3.6 |
| σ(tDiff)/2, direct corr. (Method A) | 48.4 ± 1.8 | 40.6 ± 1.7 | 36.8 ± 1.7 |
| σ(tDiff)/2, matched corr. | 59.3 ± 2.0 | 47.6 ± 2.2 | 40.1 ± 1.9 |
| σ_R1 (REF8) | 48.8 ± 2.3 | 42.9 ± 2.5 | 44.3 ± 3.5 |
| σ_R2 (REF9) | 43.1 ± 3.0 | 31.9 ± 2.9 | 22.5 ± 5.3 |
| σ_L (DUT) | 72.0 ± 2.9 | 66.0 ± 3.2 | 64.4 ± 4.1 |
| σ_R (DUT channel) | 82.3 ± 3.2 | 73.4 ± 2.6 | 70.2 ± 3.0 |
| cov(tL,tR) [ps²] | -1044 ± 301 | 353 ± 346 | 1329 ± 391 |
| ρ(tL,tR) | -0.176 ± 0.053 | 0.073 ± 0.072 | 0.294 ± 0.073 |
| σ_D − A_direct | 1.2 ± 3.0 | 3.2 ± 2.7 | 5.9 ± 3.9 |
| σ_D − A_matched | -9.6 ± 2.8 | -3.8 ± 2.9 | 2.7 ± 4.0 |
| σ_D / A_matched | 0.838 ± 0.045 | 0.920 ± 0.061 | 1.067 ± 0.099 |
| √((1+ρ)/(1−ρ)) | 0.837 ± 0.046 | 1.076 ± 0.078 | 1.353 ± 0.105 |
| ρ REF8 channels | -0.440 ± 0.042 | -0.317 ± 0.098 | -0.046 ± 0.198 |
| ρ REF9 channels | -0.475 ± 0.059 | -0.382 ± 0.098 | -0.291 ± 0.167 |
| σ(tDiff)/2 REF8 | 78.0 ± 2.5 | 64.6 ± 2.8 | 55.4 ± 5.3 |
| σ(tDiff)/2 REF9 | 72.0 ± 2.2 | 59.3 ± 2.5 | 53.7 ± 3.2 |
| significance z (direct / matched) | 0.42 / -3.38 | 1.18 / -1.29 | 1.50 / 0.68 |

## Cross-check: archived in-sample corrections

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 43.1 ± 2.7 | 36.9 ± 3.6 | 34.8 ± 3.0 |
| σ(tDiff)/2, direct corr. (Method A) | 52.0 ± 1.7 | 42.1 ± 2.1 | 37.2 ± 2.4 |
| σ(tDiff)/2, matched corr. | 60.3 ± 2.0 | 47.7 ± 2.0 | 41.9 ± 2.1 |
| σ_R1 (REF8) | 55.7 ± 2.3 | 48.2 ± 2.8 | 46.8 ± 2.3 |
| σ_R2 (REF9) | 50.9 ± 2.9 | 41.3 ± 2.9 | 35.7 ± 2.7 |
| σ_L (DUT) | 69.3 ± 3.4 | 62.0 ± 3.4 | 62.0 ± 3.7 |
| σ_R (DUT channel) | 78.0 ± 3.3 | 66.4 ± 3.2 | 64.2 ± 3.4 |
| cov(tL,tR) [ps²] | -1827 ± 317 | -417 ± 371 | 472 ± 430 |
| ρ(tL,tR) | -0.338 ± 0.062 | -0.101 ± 0.095 | 0.119 ± 0.105 |
| σ_D − A_direct | -9.0 ± 3.1 | -5.3 ± 4.0 | -2.4 ± 3.8 |
| σ_D − A_matched | -17.2 ± 3.2 | -10.8 ± 3.9 | -7.1 ± 3.6 |
| σ_D / A_matched | 0.715 ± 0.048 | 0.773 ± 0.080 | 0.830 ± 0.085 |
| √((1+ρ)/(1−ρ)) | 0.703 ± 0.050 | 0.903 ± 0.088 | 1.127 ± 0.125 |
| ρ REF8 channels | -0.334 ± 0.043 | -0.184 ± 0.102 | -0.082 ± 0.191 |
| ρ REF9 channels | -0.336 ± 0.058 | -0.134 ± 0.078 | 0.057 ± 0.164 |
| σ(tDiff)/2 REF8 | 78.8 ± 2.6 | 64.5 ± 3.2 | 56.0 ± 5.5 |
| σ(tDiff)/2 REF9 | 72.0 ± 2.3 | 58.8 ± 2.2 | 49.1 ± 4.4 |
| significance z (direct / matched) | -2.85 / -5.42 | -1.33 / -2.78 | -0.64 / -1.98 |

## Outliers (triangle events, relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| R1L-R1R | 745 | 155.4 | 127.4 | 2 | 0 | 0 |
| R1L-D | 745 | 102.3 | 87.6 | 0 | 0 | 0 |
| R1R-D | 745 | 106.1 | 91.5 | 0 | 0 | 0 |
| R2L-R2R | 745 | 143.9 | 116.1 | 1 | 0 | 0 |
| R2L-D | 745 | 94.0 | 87.0 | 0 | 0 | 0 |
| R2R-D | 745 | 102.7 | 85.7 | 0 | 0 | 0 |
| D-R1 | 745 | 69.4 | 60.1 | 0 | 0 | 1 |
| D-R2 | 745 | 67.2 | 57.9 | 0 | 0 | 2 |
| R1-R2 | 745 | 77.5 | 61.8 | 0 | 0 | 3 |
| L-R1 | 745 | 84.7 | 73.6 | 0 | 0 | 2 |
| L-R2 | 745 | 88.0 | 76.8 | 0 | 0 | 0 |
| Rch-R1 | 745 | 97.8 | 86.8 | 0 | 0 | 1 |
| Rch-R2 | 745 | 91.6 | 77.7 | 0 | 0 | 1 |
| tDiff_matched | 745 | 119.2 | 91.7 | 0 | 0 | 1 |
| tDiff_direct | 745 | 101.4 | 83.6 | 0 | 0 | 1 |

Archived invalid-phase-bin events (legacy ~1.5 ns shift): {'triangle': 0, 'sample1': 0, 'sample2': 0}
Archived DUT correction mismatch between REF samples: {'rms': 9.478116625818902, 'sigma_eff': 7.076207793566937}

## Hardware flags

- REF8 and REF9 share TOFHIR ASIC [4]: common-mode noise biases sigma_R1, sigma_R2 low and sigma_D high
- DUT L and R are on the same ASIC [7]: ASIC common mode cancels in tL-tR
- All channels 0-255 are in one readout stream (likely a common board clock). Fully common terms cancel in every difference and cannot be measured.
