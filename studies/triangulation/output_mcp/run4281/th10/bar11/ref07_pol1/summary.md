# Run 4281, th 10, DUT bar 11, REF7 + MCP

Events: 267 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 15537). DUT/REF corrections trained on the 15270 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 46.5 ± 16.7 | 29.1 ± 4.2 | 25.3 ± 5.4 |
| σ_R, REF tAve (triangle) | 132.5 ± 37.8 | 36.2 ± 2.7 | 36.1 ± 3.4 |
| σ_M, MCP (triangle) | 45.4 ± 7.8 | 35.7 ± 3.5 | 36.7 ± 4.0 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 35.3 ± 3.6 | 27.6 ± 1.4 | 27.1 ± 1.5 |
| σ(tDiff)/2 DUT, matched corr. | 33.6 ± 3.2 | 27.2 ± 1.3 | 26.8 ± 1.5 |
| σ_D − A_direct | 11.2 ± 15.1 | 1.5 ± 4.7 | -1.8 ± 5.8 |
| σ_D − A_matched | 12.9 ± 15.1 | 1.9 ± 4.5 | -1.5 ± 5.6 |
| σ_L (DUT) | 60.5 ± 21.5 | 37.4 ± 4.5 | 36.0 ± 6.9 |
| σ_R (DUT channel) | 54.0 ± 10.2 | 46.1 ± 4.4 | 40.4 ± 5.4 |
| ρ(tL,tR) DUT | 0.315 ± 0.801 | 0.162 ± 0.193 | 0.014 ± 1.323 |
| σ_L (REF) | 134.7 ± 40.9 | 51.8 ± 4.0 | 46.7 ± 5.5 |
| σ_R (REF channel) | 146.8 ± 33.2 | 50.1 ± 4.0 | 45.5 ± 4.5 |
| ρ(tL,tR) REF | 0.773 ± 0.192 | 0.325 ± 0.094 | 0.206 ± 0.125 |
| σ(tDiff)/2 REF | 47.8 ± 5.7 | 29.6 ± 1.5 | 29.1 ± 1.5 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 47.1 | 27.8 | 24.4 |
| σ_R, REF tAve (triangle) | 132.3 | 37.2 | 36.7 |
| σ_M, MCP (triangle) | 43.7 | 35.6 | 35.0 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 35.3 | 27.6 | 27.1 |
| σ(tDiff)/2 DUT, matched corr. | 33.6 | 27.2 | 26.8 |
| σ_D − A_direct | 11.8 | 0.2 | -2.7 |
| σ_D − A_matched | 13.5 | 0.6 | -2.4 |
| σ_L (DUT) | 61.1 | 36.1 | 34.2 |
| σ_R (DUT channel) | 54.4 | 44.4 | 38.7 |
| ρ(tL,tR) DUT | 0.328 | 0.098 | -0.083 |
| σ_L (REF) | 134.5 | 48.4 | 47.9 |
| σ_R (REF channel) | 146.6 | 51.1 | 46.2 |
| ρ(tL,tR) REF | 0.772 | 0.292 | 0.239 |
| σ(tDiff)/2 REF | 47.8 | 29.6 | 29.1 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 267 | 140.4 | 46.5 | 4 | 2 | 6 |
| D-M | 267 | 65.0 | 46.1 | 1 | 0 | 1 |
| R-M | 267 | 140.1 | 50.8 | 3 | 2 | 4 |
| L-M | 267 | 75.6 | 51.7 | 1 | 0 | 1 |
| Rch-M | 267 | 70.6 | 58.3 | 0 | 0 | 1 |
| rL-M | 267 | 142.1 | 62.9 | 2 | 1 | 4 |
| rR-M | 267 | 153.7 | 61.5 | 3 | 3 | 5 |
| tDiff_matched | 267 | 67.2 | 54.4 | 0 | 0 | 2 |
| tDiff_direct | 267 | 70.6 | 55.2 | 0 | 0 | 2 |
| REF_tDiff | 267 | 95.5 | 59.2 | 1 | 0 | 5 |
