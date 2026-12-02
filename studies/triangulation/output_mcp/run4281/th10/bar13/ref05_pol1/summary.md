# Run 4281, th 10, DUT bar 13, REF5 + MCP

Events: 114 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 6607). DUT/REF corrections trained on the 6493 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 103.6 ± 39.6 | 27.8 ± 6.7 | 26.9 ± 7.8 |
| σ_R, REF tAve (triangle) | 112.8 ± 51.6 | 33.7 ± 5.8 | 34.2 ± 7.8 |
| σ_M, MCP (triangle) | 27.6 ± 10.5 | 42.0 ± 5.8 | 43.1 ± 7.2 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 44.1 ± 4.4 | 31.7 ± 3.1 | 29.6 ± 3.2 |
| σ(tDiff)/2 DUT, matched corr. | 64.5 ± 15.4 | 29.5 ± 3.1 | 26.8 ± 4.6 |
| σ_D − A_direct | 59.5 ± 37.5 | -3.9 ± 6.8 | -2.7 ± 8.0 |
| σ_D − A_matched | 39.1 ± 25.9 | -1.7 ± 7.2 | 0.2 ± 8.6 |
| σ_L (DUT) | 154.3 ± 57.8 | 41.5 ± 6.7 | 30.2 ± 9.3 |
| σ_R (DUT channel) | 77.4 ± 17.1 | 40.9 ± 7.2 | 37.4 ± 7.5 |
| ρ(tL,tR) DUT | 0.551 ± 0.312 | -0.024 ± 0.376 | -0.244 ± 2.714 |
| σ_L (REF) | 145.2 ± 63.4 | 36.7 ± 7.0 | 30.2 ± 9.0 |
| σ_R (REF channel) | 102.1 ± 30.2 | 52.9 ± 5.4 | 54.0 ± 6.3 |
| ρ(tL,tR) REF | 0.653 ± 0.397 | -0.169 ± 0.184 | -0.180 ± 0.317 |
| σ(tDiff)/2 REF | 55.1 ± 9.2 | 34.6 ± 2.8 | 33.2 ± 3.5 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 102.8 | 24.5 | 23.9 |
| σ_R, REF tAve (triangle) | 113.5 | 36.2 | 36.5 |
| σ_M, MCP (triangle) | 23.5 | 39.8 | 38.3 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 44.1 | 31.7 | 29.6 |
| σ(tDiff)/2 DUT, matched corr. | 64.5 | 29.5 | 26.8 |
| σ_D − A_direct | 58.7 | -7.2 | -5.7 |
| σ_D − A_matched | 38.3 | -5.0 | -2.9 |
| σ_L (DUT) | 154.0 | 35.5 | 33.1 |
| σ_R (DUT channel) | 75.8 | 39.1 | 38.5 |
| ρ(tL,tR) DUT | 0.549 | -0.250 | -0.113 |
| σ_L (REF) | 146.3 | 46.2 | 38.3 |
| σ_R (REF channel) | 102.2 | 51.2 | 52.1 |
| ρ(tL,tR) REF | 0.659 | -0.008 | -0.062 |
| σ(tDiff)/2 REF | 55.1 | 34.6 | 33.2 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 114 | 153.1 | 43.7 | 2 | 1 | 4 |
| D-M | 114 | 107.2 | 50.4 | 1 | 0 | 3 |
| R-M | 114 | 116.1 | 53.9 | 1 | 1 | 1 |
| L-M | 114 | 156.7 | 59.1 | 1 | 1 | 3 |
| Rch-M | 114 | 82.2 | 58.6 | 0 | 0 | 2 |
| rL-M | 114 | 147.8 | 55.8 | 1 | 1 | 1 |
| rR-M | 114 | 105.8 | 67.6 | 1 | 0 | 1 |
| tDiff_matched | 114 | 129.0 | 59.0 | 2 | 0 | 4 |
| tDiff_direct | 114 | 88.3 | 63.4 | 0 | 0 | 1 |
| REF_tDiff | 114 | 110.2 | 69.3 | 1 | 0 | 3 |
