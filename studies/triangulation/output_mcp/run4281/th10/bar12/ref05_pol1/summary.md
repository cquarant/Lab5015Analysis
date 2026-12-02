# Run 4281, th 10, DUT bar 12, REF5 + MCP

Events: 140 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 6911). DUT/REF corrections trained on the 6771 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 35.5 ± 5.9 | 21.5 ± 6.4 | 27.4 ± 7.2 |
| σ_R, REF tAve (triangle) | 113.0 ± 39.9 | 34.3 ± 5.5 | 22.4 ± 6.9 |
| σ_M, MCP (triangle) | 42.1 ± 6.1 | 39.3 ± 4.4 | 40.6 ± 6.0 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 50.2 ± 7.6 | 27.5 ± 2.7 | 26.1 ± 3.1 |
| σ(tDiff)/2 DUT, matched corr. | 50.3 ± 7.6 | 27.3 ± 2.5 | 25.7 ± 3.2 |
| σ_D − A_direct | -14.7 ± 8.8 | -6.0 ± 6.9 | 1.2 ± 7.7 |
| σ_D − A_matched | -14.8 ± 8.8 | -5.8 ± 6.6 | 1.7 ± 7.6 |
| σ_L (DUT) | 57.6 ± 7.8 | 48.8 ± 6.0 | 47.7 ± 7.9 |
| σ_R (DUT channel) | 65.3 ± 9.4 | 47.6 ± 6.8 | 49.5 ± 8.5 |
| ρ(tL,tR) DUT | -0.338 ± 0.193 | 0.357 ± 0.148 | 0.441 ± 0.194 |
| σ_L (REF) | 134.7 ± 52.6 | 50.2 ± 5.0 | 47.0 ± 6.6 |
| σ_R (REF channel) | 117.4 ± 34.3 | 43.6 ± 6.3 | 37.2 ± 8.6 |
| ρ(tL,tR) REF | 0.604 ± 0.280 | 0.313 ± 0.143 | 0.386 ± 0.203 |
| σ(tDiff)/2 REF | 56.6 ± 9.8 | 27.6 ± 1.7 | 23.7 ± 2.2 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 33.5 | 24.6 | 25.1 |
| σ_R, REF tAve (triangle) | 113.6 | 32.1 | 24.9 |
| σ_M, MCP (triangle) | 42.7 | 38.9 | 39.4 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 50.2 | 27.5 | 26.1 |
| σ(tDiff)/2 DUT, matched corr. | 50.3 | 27.3 | 25.7 |
| σ_D − A_direct | -16.7 | -2.9 | -1.0 |
| σ_D − A_matched | -16.8 | -2.7 | -0.6 |
| σ_L (DUT) | 56.6 | 48.2 | 47.5 |
| σ_R (DUT channel) | 64.0 | 44.9 | 45.1 |
| ρ(tL,tR) DUT | -0.389 | 0.312 | 0.383 |
| σ_L (REF) | 134.8 | 43.7 | 45.7 |
| σ_R (REF channel) | 118.5 | 42.3 | 40.4 |
| ρ(tL,tR) REF | 0.607 | 0.174 | 0.400 |
| σ(tDiff)/2 REF | 56.6 | 27.6 | 23.7 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 140 | 118.4 | 40.4 | 2 | 1 | 3 |
| D-M | 140 | 55.1 | 44.8 | 0 | 0 | 0 |
| R-M | 140 | 120.5 | 52.2 | 2 | 1 | 2 |
| L-M | 140 | 71.4 | 62.7 | 0 | 0 | 0 |
| Rch-M | 140 | 77.7 | 61.7 | 0 | 0 | 2 |
| rL-M | 140 | 141.1 | 63.8 | 1 | 1 | 2 |
| rR-M | 140 | 124.7 | 58.7 | 2 | 1 | 2 |
| tDiff_matched | 140 | 100.6 | 54.6 | 1 | 0 | 4 |
| tDiff_direct | 140 | 100.4 | 55.0 | 2 | 0 | 4 |
| REF_tDiff | 140 | 113.2 | 55.3 | 2 | 0 | 5 |
