# Run 4281, th 10, DUT bar 10, REF8 + MCP

Events: 196 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 16683). DUT/REF corrections trained on the 16487 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 41.6 ± 19.2 | 26.7 ± 5.0 | 25.4 ± 6.5 |
| σ_R, REF tAve (triangle) | 134.3 ± 40.5 | 33.8 ± 4.9 | 29.0 ± 6.6 |
| σ_M, MCP (triangle) | 63.0 ± 10.6 | 43.9 ± 4.4 | 43.3 ± 5.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 46.9 ± 6.4 | 30.3 ± 2.2 | 29.3 ± 2.9 |
| σ(tDiff)/2 DUT, matched corr. | 45.4 ± 5.6 | 28.2 ± 1.7 | 25.7 ± 2.3 |
| σ_D − A_direct | -5.2 ± 20.0 | -3.6 ± 5.5 | -3.9 ± 7.3 |
| σ_D − A_matched | -3.8 ± 19.7 | -1.5 ± 5.2 | -0.3 ± 7.1 |
| σ_L (DUT) | 51.2 ± 20.3 | 31.1 ± 6.0 | 25.6 ± 7.8 |
| σ_R (DUT channel) | 70.5 ± 14.0 | 51.9 ± 5.0 | 46.3 ± 5.1 |
| ρ(tL,tR) DUT | -0.092 ± 1.133 | 0.146 ± 0.171 | 0.070 ± 0.328 |
| σ_L (REF) | 129.7 ± 34.2 | 53.8 ± 6.6 | 46.3 ± 8.5 |
| σ_R (REF channel) | 160.3 ± 47.9 | 45.9 ± 5.4 | 42.8 ± 8.1 |
| ρ(tL,tR) REF | 0.712 ± 0.240 | 0.209 ± 0.174 | 0.104 ± 0.324 |
| σ(tDiff)/2 REF | 56.8 ± 9.1 | 31.5 ± 2.5 | 29.9 ± 2.1 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 41.9 | 31.8 | 27.3 |
| σ_R, REF tAve (triangle) | 134.2 | 29.1 | 27.2 |
| σ_M, MCP (triangle) | 61.1 | 41.5 | 41.5 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 46.9 | 30.3 | 29.3 |
| σ(tDiff)/2 DUT, matched corr. | 45.4 | 28.2 | 25.7 |
| σ_D − A_direct | -4.9 | 1.5 | -2.0 |
| σ_D − A_matched | -3.5 | 3.5 | 1.6 |
| σ_L (DUT) | 52.0 | 32.9 | 24.7 |
| σ_R (DUT channel) | 70.3 | 51.7 | 49.2 |
| ρ(tL,tR) DUT | -0.083 | 0.167 | 0.164 |
| σ_L (REF) | 129.7 | 53.5 | 52.0 |
| σ_R (REF channel) | 160.1 | 44.0 | 45.1 |
| ρ(tL,tR) REF | 0.711 | 0.176 | 0.249 |
| σ(tDiff)/2 REF | 56.8 | 31.5 | 29.9 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 196 | 140.6 | 43.0 | 4 | 2 | 5 |
| D-M | 196 | 75.5 | 51.4 | 1 | 0 | 1 |
| R-M | 196 | 148.3 | 55.4 | 2 | 2 | 4 |
| L-M | 196 | 81.2 | 53.8 | 1 | 0 | 2 |
| Rch-M | 196 | 94.6 | 67.9 | 1 | 0 | 1 |
| rL-M | 196 | 144.2 | 69.4 | 2 | 1 | 4 |
| rR-M | 196 | 172.2 | 63.5 | 2 | 2 | 3 |
| tDiff_matched | 196 | 90.8 | 56.4 | 1 | 0 | 4 |
| tDiff_direct | 196 | 93.7 | 60.6 | 1 | 0 | 3 |
| REF_tDiff | 196 | 113.7 | 63.0 | 1 | 0 | 2 |
