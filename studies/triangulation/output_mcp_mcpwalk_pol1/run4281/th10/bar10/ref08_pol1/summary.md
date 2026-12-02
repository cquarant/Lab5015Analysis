# Run 4281, th 10, DUT bar 10, REF8 + MCP

Events: 196 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 16683). DUT/REF corrections trained on the 16487 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 40.5 ± 18.4 | 28.9 ± 5.1 | 27.9 ± 6.9 |
| σ_R, REF tAve (triangle) | 134.6 ± 40.5 | 31.9 ± 5.2 | 26.6 ± 6.7 |
| σ_M, MCP (triangle) | 64.6 ± 11.1 | 48.2 ± 4.7 | 45.3 ± 5.4 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 46.9 ± 6.4 | 30.3 ± 2.2 | 29.3 ± 2.9 |
| σ(tDiff)/2 DUT, matched corr. | 45.4 ± 5.6 | 28.2 ± 1.7 | 25.7 ± 2.3 |
| σ_D − A_direct | -6.4 ± 19.5 | -1.4 ± 5.4 | -1.3 ± 7.6 |
| σ_D − A_matched | -4.9 ± 19.2 | 0.7 ± 5.2 | 2.3 ± 7.5 |
| σ_L (DUT) | 50.6 ± 19.8 | 26.4 ± 6.3 | 22.7 ± 9.0 |
| σ_R (DUT channel) | 69.6 ± 13.9 | 46.4 ± 5.0 | 43.1 ± 5.3 |
| ρ(tL,tR) DUT | -0.120 ± 0.839 | -0.137 ± 0.202 | -0.133 ± 0.637 |
| σ_L (REF) | 129.7 ± 34.1 | 50.0 ± 7.2 | 48.0 ± 7.9 |
| σ_R (REF channel) | 160.9 ± 48.1 | 44.3 ± 5.7 | 39.3 ± 8.5 |
| ρ(tL,tR) REF | 0.714 ± 0.239 | 0.111 ± 0.176 | 0.075 ± 0.282 |
| σ(tDiff)/2 REF | 56.8 ± 9.1 | 31.5 ± 2.5 | 29.9 ± 2.1 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 41.6 | 28.6 | 29.2 |
| σ_R, REF tAve (triangle) | 134.3 | 32.1 | 25.2 |
| σ_M, MCP (triangle) | 61.8 | 44.5 | 42.7 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 46.9 | 30.3 | 29.3 |
| σ(tDiff)/2 DUT, matched corr. | 45.4 | 28.2 | 25.7 |
| σ_D − A_direct | -5.3 | -1.6 | -0.1 |
| σ_D − A_matched | -3.9 | 0.4 | 3.5 |
| σ_L (DUT) | 51.8 | 29.3 | 26.5 |
| σ_R (DUT channel) | 70.0 | 48.4 | 46.4 |
| ρ(tL,tR) DUT | -0.092 | 0.007 | 0.090 |
| σ_L (REF) | 129.5 | 50.9 | 51.0 |
| σ_R (REF channel) | 160.5 | 42.7 | 42.4 |
| ρ(tL,tR) REF | 0.712 | 0.103 | 0.192 |
| σ(tDiff)/2 REF | 56.8 | 31.5 | 29.9 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 196 | 140.6 | 43.0 | 4 | 2 | 5 |
| D-M | 196 | 76.3 | 56.2 | 1 | 0 | 1 |
| R-M | 196 | 149.3 | 57.8 | 2 | 2 | 4 |
| L-M | 196 | 82.1 | 55.0 | 1 | 0 | 2 |
| Rch-M | 196 | 95.0 | 66.9 | 1 | 0 | 3 |
| rL-M | 196 | 144.9 | 69.5 | 2 | 1 | 4 |
| rR-M | 196 | 173.4 | 65.5 | 2 | 2 | 3 |
| tDiff_matched | 196 | 90.8 | 56.4 | 1 | 0 | 4 |
| tDiff_direct | 196 | 93.7 | 60.6 | 1 | 0 | 3 |
| REF_tDiff | 196 | 113.7 | 63.0 | 1 | 0 | 2 |
