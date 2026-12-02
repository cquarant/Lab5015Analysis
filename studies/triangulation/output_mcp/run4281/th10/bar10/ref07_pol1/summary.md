# Run 4281, th 10, DUT bar 10, REF7 + MCP

Events: 195 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 16121). DUT/REF corrections trained on the 15926 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 36.3 ± 6.3 | 20.7 ± 6.3 | 17.3 ± 6.7 |
| σ_R, REF tAve (triangle) | 44.4 ± 5.0 | 37.9 ± 4.1 | 37.3 ± 4.6 |
| σ_M, MCP (triangle) | 44.1 ± 5.0 | 39.8 ± 3.8 | 40.1 ± 4.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 44.5 ± 5.3 | 29.0 ± 1.6 | 29.7 ± 2.4 |
| σ(tDiff)/2 DUT, matched corr. | 42.5 ± 5.1 | 27.2 ± 2.0 | 25.1 ± 2.3 |
| σ_D − A_direct | -8.2 ± 6.4 | -8.4 ± 6.7 | -12.3 ± 7.4 |
| σ_D − A_matched | -6.2 ± 6.2 | -6.5 ± 6.9 | -7.8 ± 7.2 |
| σ_L (DUT) | 49.4 ± 4.8 | 40.2 ± 4.9 | 35.5 ± 6.2 |
| σ_R (DUT channel) | 61.8 ± 10.7 | 36.7 ± 5.3 | 35.4 ± 7.3 |
| ρ(tL,tR) DUT | -0.160 ± 0.163 | 0.003 ± 0.257 | -0.003 ± 0.483 |
| σ_L (REF) | 62.1 ± 6.2 | 47.5 ± 6.3 | 52.3 ± 8.7 |
| σ_R (REF channel) | 54.8 ± 6.7 | 46.3 ± 6.1 | 45.6 ± 6.5 |
| ρ(tL,tR) REF | 0.152 ± 0.160 | 0.280 ± 0.154 | 0.370 ± 0.187 |
| σ(tDiff)/2 REF | 38.1 ± 5.1 | 28.1 ± 2.1 | 27.6 ± 2.5 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 36.1 | 24.4 | 15.3 |
| σ_R, REF tAve (triangle) | 44.6 | 35.6 | 38.2 |
| σ_M, MCP (triangle) | 43.2 | 36.9 | 39.0 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 44.5 | 29.0 | 29.7 |
| σ(tDiff)/2 DUT, matched corr. | 42.5 | 27.2 | 25.1 |
| σ_D − A_direct | -8.4 | -4.6 | -14.3 |
| σ_D − A_matched | -6.4 | -2.8 | -9.8 |
| σ_L (DUT) | 49.4 | 39.5 | 36.5 |
| σ_R (DUT channel) | 61.5 | 37.8 | 36.0 |
| ρ(tL,tR) DUT | -0.167 | 0.013 | 0.039 |
| σ_L (REF) | 61.9 | 50.9 | 52.9 |
| σ_R (REF channel) | 55.3 | 46.9 | 45.0 |
| ρ(tL,tR) REF | 0.157 | 0.339 | 0.373 |
| σ(tDiff)/2 REF | 38.1 | 28.1 | 27.6 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 195 | 57.4 | 43.2 | 0 | 0 | 3 |
| D-M | 195 | 57.1 | 44.9 | 0 | 0 | 2 |
| R-M | 195 | 62.6 | 55.0 | 0 | 0 | 0 |
| L-M | 195 | 66.2 | 56.5 | 0 | 0 | 0 |
| Rch-M | 195 | 75.9 | 54.2 | 1 | 0 | 2 |
| rL-M | 195 | 76.1 | 62.0 | 0 | 0 | 0 |
| rR-M | 195 | 70.3 | 61.1 | 0 | 0 | 1 |
| tDiff_matched | 195 | 85.0 | 54.3 | 0 | 0 | 4 |
| tDiff_direct | 195 | 89.0 | 58.1 | 1 | 0 | 4 |
| REF_tDiff | 195 | 76.3 | 56.3 | 1 | 0 | 1 |
