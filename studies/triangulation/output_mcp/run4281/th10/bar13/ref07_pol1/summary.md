# Run 4281, th 10, DUT bar 13, REF7 + MCP

Events: 248 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 12459). DUT/REF corrections trained on the 12211 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 494.3 ± 198.0 | 35.1 ± 3.4 | 33.4 ± 3.8 |
| σ_R, REF tAve (triangle) | 5109.4 ± 2138.2 | 32.0 ± 3.2 | 30.4 ± 4.4 |
| σ_M, MCP (triangle) | NaN | 40.8 ± 3.2 | 41.3 ± 3.5 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 40.2 ± 3.1 | 30.4 ± 1.9 | 29.0 ± 2.4 |
| σ(tDiff)/2 DUT, matched corr. | 49.1 ± 6.8 | 29.3 ± 1.5 | 27.3 ± 1.6 |
| σ_D − A_direct | 454.2 ± 197.9 | 4.8 ± 3.9 | 4.4 ± 4.5 |
| σ_D − A_matched | 445.3 ± 197.3 | 5.9 ± 3.8 | 6.1 ± 4.3 |
| σ_L (DUT) | 502.7 ± 194.1 | 37.6 ± 4.8 | 39.2 ± 5.4 |
| σ_R (DUT channel) | 490.7 ± 198.5 | 49.7 ± 4.0 | 46.9 ± 4.4 |
| ρ(tL,tR) DUT | 0.981 ± 0.135 | 0.124 ± 0.123 | 0.202 ± 0.136 |
| σ_L (REF) | 5098.6 ± 2135.7 | 45.9 ± 4.4 | 40.6 ± 4.8 |
| σ_R (REF channel) | 5120.6 ± 2134.4 | 41.4 ± 4.8 | 38.9 ± 5.5 |
| ρ(tL,tR) REF | 1.000 ± 0.212 | 0.144 ± 0.149 | -0.004 ± 0.210 |
| σ(tDiff)/2 REF | 54.3 ± 8.6 | 28.6 ± 1.7 | 28.2 ± 1.6 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 494.6 | 35.0 | 36.1 |
| σ_R, REF tAve (triangle) | 5109.3 | 32.1 | 27.0 |
| σ_M, MCP (triangle) | NaN | 34.9 | 34.8 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 40.2 | 30.4 | 29.0 |
| σ(tDiff)/2 DUT, matched corr. | 49.1 | 29.3 | 27.3 |
| σ_D − A_direct | 454.4 | 4.7 | 7.1 |
| σ_D − A_matched | 445.5 | 5.8 | 8.8 |
| σ_L (DUT) | 503.0 | 43.4 | 41.0 |
| σ_R (DUT channel) | 491.0 | 53.1 | 50.7 |
| ρ(tL,tR) DUT | 0.981 | 0.278 | 0.303 |
| σ_L (REF) | 5098.6 | 46.4 | 40.6 |
| σ_R (REF channel) | 5120.6 | 43.6 | 41.2 |
| ρ(tL,tR) REF | 1.000 | 0.193 | 0.051 |
| σ(tDiff)/2 REF | 54.3 | 28.6 | 28.2 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 248 | 5133.2 | 47.5 | 5 | 3 | 6 |
| D-M | 248 | 187.9 | 53.9 | 3 | 1 | 5 |
| R-M | 248 | 5088.9 | 51.9 | 3 | 2 | 3 |
| L-M | 248 | 209.0 | 55.5 | 3 | 2 | 3 |
| Rch-M | 248 | 178.2 | 64.3 | 2 | 1 | 5 |
| rL-M | 248 | 5078.1 | 61.4 | 3 | 2 | 5 |
| rR-M | 248 | 5100.2 | 58.1 | 3 | 3 | 5 |
| tDiff_matched | 248 | 98.2 | 58.5 | 1 | 0 | 5 |
| tDiff_direct | 248 | 80.3 | 60.8 | 0 | 0 | 1 |
| REF_tDiff | 248 | 108.7 | 57.2 | 3 | 0 | 6 |
