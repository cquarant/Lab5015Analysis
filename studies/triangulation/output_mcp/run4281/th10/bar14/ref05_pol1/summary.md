# Run 4281, th 10, DUT bar 14, REF5 + MCP

Events: 101 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 6201). DUT/REF corrections trained on the 6100 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 62.3 ± 17.8 | 31.7 ± 7.1 | 28.3 ± 9.0 |
| σ_R, REF tAve (triangle) | 51.6 ± 10.9 | 35.2 ± 6.5 | 32.4 ± 9.2 |
| σ_M, MCP (triangle) | 53.5 ± 6.4 | 47.6 ± 6.9 | 52.0 ± 9.0 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 53.9 ± 6.5 | 34.3 ± 4.9 | 29.2 ± 5.4 |
| σ(tDiff)/2 DUT, matched corr. | 56.4 ± 8.5 | 31.1 ± 3.4 | 26.5 ± 4.1 |
| σ_D − A_direct | 8.4 ± 16.5 | -2.7 ± 8.5 | -0.9 ± 9.6 |
| σ_D − A_matched | 5.8 ± 15.7 | 0.6 ± 7.7 | 1.8 ± 9.4 |
| σ_L (DUT) | 97.3 ± 23.9 | 52.4 ± 10.5 | 46.5 ± 15.5 |
| σ_R (DUT channel) | 68.2 ± 10.3 | 47.7 ± 9.2 | 44.6 ± 12.2 |
| ρ(tL,tR) DUT | 0.104 ± 0.291 | 0.231 ± 0.278 | 0.324 ± 1.049 |
| σ_L (REF) | 73.2 ± 9.6 | 57.0 ± 7.2 | 52.1 ± 12.4 |
| σ_R (REF channel) | 84.4 ± 14.7 | 51.8 ± 10.1 | 52.2 ± 15.6 |
| ρ(tL,tR) REF | -0.149 ± 0.243 | 0.410 ± 0.234 | 0.438 ± 0.622 |
| σ(tDiff)/2 REF | 59.8 ± 9.6 | 29.6 ± 3.4 | 27.7 ± 3.7 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 62.1 | 35.2 | 31.5 |
| σ_R, REF tAve (triangle) | 51.8 | 31.7 | 29.3 |
| σ_M, MCP (triangle) | 50.6 | 47.5 | 48.7 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 53.9 | 34.3 | 29.2 |
| σ(tDiff)/2 DUT, matched corr. | 56.4 | 31.1 | 26.5 |
| σ_D − A_direct | 8.2 | 0.8 | 2.3 |
| σ_D − A_matched | 5.7 | 4.1 | 5.0 |
| σ_L (DUT) | 98.4 | 53.6 | 42.1 |
| σ_R (DUT channel) | 66.4 | 44.4 | 45.2 |
| ρ(tL,tR) DUT | 0.103 | 0.207 | 0.266 |
| σ_L (REF) | 72.0 | 52.3 | 46.8 |
| σ_R (REF channel) | 85.6 | 45.8 | 35.8 |
| ρ(tL,tR) REF | -0.146 | 0.277 | 0.124 |
| σ(tDiff)/2 REF | 59.8 | 29.6 | 27.7 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 101 | 80.9 | 47.3 | 0 | 0 | 3 |
| D-M | 101 | 82.1 | 57.2 | 0 | 0 | 1 |
| R-M | 101 | 74.3 | 59.2 | 0 | 0 | 0 |
| L-M | 101 | 111.0 | 70.8 | 1 | 0 | 1 |
| Rch-M | 101 | 86.7 | 67.4 | 0 | 0 | 0 |
| rL-M | 101 | 90.7 | 74.3 | 0 | 0 | 0 |
| rR-M | 101 | 99.9 | 70.3 | 0 | 0 | 2 |
| tDiff_matched | 101 | 112.9 | 62.1 | 1 | 0 | 3 |
| tDiff_direct | 101 | 107.8 | 68.7 | 0 | 0 | 1 |
| REF_tDiff | 101 | 119.6 | 59.2 | 1 | 0 | 4 |
