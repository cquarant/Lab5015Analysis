# Run 4281, th 10, DUT bar 11, REF7 + MCP

Events: 267 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 15537). DUT/REF corrections trained on the 15270 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 45.3 ± 16.6 | 28.1 ± 4.0 | 28.5 ± 5.7 |
| σ_R, REF tAve (triangle) | 132.9 ± 38.0 | 37.0 ± 2.9 | 33.7 ± 3.6 |
| σ_M, MCP (triangle) | 47.2 ± 7.9 | 38.0 ± 3.5 | 37.6 ± 4.2 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 35.3 ± 3.6 | 27.6 ± 1.4 | 27.1 ± 1.5 |
| σ(tDiff)/2 DUT, matched corr. | 33.6 ± 3.2 | 27.2 ± 1.3 | 26.8 ± 1.5 |
| σ_D − A_direct | 10.0 ± 15.0 | 0.5 ± 4.5 | 1.3 ± 6.0 |
| σ_D − A_matched | 11.7 ± 15.0 | 0.9 ± 4.3 | 1.6 ± 6.0 |
| σ_L (DUT) | 59.2 ± 21.7 | 37.5 ± 4.2 | 36.6 ± 7.2 |
| σ_R (DUT channel) | 53.5 ± 10.4 | 42.3 ± 4.5 | 35.0 ± 6.0 |
| ρ(tL,tR) DUT | 0.292 ± 1.840 | 0.075 ± 0.188 | -0.124 ± 0.373 |
| σ_L (REF) | 135.2 ± 41.0 | 52.4 ± 4.3 | 46.8 ± 5.3 |
| σ_R (REF channel) | 147.1 ± 33.4 | 45.7 ± 4.3 | 44.3 ± 4.4 |
| ρ(tL,tR) REF | 0.774 ± 0.193 | 0.276 ± 0.106 | 0.186 ± 0.129 |
| σ(tDiff)/2 REF | 47.8 ± 5.7 | 29.6 ± 1.5 | 29.1 ± 1.5 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 46.5 | 29.3 | 26.7 |
| σ_R, REF tAve (triangle) | 132.5 | 36.1 | 35.1 |
| σ_M, MCP (triangle) | 45.8 | 36.3 | 37.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 35.3 | 27.6 | 27.1 |
| σ(tDiff)/2 DUT, matched corr. | 33.6 | 27.2 | 26.8 |
| σ_D − A_direct | 11.2 | 1.7 | -0.4 |
| σ_D − A_matched | 12.9 | 2.1 | -0.1 |
| σ_L (DUT) | 60.4 | 38.8 | 36.8 |
| σ_R (DUT channel) | 54.1 | 42.4 | 35.8 |
| ρ(tL,tR) DUT | 0.315 | 0.103 | -0.092 |
| σ_L (REF) | 134.7 | 52.1 | 43.7 |
| σ_R (REF channel) | 146.8 | 48.3 | 44.8 |
| ρ(tL,tR) REF | 0.773 | 0.306 | 0.138 |
| σ(tDiff)/2 REF | 47.8 | 29.6 | 29.1 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 267 | 140.4 | 46.5 | 4 | 2 | 6 |
| D-M | 267 | 65.4 | 47.2 | 1 | 0 | 1 |
| R-M | 267 | 141.1 | 53.0 | 3 | 2 | 4 |
| L-M | 267 | 75.7 | 53.4 | 1 | 0 | 1 |
| Rch-M | 267 | 71.3 | 56.9 | 0 | 0 | 1 |
| rL-M | 267 | 143.2 | 64.7 | 2 | 1 | 4 |
| rR-M | 267 | 154.4 | 59.4 | 3 | 3 | 6 |
| tDiff_matched | 267 | 67.2 | 54.4 | 0 | 0 | 2 |
| tDiff_direct | 267 | 70.6 | 55.2 | 0 | 0 | 2 |
| REF_tDiff | 267 | 95.5 | 59.2 | 1 | 0 | 5 |
