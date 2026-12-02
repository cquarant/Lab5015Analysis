# Run 4281, th 10, DUT bar 12, REF5 + MCP

Events: 140 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 6911). DUT/REF corrections trained on the 6771 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 35.9 ± 4.9 | 25.5 ± 6.4 | 29.1 ± 7.1 |
| σ_R, REF tAve (triangle) | 112.8 ± 39.7 | 31.4 ± 5.5 | 20.2 ± 7.7 |
| σ_M, MCP (triangle) | 43.7 ± 6.2 | 40.5 ± 4.7 | 39.7 ± 6.2 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 50.2 ± 7.6 | 27.5 ± 2.7 | 26.1 ± 3.1 |
| σ(tDiff)/2 DUT, matched corr. | 50.3 ± 7.6 | 27.3 ± 2.5 | 25.7 ± 3.2 |
| σ_D − A_direct | -14.3 ± 8.3 | -2.0 ± 7.0 | 2.9 ± 7.4 |
| σ_D − A_matched | -14.5 ± 8.3 | -1.8 ± 6.7 | 3.3 ± 7.3 |
| σ_L (DUT) | 60.3 ± 7.2 | 51.7 ± 6.1 | 51.0 ± 7.7 |
| σ_R (DUT channel) | 63.2 ± 9.4 | 42.4 ± 7.1 | 44.7 ± 9.1 |
| ρ(tL,tR) DUT | -0.327 ± 0.174 | 0.339 ± 0.161 | 0.430 ± 0.259 |
| σ_L (REF) | 134.9 ± 52.6 | 49.3 ± 5.4 | 52.1 ± 7.7 |
| σ_R (REF channel) | 117.0 ± 33.6 | 36.4 ± 7.2 | 28.6 ± 10.0 |
| ρ(tL,tR) REF | 0.604 ± 0.275 | 0.196 ± 0.198 | 0.432 ± 0.299 |
| σ(tDiff)/2 REF | 56.6 ± 9.8 | 27.6 ± 1.7 | 23.7 ± 2.2 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 34.6 | 22.2 | 24.6 |
| σ_R, REF tAve (triangle) | 113.2 | 33.8 | 25.5 |
| σ_M, MCP (triangle) | 43.7 | 39.3 | 39.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 50.2 | 27.5 | 26.1 |
| σ(tDiff)/2 DUT, matched corr. | 50.3 | 27.3 | 25.7 |
| σ_D − A_direct | -15.6 | -5.4 | -1.6 |
| σ_D − A_matched | -15.7 | -5.2 | -1.2 |
| σ_L (DUT) | 59.6 | 50.7 | 50.8 |
| σ_R (DUT channel) | 62.5 | 45.5 | 42.1 |
| ρ(tL,tR) DUT | -0.359 | 0.359 | 0.399 |
| σ_L (REF) | 134.9 | 47.2 | 50.3 |
| σ_R (REF channel) | 117.8 | 40.0 | 34.9 |
| ρ(tL,tR) REF | 0.605 | 0.206 | 0.430 |
| σ(tDiff)/2 REF | 56.6 | 27.6 | 23.7 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 140 | 118.4 | 40.4 | 2 | 1 | 3 |
| D-M | 140 | 56.5 | 47.8 | 0 | 0 | 1 |
| R-M | 140 | 121.0 | 51.2 | 2 | 1 | 2 |
| L-M | 140 | 74.5 | 65.7 | 0 | 0 | 0 |
| Rch-M | 140 | 76.8 | 58.6 | 0 | 0 | 2 |
| rL-M | 140 | 141.8 | 63.8 | 1 | 1 | 2 |
| rR-M | 140 | 124.9 | 54.4 | 2 | 0 | 2 |
| tDiff_matched | 140 | 100.6 | 54.6 | 1 | 0 | 4 |
| tDiff_direct | 140 | 100.4 | 55.0 | 2 | 0 | 4 |
| REF_tDiff | 140 | 113.2 | 55.3 | 2 | 0 | 5 |
