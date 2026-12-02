# Run 4281, th 10, DUT bar 11, REF9 + MCP

Events: 177 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 13403). DUT/REF corrections trained on the 13226 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | NaN | 35.4 ± 3.7 | 38.0 ± 6.0 |
| σ_R, REF tAve (triangle) | 191.6 ± 92.6 | 31.2 ± 4.9 | 34.2 ± 6.3 |
| σ_M, MCP (triangle) | 140.5 ± 60.0 | 42.8 ± 4.3 | 40.7 ± 6.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 56.6 ± 8.9 | 29.1 ± 2.7 | 27.5 ± 2.8 |
| σ(tDiff)/2 DUT, matched corr. | 54.8 ± 9.0 | 29.2 ± 2.7 | 27.3 ± 2.7 |
| σ_D − A_direct | NaN | 6.3 ± 4.7 | 10.5 ± 6.9 |
| σ_D − A_matched | NaN | 6.1 ± 4.6 | 10.7 ± 7.0 |
| σ_L (DUT) | NaN | 40.4 ± 6.0 | 32.7 ± 8.7 |
| σ_R (DUT channel) | NaN | 59.1 ± 6.7 | 60.8 ± 8.0 |
| ρ(tL,tR) DUT | NaN | 0.357 ± 0.195 | 0.447 ± 0.379 |
| σ_L (REF) | 184.1 ± 88.8 | 38.0 ± 6.1 | 39.0 ± 9.5 |
| σ_R (REF channel) | 216.1 ± 83.7 | 50.9 ± 6.3 | 47.1 ± 8.5 |
| ρ(tL,tR) REF | 0.833 ± 0.469 | 0.132 ± 0.187 | 0.084 ± 0.441 |
| σ(tDiff)/2 REF | 59.8 ± 9.2 | 29.7 ± 2.2 | 29.3 ± 3.1 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | NaN | 36.5 | 37.6 |
| σ_R, REF tAve (triangle) | 191.5 | 29.8 | 34.7 |
| σ_M, MCP (triangle) | 139.5 | 41.5 | 37.9 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 56.6 | 29.1 | 27.5 |
| σ(tDiff)/2 DUT, matched corr. | 54.8 | 29.2 | 27.3 |
| σ_D − A_direct | NaN | 7.5 | 10.1 |
| σ_D − A_matched | NaN | 7.3 | 10.3 |
| σ_L (DUT) | NaN | 38.0 | 31.2 |
| σ_R (DUT channel) | NaN | 57.2 | 61.9 |
| ρ(tL,tR) DUT | NaN | 0.298 | 0.471 |
| σ_L (REF) | 184.3 | 40.6 | 42.4 |
| σ_R (REF channel) | 215.7 | 51.8 | 46.6 |
| ρ(tL,tR) REF | 0.832 | 0.192 | 0.138 |
| σ(tDiff)/2 REF | 59.8 | 29.7 | 29.3 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 177 | 162.8 | 47.2 | 2 | 1 | 3 |
| D-M | 177 | 97.7 | 55.5 | 1 | 0 | 1 |
| R-M | 177 | 237.6 | 53.0 | 2 | 1 | 2 |
| L-M | 177 | 81.8 | 58.9 | 1 | 0 | 1 |
| Rch-M | 177 | 135.6 | 72.9 | 1 | 1 | 1 |
| rL-M | 177 | 231.6 | 57.2 | 1 | 1 | 2 |
| rR-M | 177 | 257.7 | 66.5 | 3 | 1 | 5 |
| tDiff_matched | 177 | 109.5 | 58.4 | 1 | 0 | 4 |
| tDiff_direct | 177 | 113.3 | 58.2 | 1 | 0 | 6 |
| REF_tDiff | 177 | 119.7 | 59.4 | 3 | 0 | 7 |
