# Run 4281, th 10, DUT bar 10, REF7 + MCP

Events: 195 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 16121). DUT/REF corrections trained on the 15926 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 36.4 ± 6.0 | 17.7 ± 5.6 | 15.9 ± 6.3 |
| σ_R, REF tAve (triangle) | 44.4 ± 5.1 | 39.4 ± 4.4 | 37.9 ± 4.6 |
| σ_M, MCP (triangle) | 45.8 ± 5.4 | 40.3 ± 4.0 | 39.2 ± 4.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 44.5 ± 5.3 | 29.0 ± 1.6 | 29.7 ± 2.4 |
| σ(tDiff)/2 DUT, matched corr. | 42.5 ± 5.1 | 27.2 ± 2.0 | 25.1 ± 2.3 |
| σ_D − A_direct | -8.2 ± 6.4 | -11.4 ± 6.0 | -13.8 ± 6.9 |
| σ_D − A_matched | -6.2 ± 6.2 | -9.5 ± 6.0 | -9.3 ± 6.7 |
| σ_L (DUT) | 49.7 ± 5.0 | 41.7 ± 5.0 | 41.4 ± 6.9 |
| σ_R (DUT channel) | 61.6 ± 10.2 | 35.8 ± 5.3 | 37.0 ± 6.7 |
| ρ(tL,tR) DUT | -0.159 ± 0.163 | 0.023 ± 0.241 | 0.180 ± 0.411 |
| σ_L (REF) | 61.4 ± 6.4 | 48.6 ± 6.1 | 49.0 ± 7.5 |
| σ_R (REF channel) | 55.5 ± 6.7 | 47.0 ± 6.6 | 43.7 ± 6.4 |
| ρ(tL,tR) REF | 0.151 ± 0.161 | 0.307 ± 0.154 | 0.296 ± 0.184 |
| σ(tDiff)/2 REF | 38.1 ± 5.1 | 28.1 ± 2.1 | 27.6 ± 2.5 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 35.9 | 21.2 | 15.4 |
| σ_R, REF tAve (triangle) | 44.8 | 37.6 | 38.1 |
| σ_M, MCP (triangle) | 44.2 | 38.2 | 40.3 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 44.5 | 29.0 | 29.7 |
| σ(tDiff)/2 DUT, matched corr. | 42.5 | 27.2 | 25.1 |
| σ_D − A_direct | -8.6 | -7.9 | -14.3 |
| σ_D − A_matched | -6.6 | -6.0 | -9.7 |
| σ_L (DUT) | 50.1 | 40.8 | 36.8 |
| σ_R (DUT channel) | 60.7 | 38.8 | 33.7 |
| ρ(tL,tR) DUT | -0.171 | 0.068 | -0.017 |
| σ_L (REF) | 61.7 | 49.9 | 46.5 |
| σ_R (REF channel) | 55.8 | 44.0 | 45.2 |
| ρ(tL,tR) REF | 0.159 | 0.285 | 0.276 |
| σ(tDiff)/2 REF | 38.1 | 28.1 | 27.6 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 195 | 57.4 | 43.2 | 0 | 0 | 3 |
| D-M | 195 | 58.5 | 44.0 | 0 | 0 | 2 |
| R-M | 195 | 63.8 | 56.3 | 0 | 0 | 0 |
| L-M | 195 | 67.5 | 58.0 | 0 | 0 | 0 |
| Rch-M | 195 | 76.8 | 53.9 | 1 | 0 | 2 |
| rL-M | 195 | 76.6 | 63.1 | 0 | 0 | 0 |
| rR-M | 195 | 72.0 | 61.9 | 0 | 0 | 1 |
| tDiff_matched | 195 | 85.0 | 54.3 | 0 | 0 | 4 |
| tDiff_direct | 195 | 89.0 | 58.1 | 1 | 0 | 4 |
| REF_tDiff | 195 | 76.3 | 56.3 | 1 | 0 | 1 |
