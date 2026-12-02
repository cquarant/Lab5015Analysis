# Run 4281, th 10, DUT bar 11, REF9 + MCP

Events: 177 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 13403). DUT/REF corrections trained on the 13226 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | NaN | 34.3 ± 4.0 | 38.6 ± 5.6 |
| σ_R, REF tAve (triangle) | 191.6 ± 93.1 | 32.4 ± 4.6 | 33.5 ± 5.9 |
| σ_M, MCP (triangle) | 141.1 ± 61.1 | 45.4 ± 4.4 | 42.7 ± 5.6 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 56.6 ± 8.9 | 29.1 ± 2.7 | 27.5 ± 2.8 |
| σ(tDiff)/2 DUT, matched corr. | 54.8 ± 9.0 | 29.2 ± 2.7 | 27.3 ± 2.7 |
| σ_D − A_direct | NaN | 5.2 ± 4.8 | 11.1 ± 6.6 |
| σ_D − A_matched | NaN | 5.1 ± 4.6 | 11.3 ± 6.6 |
| σ_L (DUT) | NaN | 34.0 ± 6.0 | 34.7 ± 8.1 |
| σ_R (DUT channel) | NaN | 55.7 ± 7.0 | 59.9 ± 9.4 |
| ρ(tL,tR) DUT | NaN | 0.224 ± 0.188 | 0.434 ± 0.367 |
| σ_L (REF) | 183.9 ± 89.3 | 40.2 ± 6.1 | 35.9 ± 8.4 |
| σ_R (REF channel) | 216.2 ± 84.0 | 52.1 ± 6.2 | 53.6 ± 8.0 |
| ρ(tL,tR) REF | 0.833 ± 0.478 | 0.192 ± 0.204 | 0.191 ± 0.376 |
| σ(tDiff)/2 REF | 59.8 ± 9.2 | 29.7 ± 2.2 | 29.3 ± 3.1 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | NaN | 36.5 | 38.8 |
| σ_R, REF tAve (triangle) | 191.5 | 29.9 | 33.4 |
| σ_M, MCP (triangle) | 139.9 | 42.7 | 41.3 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 56.6 | 29.1 | 27.5 |
| σ(tDiff)/2 DUT, matched corr. | 54.8 | 29.2 | 27.3 |
| σ_D − A_direct | NaN | 7.4 | 11.3 |
| σ_D − A_matched | NaN | 7.2 | 11.5 |
| σ_L (DUT) | NaN | 37.3 | 35.8 |
| σ_R (DUT channel) | NaN | 54.3 | 53.9 |
| ρ(tL,tR) DUT | NaN | 0.229 | 0.312 |
| σ_L (REF) | 184.4 | 37.8 | 40.3 |
| σ_R (REF channel) | 215.7 | 48.9 | 49.0 |
| ρ(tL,tR) REF | 0.832 | 0.079 | 0.151 |
| σ(tDiff)/2 REF | 59.8 | 29.7 | 29.3 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 177 | 162.8 | 47.2 | 2 | 1 | 3 |
| D-M | 177 | 98.6 | 56.9 | 1 | 0 | 1 |
| R-M | 177 | 237.9 | 55.8 | 2 | 1 | 2 |
| L-M | 177 | 83.5 | 56.7 | 1 | 0 | 1 |
| Rch-M | 177 | 136.0 | 71.9 | 1 | 1 | 1 |
| rL-M | 177 | 231.8 | 60.6 | 1 | 1 | 2 |
| rR-M | 177 | 258.2 | 69.1 | 3 | 1 | 4 |
| tDiff_matched | 177 | 109.5 | 58.4 | 1 | 0 | 4 |
| tDiff_direct | 177 | 113.3 | 58.2 | 1 | 0 | 6 |
| REF_tDiff | 177 | 119.7 | 59.4 | 3 | 0 | 7 |
