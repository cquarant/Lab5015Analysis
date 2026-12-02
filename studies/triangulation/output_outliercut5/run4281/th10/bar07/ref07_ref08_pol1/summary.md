# Run 4281, th 10, DUT bar 7, REF7+REF8

Triangle events: 796. Training (disjoint): {7: 14227, 8: 16238}. Walk pol1, phase bins 10. Bootstrap 200 (retrain=True). Core window ±2.0σ.

## Nominal (disjoint training)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 34.8 ± 4.9 | 32.8 ± 4.2 | 27.8 ± 6.4 |
| σ(tDiff)/2, direct corr. (Method A) | 56.2 ± 1.8 | 45.0 ± 1.9 | 44.1 ± 3.0 |
| σ(tDiff)/2, matched corr. | 65.9 ± 2.1 | 50.7 ± 2.0 | 45.7 ± 4.3 |
| σ_R1 (REF7) | 73.6 ± 3.1 | 60.4 ± 2.7 | 54.1 ± 3.7 |
| σ_R2 (REF8) | 70.5 ± 3.6 | 52.4 ± 2.8 | 50.7 ± 3.7 |
| σ_L (DUT) | 68.1 ± 3.2 | 64.7 ± 3.9 | 59.6 ± 5.2 |
| σ_R (DUT channel) | 80.5 ± 4.0 | 70.9 ± 3.8 | 65.3 ± 6.9 |
| cov(tL,tR) [ps²] | -3131 ± 402 | -532 ± 409 | -268 ± 799 |
| ρ(tL,tR) | -0.571 ± 0.095 | -0.116 ± 0.097 | -0.069 ± 0.212 |
| σ_D − A_direct | -21.4 ± 5.0 | -12.2 ± 4.3 | -16.3 ± 6.9 |
| σ_D − A_matched | -31.1 ± 5.1 | -17.9 ± 4.4 | -18.0 ± 7.4 |
| σ_D / A_matched | 0.528 ± 0.074 | 0.647 ± 0.085 | 0.607 ± 0.155 |
| √((1+ρ)/(1−ρ)) | 0.522 ± 0.076 | 0.890 ± 0.087 | 0.933 ± 0.213 |
| ρ REF7 channels | -0.170 ± 0.047 | -0.087 ± 0.104 | 0.485 ± 0.158 |
| ρ REF8 channels | -0.103 ± 0.056 | -0.030 ± 0.095 | 0.206 ± 0.125 |
| σ(tDiff)/2 REF7 | 87.4 ± 2.6 | 74.6 ± 4.5 | 49.5 ± 7.2 |
| σ(tDiff)/2 REF8 | 78.1 ± 2.5 | 63.7 ± 3.1 | 51.6 ± 3.6 |
| significance z (direct / matched) | -4.23 / -6.06 | -2.81 / -4.07 | -2.35 / -2.41 |

## Cross-check: two-fold inside triangle

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 52.8 ± 2.5 | 47.3 ± 2.4 | 47.2 ± 3.5 |
| σ(tDiff)/2, direct corr. (Method A) | 53.5 ± 1.8 | 42.8 ± 1.5 | 37.3 ± 1.8 |
| σ(tDiff)/2, matched corr. | 66.5 ± 2.4 | 52.0 ± 2.4 | 45.7 ± 2.6 |
| σ_R1 (REF7) | 56.9 ± 2.9 | 46.9 ± 2.5 | 47.1 ± 3.8 |
| σ_R2 (REF8) | 54.4 ± 3.5 | 37.1 ± 2.7 | 22.9 ± 5.7 |
| σ_L (DUT) | 77.7 ± 2.9 | 69.1 ± 3.1 | 61.2 ± 5.0 |
| σ_R (DUT channel) | 91.6 ± 3.9 | 79.5 ± 3.9 | 72.3 ± 4.7 |
| cov(tL,tR) [ps²] | -1640 ± 358 | 131 ± 348 | 317 ± 558 |
| ρ(tL,tR) | -0.230 ± 0.050 | 0.024 ± 0.065 | 0.072 ± 0.120 |
| σ_D − A_direct | -0.7 ± 2.8 | 4.5 ± 2.6 | 9.9 ± 3.9 |
| σ_D − A_matched | -13.7 ± 3.0 | -4.8 ± 2.8 | 1.5 ± 4.2 |
| σ_D / A_matched | 0.794 ± 0.042 | 0.909 ± 0.052 | 1.033 ± 0.094 |
| √((1+ρ)/(1−ρ)) | 0.791 ± 0.042 | 1.024 ± 0.067 | 1.074 ± 0.133 |
| ρ REF7 channels | -0.390 ± 0.047 | -0.237 ± 0.113 | 0.030 ± 0.206 |
| ρ REF8 channels | -0.334 ± 0.066 | -0.148 ± 0.104 | 0.091 ± 0.188 |
| σ(tDiff)/2 REF7 | 85.9 ± 2.4 | 72.4 ± 4.0 | 60.0 ± 7.3 |
| σ(tDiff)/2 REF8 | 76.9 ± 2.6 | 61.9 ± 3.0 | 52.0 ± 5.0 |
| significance z (direct / matched) | -0.23 / -4.55 | 1.70 / -1.72 | 2.54 / 0.36 |

