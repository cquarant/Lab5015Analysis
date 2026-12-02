# Run 4281, th 10, DUT bar 13, REF5 + MCP

Events: 114 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 6607). DUT/REF corrections trained on the 6493 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 103.8 ± 39.8 | 29.2 ± 6.6 | 28.7 ± 8.1 |
| σ_R, REF tAve (triangle) | 112.6 ± 51.8 | 32.5 ± 6.1 | 32.8 ± 8.5 |
| σ_M, MCP (triangle) | 28.7 ± 10.2 | 39.0 ± 5.8 | 37.6 ± 7.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 44.1 ± 4.4 | 31.7 ± 3.1 | 29.6 ± 3.2 |
| σ(tDiff)/2 DUT, matched corr. | 64.5 ± 15.4 | 29.5 ± 3.1 | 26.8 ± 4.6 |
| σ_D − A_direct | 59.6 ± 37.8 | -2.4 ± 6.7 | -0.9 ± 8.4 |
| σ_D − A_matched | 39.3 ± 26.2 | -0.3 ± 7.0 | 1.9 ± 9.0 |
| σ_L (DUT) | 155.5 ± 57.7 | 46.7 ± 6.3 | 40.5 ± 8.5 |
| σ_R (DUT channel) | 75.4 ± 17.5 | 35.2 ± 7.8 | 37.2 ± 7.0 |
| ρ(tL,tR) DUT | 0.564 ± 0.320 | -0.018 ± 0.316 | 0.054 ± 0.680 |
| σ_L (REF) | 146.1 ± 63.3 | 38.3 ± 7.4 | 26.6 ± 9.6 |
| σ_R (REF channel) | 100.5 ± 30.5 | 52.3 ± 5.4 | 53.8 ± 6.8 |
| ρ(tL,tR) REF | 0.657 ± 0.404 | -0.150 ± 0.210 | -0.286 ± 0.423 |
| σ(tDiff)/2 REF | 55.1 ± 9.2 | 34.6 ± 2.8 | 33.2 ± 3.5 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 103.1 | 24.5 | 25.5 |
| σ_R, REF tAve (triangle) | 113.3 | 36.2 | 35.3 |
| σ_M, MCP (triangle) | 26.8 | 39.3 | 39.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 44.1 | 31.7 | 29.6 |
| σ(tDiff)/2 DUT, matched corr. | 64.5 | 29.5 | 26.8 |
| σ_D − A_direct | 58.9 | -7.2 | -4.1 |
| σ_D − A_matched | 38.6 | -5.0 | -1.2 |
| σ_L (DUT) | 154.9 | 46.7 | 36.1 |
| σ_R (DUT channel) | 74.6 | 33.4 | 35.4 |
| ρ(tL,tR) DUT | 0.559 | -0.059 | -0.121 |
| σ_L (REF) | 146.7 | 43.5 | 30.9 |
| σ_R (REF channel) | 101.1 | 52.1 | 52.3 |
| ρ(tL,tR) REF | 0.660 | -0.043 | -0.226 |
| σ(tDiff)/2 REF | 55.1 | 34.6 | 33.2 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 114 | 153.1 | 43.7 | 2 | 1 | 4 |
| D-M | 114 | 107.7 | 48.7 | 1 | 0 | 3 |
| R-M | 114 | 116.2 | 50.7 | 1 | 1 | 1 |
| L-M | 114 | 158.1 | 60.8 | 1 | 1 | 3 |
| Rch-M | 114 | 80.7 | 52.5 | 0 | 0 | 2 |
| rL-M | 114 | 148.9 | 54.6 | 1 | 1 | 1 |
| rR-M | 114 | 104.5 | 65.2 | 1 | 0 | 1 |
| tDiff_matched | 114 | 129.0 | 59.0 | 2 | 0 | 4 |
| tDiff_direct | 114 | 88.3 | 63.4 | 0 | 0 | 1 |
| REF_tDiff | 114 | 110.2 | 69.3 | 1 | 0 | 3 |
