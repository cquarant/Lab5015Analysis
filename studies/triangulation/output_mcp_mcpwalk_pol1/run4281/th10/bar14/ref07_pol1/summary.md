# Run 4281, th 10, DUT bar 14, REF7 + MCP

Events: 200 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 11041). DUT/REF corrections trained on the 10841 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 51.2 ± 8.7 | 32.7 ± 4.1 | 29.2 ± 5.0 |
| σ_R, REF tAve (triangle) | 124.0 ± 59.6 | 34.5 ± 4.1 | 34.1 ± 4.6 |
| σ_M, MCP (triangle) | 39.6 ± 6.1 | 36.3 ± 4.0 | 37.4 ± 4.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 36.7 ± 2.7 | 31.0 ± 1.8 | 29.9 ± 2.9 |
| σ(tDiff)/2 DUT, matched corr. | 36.6 ± 3.0 | 31.1 ± 1.8 | 28.0 ± 1.9 |
| σ_D − A_direct | 14.6 ± 8.8 | 1.7 ± 4.1 | -0.6 ± 5.6 |
| σ_D − A_matched | 14.6 ± 8.9 | 1.6 ± 4.2 | 1.2 ± 5.4 |
| σ_L (DUT) | 66.4 ± 9.7 | 45.8 ± 5.7 | 39.3 ± 8.0 |
| σ_R (DUT channel) | 59.3 ± 7.1 | 43.1 ± 4.8 | 35.5 ± 5.6 |
| ρ(tL,tR) DUT | 0.327 ± 0.165 | 0.022 ± 0.172 | -0.116 ± 0.342 |
| σ_L (REF) | 132.9 ± 57.0 | 47.1 ± 4.6 | 48.4 ± 6.0 |
| σ_R (REF channel) | 128.9 ± 51.2 | 44.7 ± 4.4 | 45.6 ± 5.0 |
| ρ(tL,tR) REF | 0.795 ± 0.460 | 0.287 ± 0.175 | 0.096 ± 0.309 |
| σ(tDiff)/2 REF | 41.9 ± 5.5 | 27.4 ± 2.8 | 31.6 ± 5.3 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 50.5 | 33.0 | 28.6 |
| σ_R, REF tAve (triangle) | 124.3 | 34.2 | 34.6 |
| σ_M, MCP (triangle) | 38.0 | 34.8 | 36.2 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 36.7 | 31.0 | 29.9 |
| σ(tDiff)/2 DUT, matched corr. | 36.6 | 31.1 | 28.0 |
| σ_D − A_direct | 13.9 | 2.0 | -1.2 |
| σ_D − A_matched | 13.9 | 1.9 | 0.7 |
| σ_L (DUT) | 65.2 | 41.7 | 38.3 |
| σ_R (DUT channel) | 59.5 | 45.5 | 40.9 |
| ρ(tL,tR) DUT | 0.313 | -0.015 | 0.003 |
| σ_L (REF) | 133.1 | 45.4 | 44.6 |
| σ_R (REF channel) | 129.2 | 43.4 | 42.8 |
| ρ(tL,tR) REF | 0.796 | 0.237 | -0.048 |
| σ(tDiff)/2 REF | 41.9 | 27.4 | 31.6 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 200 | 134.2 | 47.5 | 1 | 1 | 3 |
| D-M | 200 | 64.8 | 48.9 | 0 | 0 | 1 |
| R-M | 200 | 130.2 | 50.1 | 1 | 1 | 1 |
| L-M | 200 | 77.4 | 58.4 | 1 | 0 | 1 |
| Rch-M | 200 | 71.3 | 56.4 | 0 | 0 | 2 |
| rL-M | 200 | 138.7 | 59.5 | 1 | 1 | 2 |
| rR-M | 200 | 134.8 | 57.6 | 1 | 1 | 3 |
| tDiff_matched | 200 | 73.2 | 62.2 | 0 | 0 | 1 |
| tDiff_direct | 200 | 73.4 | 62.0 | 0 | 0 | 1 |
| REF_tDiff | 200 | 83.8 | 54.8 | 1 | 0 | 3 |