## Cross-check: archived in-sample corrections

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D (triangle, no tL−tR) | 35.6 ± 4.8 | 32.1 ± 4.9 | 30.0 ± 7.2 |
| σ(tDiff)/2, direct corr. (Method A) | 60.4 ± 3.2 | 43.9 ± 1.7 | 41.6 ± 2.6 |
| σ(tDiff)/2, matched corr. | 65.9 ± 2.2 | 52.2 ± 2.1 | 46.4 ± 3.6 |
| σ_R1 (REF7) | 73.5 ± 3.0 | 62.0 ± 2.9 | 57.1 ± 4.3 |
| σ_R2 (REF8) | 70.7 ± 3.8 | 53.3 ± 3.1 | 48.3 ± 4.9 |
| σ_L (DUT) | 69.1 ± 3.3 | 63.7 ± 4.1 | 62.6 ± 4.9 |
| σ_R (DUT channel) | 81.0 ± 4.4 | 73.0 ± 4.2 | 68.2 ± 6.7 |
| cov(tL,tR) [ps²] | -3017 ± 400 | -759 ± 438 | -28 ± 772 |
| ρ(tL,tR) | -0.539 ± 0.091 | -0.163 ± 0.108 | -0.007 ± 0.188 |
| σ_D − A_direct | -24.8 ± 5.3 | -11.8 ± 5.1 | -11.6 ± 7.8 |
| σ_D − A_matched | -30.3 ± 4.9 | -20.1 ± 5.2 | -16.4 ± 8.1 |
| σ_D / A_matched | 0.541 ± 0.072 | 0.615 ± 0.099 | 0.646 ± 0.164 |
| √((1+ρ)/(1−ρ)) | 0.547 ± 0.071 | 0.848 ± 0.094 | 0.993 ± 0.190 |
| ρ REF7 channels | -0.180 ± 0.046 | -0.089 ± 0.117 | 0.456 ± 0.179 |
| ρ REF8 channels | -0.097 ± 0.057 | -0.035 ± 0.092 | 0.204 ± 0.157 |
| σ(tDiff)/2 REF7 | 88.2 ± 2.5 | 75.8 ± 4.9 | 50.7 ± 8.4 |
| σ(tDiff)/2 REF8 | 77.9 ± 2.4 | 63.8 ± 3.1 | 51.7 ± 5.0 |
| significance z (direct / matched) | -4.64 / -6.13 | -2.30 / -3.85 | -1.48 / -2.04 |

## Outliers (triangle events, relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| R1L-R1R | 796 | 174.8 | 149.1 | 3 | 0 | 0 |
| R1L-D | 796 | 119.7 | 108.7 | 1 | 0 | 0 |
| R1R-D | 796 | 119.3 | 104.0 | 2 | 0 | 2 |
| R2L-R2R | 796 | 156.2 | 127.3 | 2 | 0 | 1 |
| R2L-D | 796 | 107.3 | 93.7 | 0 | 0 | 1 |
| R2R-D | 796 | 114.2 | 95.5 | 1 | 0 | 2 |
| D-R1 | 796 | 81.4 | 68.7 | 0 | 0 | 1 |
| D-R2 | 796 | 78.6 | 61.8 | 0 | 0 | 3 |
| R1-R2 | 796 | 101.9 | 80.0 | 0 | 0 | 4 |
| L-R1 | 796 | 100.3 | 86.8 | 0 | 0 | 1 |
| L-R2 | 796 | 98.0 | 85.1 | 0 | 0 | 0 |
| Rch-R1 | 796 | 109.1 | 95.8 | 1 | 0 | 1 |
| Rch-R2 | 796 | 107.0 | 85.2 | 2 | 0 | 4 |
| tDiff_matched | 796 | 131.8 | 101.4 | 2 | 0 | 2 |
| tDiff_direct | 796 | 112.4 | 90.0 | 0 | 0 | 0 |

Archived invalid-phase-bin events (legacy ~1.5 ns shift): {'triangle': 0, 'sample1': 0, 'sample2': 0}
Archived DUT correction mismatch between REF samples: {'rms': 7.953970111420808, 'sigma_eff': 7.76156973435252}

## Hardware flags

- REF7 and REF8 share TOFHIR ASIC [4]: common-mode noise biases sigma_R1, sigma_R2 low and sigma_D high
- DUT L and R are on the same ASIC [7]: ASIC common mode cancels in tL-tR
- All channels 0-255 are in one readout stream (likely a common board clock). Fully common terms cancel in every difference and cannot be measured.
