# Run 4281, th 10, DUT bar 13, REF7 + MCP

Events: 248 with a good, in-time MCP pulse (DUT-REF sample 12459). DUT/REF corrections trained on the 12211 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 497.3 ± 195.0 | 35.3 ± 3.2 | 34.8 ± 3.8 |
| σ_R, REF tAve (triangle) | 5109.1 ± 2137.9 | 31.8 ± 3.2 | 28.7 ± 4.1 |
| σ_M, MCP (triangle) | NaN | 39.9 ± 3.5 | 40.0 ± 3.8 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 43.6 ± 4.8 | 30.1 ± 2.0 | 29.2 ± 1.9 |
| σ(tDiff)/2 DUT, matched corr. | 49.1 ± 6.8 | 29.3 ± 1.5 | 27.3 ± 1.6 |
| σ_D − A_direct | 453.7 ± 194.8 | 5.2 ± 3.8 | 5.6 ± 4.5 |
| σ_D − A_matched | 448.2 ± 194.3 | 6.1 ± 3.6 | 7.5 ± 4.3 |
| σ_L (DUT) | 505.4 ± 191.3 | 41.1 ± 5.2 | 42.4 ± 5.2 |
| σ_R (DUT channel) | 494.0 ± 195.5 | 54.9 ± 3.9 | 49.5 ± 4.0 |
| ρ(tL,tR) DUT | 0.981 ± 0.129 | 0.283 ± 0.122 | 0.298 ± 0.124 |
| σ_L (REF) | 5098.4 ± 2135.3 | 49.1 ± 4.2 | 44.6 ± 4.6 |
| σ_R (REF channel) | 5120.3 ± 2134.2 | 43.8 ± 4.5 | 39.4 ± 5.2 |
| ρ(tL,tR) REF | 1.000 ± 0.209 | 0.246 ± 0.138 | 0.102 ± 0.196 |
| σ(tDiff)/2 REF | 54.3 ± 8.6 | 28.6 ± 1.7 | 28.2 ± 1.6 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 497.5 | 34.4 | 36.2 |
| σ_R, REF tAve (triangle) | 5109.1 | 32.8 | 26.9 |
| σ_M, MCP (triangle) | NaN | 32.2 | 34.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 43.6 | 30.1 | 29.2 |
| σ(tDiff)/2 DUT, matched corr. | 49.1 | 29.3 | 27.3 |
| σ_D − A_direct | 453.9 | 4.3 | 7.0 |
| σ_D − A_matched | 448.4 | 5.2 | 8.9 |
| σ_L (DUT) | 505.7 | 43.9 | 44.4 |
| σ_R (DUT channel) | 494.1 | 52.0 | 50.0 |
| ρ(tL,tR) DUT | 0.981 | 0.265 | 0.334 |
| σ_L (REF) | 5098.4 | 45.6 | 40.9 |
| σ_R (REF channel) | 5120.3 | 44.4 | 38.7 |
| ρ(tL,tR) REF | 1.000 | 0.192 | -0.002 |
| σ(tDiff)/2 REF | 54.3 | 28.6 | 28.2 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 248 | 5133.2 | 47.5 | 5 | 3 | 6 |
| D-M | 248 | 187.5 | 53.3 | 3 | 1 | 5 |
| R-M | 248 | 5088.3 | 51.1 | 3 | 2 | 3 |
| L-M | 248 | 208.1 | 57.3 | 3 | 2 | 3 |
| Rch-M | 248 | 178.4 | 67.9 | 2 | 1 | 5 |
| rL-M | 248 | 5077.5 | 63.3 | 3 | 2 | 5 |
| rR-M | 248 | 5099.6 | 59.2 | 3 | 3 | 5 |
| tDiff_matched | 248 | 98.2 | 58.5 | 1 | 0 | 5 |
| tDiff_direct | 248 | 87.2 | 60.2 | 1 | 0 | 3 |
| REF_tDiff | 248 | 108.7 | 57.2 | 3 | 0 | 6 |
