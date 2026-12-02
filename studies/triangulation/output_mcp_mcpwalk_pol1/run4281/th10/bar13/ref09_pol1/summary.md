# Run 4281, th 10, DUT bar 13, REF9 + MCP

Events: 174 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 9912). DUT/REF corrections trained on the 9738 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | NaN | 35.1 ± 5.0 | 35.7 ± 5.9 |
| σ_R, REF tAve (triangle) | 7545.0 ± 4459.4 | 31.8 ± 4.7 | 33.4 ± 6.2 |
| σ_M, MCP (triangle) | 1053.2 ± 609.8 | 41.2 ± 4.3 | 40.9 ± 4.7 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 37.1 ± 5.6 | 28.5 ± 2.0 | 29.7 ± 2.0 |
| σ(tDiff)/2 DUT, matched corr. | 41.1 ± 6.4 | 27.2 ± 1.9 | 26.0 ± 2.4 |
| σ_D − A_direct | NaN | 6.6 ± 5.3 | 6.0 ± 6.0 |
| σ_D − A_matched | NaN | 7.8 ± 5.3 | 9.7 ± 6.4 |
| σ_L (DUT) | NaN | 45.0 ± 5.7 | 44.4 ± 7.0 |
| σ_R (DUT channel) | NaN | 50.2 ± 6.6 | 49.2 ± 9.8 |
| ρ(tL,tR) DUT | NaN | 0.349 ± 0.157 | 0.388 ± 0.277 |
| σ_L (REF) | 7527.0 ± 4439.8 | 40.8 ± 7.4 | 39.8 ± 9.5 |
| σ_R (REF channel) | 7563.2 ± 4469.2 | 43.2 ± 5.3 | 49.8 ± 6.2 |
| ρ(tL,tR) REF | 1.000 ± 0.325 | 0.179 ± 0.199 | 0.339 ± 0.279 |
| σ(tDiff)/2 REF | 46.7 ± 8.5 | 26.9 ± 1.9 | 26.1 ± 1.6 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | NaN | 26.4 | 29.4 |
| σ_R, REF tAve (triangle) | 7544.6 | 39.3 | 39.0 |
| σ_M, MCP (triangle) | 1049.9 | 42.0 | 42.0 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 37.1 | 28.5 | 29.7 |
| σ(tDiff)/2 DUT, matched corr. | 41.1 | 27.2 | 26.0 |
| σ_D − A_direct | NaN | -2.1 | -0.3 |
| σ_D − A_matched | NaN | -0.8 | 3.5 |
| σ_L (DUT) | NaN | 38.0 | 43.8 |
| σ_R (DUT channel) | NaN | 46.4 | 40.7 |
| ρ(tL,tR) DUT | NaN | 0.178 | 0.246 |
| σ_L (REF) | 7526.6 | 43.4 | 48.7 |
| σ_R (REF channel) | 7562.8 | 48.7 | 49.2 |
| ρ(tL,tR) REF | 1.000 | 0.320 | 0.433 |
| σ(tDiff)/2 REF | 46.7 | 26.9 | 26.1 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 174 | 7473.0 | 47.3 | 3 | 1 | 4 |
| D-M | 174 | 167.8 | 54.1 | 2 | 1 | 3 |
| R-M | 174 | 7618.2 | 52.1 | 2 | 1 | 2 |
| L-M | 174 | 174.5 | 61.0 | 2 | 2 | 3 |
| Rch-M | 174 | 171.1 | 65.0 | 1 | 1 | 3 |
| rL-M | 174 | 7600.4 | 58.0 | 2 | 2 | 2 |
| rR-M | 174 | 7636.2 | 59.7 | 1 | 1 | 3 |
| tDiff_matched | 174 | 82.1 | 54.5 | 1 | 0 | 2 |
| tDiff_direct | 174 | 74.2 | 57.0 | 1 | 0 | 1 |
| REF_tDiff | 174 | 93.3 | 53.9 | 1 | 0 | 4 |
