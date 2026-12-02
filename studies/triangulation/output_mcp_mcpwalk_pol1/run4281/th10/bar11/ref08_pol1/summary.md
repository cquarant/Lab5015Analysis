# Run 4281, th 10, DUT bar 11, REF8 + MCP

Events: 273 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 15779). DUT/REF corrections trained on the 15506 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 105.9 ± 49.6 | 32.5 ± 2.8 | 33.4 ± 3.9 |
| σ_R, REF tAve (triangle) | 37.3 ± 3.4 | 28.6 ± 3.4 | 28.4 ± 5.3 |
| σ_M, MCP (triangle) | 34.7 ± 3.9 | 37.1 ± 3.0 | 37.9 ± 4.0 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 36.4 ± 3.8 | 26.6 ± 1.5 | 25.3 ± 2.1 |
| σ(tDiff)/2 DUT, matched corr. | 35.4 ± 3.2 | 26.2 ± 1.2 | 23.9 ± 1.9 |
| σ_D − A_direct | 69.5 ± 48.6 | 5.9 ± 3.0 | 8.1 ± 4.2 |
| σ_D − A_matched | 70.5 ± 48.7 | 6.3 ± 2.8 | 9.5 ± 4.1 |
| σ_L (DUT) | 118.2 ± 53.3 | 35.8 ± 4.2 | 33.7 ± 5.9 |
| σ_R (DUT channel) | 104.7 ± 37.6 | 38.6 ± 4.7 | 36.0 ± 7.6 |
| ρ(tL,tR) DUT | 0.804 ± 0.413 | 0.012 ± 0.172 | 0.065 ± 0.391 |
| σ_L (REF) | 53.8 ± 3.9 | 49.4 ± 3.5 | 49.1 ± 3.8 |
| σ_R (REF channel) | 56.5 ± 4.5 | 41.7 ± 4.1 | 38.5 ± 5.5 |
| ρ(tL,tR) REF | -0.084 ± 0.123 | 0.152 ± 0.136 | 0.073 ± 0.174 |
| σ(tDiff)/2 REF | 40.6 ± 3.5 | 29.8 ± 1.8 | 30.1 ± 1.8 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 106.2 | 31.5 | 32.0 |
| σ_R, REF tAve (triangle) | 36.5 | 29.7 | 29.9 |
| σ_M, MCP (triangle) | 35.0 | 35.5 | 35.8 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 36.4 | 26.6 | 25.3 |
| σ(tDiff)/2 DUT, matched corr. | 35.4 | 26.2 | 23.9 |
| σ_D − A_direct | 69.8 | 4.9 | 6.7 |
| σ_D − A_matched | 70.7 | 5.4 | 8.1 |
| σ_L (DUT) | 118.5 | 37.5 | 37.7 |
| σ_R (DUT channel) | 104.9 | 39.5 | 37.6 |
| ρ(tL,tR) DUT | 0.805 | 0.076 | 0.197 |
| σ_L (REF) | 53.0 | 50.1 | 50.7 |
| σ_R (REF channel) | 56.2 | 42.4 | 39.9 |
| ρ(tL,tR) REF | -0.106 | 0.178 | 0.133 |
| σ(tDiff)/2 REF | 40.6 | 29.8 | 30.1 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 273 | 112.3 | 43.3 | 1 | 1 | 1 |
| D-M | 273 | 111.4 | 49.3 | 1 | 1 | 1 |
| R-M | 273 | 51.0 | 46.9 | 0 | 0 | 0 |
| L-M | 273 | 123.2 | 51.6 | 1 | 1 | 1 |
| Rch-M | 273 | 110.3 | 53.6 | 1 | 1 | 2 |
| rL-M | 273 | 64.0 | 61.7 | 0 | 0 | 0 |
| rR-M | 273 | 66.3 | 55.8 | 0 | 0 | 0 |
| tDiff_matched | 273 | 70.9 | 52.4 | 0 | 0 | 3 |
| tDiff_direct | 273 | 72.7 | 53.2 | 0 | 0 | 3 |
| REF_tDiff | 273 | 81.2 | 59.6 | 0 | 0 | 4 |
