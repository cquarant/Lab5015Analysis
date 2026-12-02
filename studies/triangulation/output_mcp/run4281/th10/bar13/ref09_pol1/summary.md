# Run 4281, th 10, DUT bar 13, REF9 + MCP

Events: 174 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 9912). DUT/REF corrections trained on the 9738 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | NaN | 36.1 ± 4.7 | 36.7 ± 6.2 |
| σ_R, REF tAve (triangle) | 7544.7 ± 4459.1 | 30.6 ± 4.4 | 32.2 ± 6.1 |
| σ_M, MCP (triangle) | 1051.0 ± 609.1 | 39.0 ± 4.2 | 40.9 ± 5.0 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 37.1 ± 5.6 | 28.5 ± 2.0 | 29.7 ± 2.0 |
| σ(tDiff)/2 DUT, matched corr. | 41.1 ± 6.4 | 27.2 ± 1.9 | 26.0 ± 2.4 |
| σ_D − A_direct | NaN | 7.6 ± 5.0 | 7.0 ± 6.3 |
| σ_D − A_matched | NaN | 8.8 ± 5.1 | 10.7 ± 6.7 |
| σ_L (DUT) | NaN | 46.4 ± 5.3 | 44.8 ± 7.1 |
| σ_R (DUT channel) | NaN | 50.3 ± 6.5 | 47.0 ± 8.4 |
| ρ(tL,tR) DUT | NaN | 0.367 ± 0.146 | 0.362 ± 0.269 |
| σ_L (REF) | 7526.8 ± 4439.3 | 41.5 ± 5.9 | 43.6 ± 8.9 |
| σ_R (REF channel) | 7562.9 ± 4469.1 | 44.0 ± 5.0 | 48.7 ± 6.0 |
| ρ(tL,tR) REF | 1.000 ± 0.315 | 0.207 ± 0.154 | 0.367 ± 0.199 |
| σ(tDiff)/2 REF | 46.7 ± 8.5 | 26.9 ± 1.9 | 26.1 ± 1.6 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | NaN | 30.3 | 31.5 |
| σ_R, REF tAve (triangle) | 7544.7 | 36.3 | 37.4 |
| σ_M, MCP (triangle) | 1050.9 | 37.8 | 38.5 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 37.1 | 28.5 | 29.7 |
| σ(tDiff)/2 DUT, matched corr. | 41.1 | 27.2 | 26.0 |
| σ_D − A_direct | NaN | 1.8 | 1.7 |
| σ_D − A_matched | NaN | 3.1 | 5.5 |
| σ_L (DUT) | NaN | 44.0 | 45.6 |
| σ_R (DUT channel) | NaN | 49.8 | 43.6 |
| ρ(tL,tR) DUT | NaN | 0.330 | 0.324 |
| σ_L (REF) | 7526.8 | 47.0 | 50.7 |
| σ_R (REF channel) | 7562.9 | 47.1 | 48.0 |
| ρ(tL,tR) REF | 1.000 | 0.346 | 0.443 |
| σ(tDiff)/2 REF | 46.7 | 26.9 | 26.1 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 174 | 7473.0 | 47.3 | 3 | 1 | 4 |
| D-M | 174 | 166.8 | 53.1 | 2 | 1 | 3 |
| R-M | 174 | 7617.6 | 49.6 | 2 | 1 | 2 |
| L-M | 174 | 173.9 | 60.6 | 2 | 2 | 3 |
| Rch-M | 174 | 169.6 | 63.6 | 1 | 1 | 3 |
| rL-M | 174 | 7599.8 | 56.9 | 2 | 2 | 2 |
| rR-M | 174 | 7635.6 | 58.8 | 1 | 1 | 3 |
| tDiff_matched | 174 | 82.1 | 54.5 | 1 | 0 | 2 |
| tDiff_direct | 174 | 74.2 | 57.0 | 1 | 0 | 1 |
| REF_tDiff | 174 | 93.3 | 53.9 | 1 | 0 | 4 |
