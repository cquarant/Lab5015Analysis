# Run 4281, th 10, DUT bar 12, REF9 + MCP

Events: 146 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 10738). DUT/REF corrections trained on the 10592 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | NaN | 31.1 ± 5.5 | 33.9 ± 7.4 |
| σ_R, REF tAve (triangle) | 57.8 ± 16.6 | 27.8 ± 4.8 | 24.9 ± 6.7 |
| σ_M, MCP (triangle) | 245.7 ± 131.0 | 42.6 ± 4.0 | 46.4 ± 5.2 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 35.9 ± 3.8 | 28.7 ± 2.1 | 27.1 ± 2.1 |
| σ(tDiff)/2 DUT, matched corr. | 33.8 ± 3.7 | 26.6 ± 2.4 | 27.2 ± 2.4 |
| σ_D − A_direct | NaN | 2.4 ± 5.9 | 6.8 ± 7.5 |
| σ_D − A_matched | NaN | 4.6 ± 5.8 | 6.7 ± 7.5 |
| σ_L (DUT) | NaN | 37.3 ± 7.0 | 31.6 ± 8.2 |
| σ_R (DUT channel) | 45.5 ± 15.4 | 47.2 ± 5.5 | 43.3 ± 6.5 |
| ρ(tL,tR) DUT | NaN | 0.227 ± 0.247 | -0.037 ± 0.379 |
| σ_L (REF) | 52.0 ± 7.0 | 32.5 ± 7.0 | 27.7 ± 10.5 |
| σ_R (REF channel) | 76.6 ± 21.4 | 47.4 ± 5.9 | 51.0 ± 5.5 |
| ρ(tL,tR) REF | 0.601 ± 0.293 | 0.219 ± 0.197 | 0.309 ± 0.290 |
| σ(tDiff)/2 REF | 30.8 ± 2.4 | 25.6 ± 2.0 | 25.0 ± 2.0 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | NaN | 31.3 | 29.6 |
| σ_R, REF tAve (triangle) | 57.4 | 27.7 | 29.9 |
| σ_M, MCP (triangle) | 245.9 | 42.7 | 43.9 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 35.9 | 28.7 | 27.1 |
| σ(tDiff)/2 DUT, matched corr. | 33.8 | 26.6 | 27.2 |
| σ_D − A_direct | NaN | 2.5 | 2.4 |
| σ_D − A_matched | NaN | 4.7 | 2.3 |
| σ_L (DUT) | NaN | 33.7 | 31.8 |
| σ_R (DUT channel) | 46.3 | 44.3 | 44.0 |
| ρ(tL,tR) DUT | NaN | 0.094 | -0.007 |
| σ_L (REF) | 52.0 | 36.5 | 34.1 |
| σ_R (REF channel) | 76.1 | 45.6 | 49.3 |
| ρ(tL,tR) REF | 0.595 | 0.237 | 0.326 |
| σ(tDiff)/2 REF | 30.8 | 25.6 | 25.0 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 146 | 56.2 | 41.8 | 0 | 0 | 1 |
| D-M | 146 | 245.4 | 52.8 | 1 | 1 | 2 |
| R-M | 146 | 252.4 | 50.9 | 1 | 1 | 1 |
| L-M | 146 | 245.5 | 56.7 | 1 | 1 | 1 |
| Rch-M | 146 | 249.9 | 63.6 | 1 | 1 | 2 |
| rL-M | 146 | 251.2 | 53.6 | 1 | 1 | 1 |
| rR-M | 146 | 257.4 | 63.7 | 1 | 1 | 1 |
| tDiff_matched | 146 | 67.7 | 53.1 | 0 | 0 | 2 |
| tDiff_direct | 146 | 71.8 | 57.5 | 0 | 0 | 1 |
| REF_tDiff | 146 | 61.5 | 51.2 | 0 | 0 | 0 |
