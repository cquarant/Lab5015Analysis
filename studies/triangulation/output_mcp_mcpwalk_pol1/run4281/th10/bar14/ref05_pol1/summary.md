# Run 4281, th 10, DUT bar 14, REF5 + MCP

Events: 101 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 6201). DUT/REF corrections trained on the 6100 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 62.3 ± 18.6 | 31.2 ± 7.0 | 27.4 ± 8.9 |
| σ_R, REF tAve (triangle) | 51.5 ± 11.6 | 35.6 ± 6.4 | 33.2 ± 8.7 |
| σ_M, MCP (triangle) | 53.5 ± 6.8 | 50.1 ± 6.4 | 52.0 ± 8.9 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 53.9 ± 6.5 | 34.3 ± 4.9 | 29.2 ± 5.4 |
| σ(tDiff)/2 DUT, matched corr. | 56.4 ± 8.5 | 31.1 ± 3.4 | 26.5 ± 4.1 |
| σ_D − A_direct | 8.4 ± 17.4 | -3.1 ± 8.4 | -1.8 ± 10.3 |
| σ_D − A_matched | 5.9 ± 16.6 | 0.2 ± 7.8 | 0.9 ± 9.9 |
| σ_L (DUT) | 97.4 ± 24.3 | 49.1 ± 10.9 | 49.3 ± 15.4 |
| σ_R (DUT channel) | 68.1 ± 10.9 | 50.6 ± 9.7 | 49.1 ± 11.7 |
| ρ(tL,tR) DUT | 0.105 ± 0.316 | 0.223 ± 0.323 | 0.420 ± 10.451 |
| σ_L (REF) | 72.2 ± 10.0 | 51.4 ± 7.9 | 45.8 ± 11.4 |
| σ_R (REF channel) | 85.2 ± 15.0 | 47.1 ± 10.9 | 38.8 ± 13.8 |
| ρ(tL,tR) REF | -0.150 ± 0.255 | 0.280 ± 0.914 | 0.152 ± 0.759 |
| σ(tDiff)/2 REF | 59.8 ± 9.6 | 29.6 ± 3.4 | 27.7 ± 3.7 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 62.1 | 34.2 | 31.5 |
| σ_R, REF tAve (triangle) | 51.7 | 32.7 | 29.2 |
| σ_M, MCP (triangle) | 52.3 | 48.7 | 51.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 53.9 | 34.3 | 29.2 |
| σ(tDiff)/2 DUT, matched corr. | 56.4 | 31.1 | 26.5 |
| σ_D − A_direct | 8.3 | -0.1 | 2.3 |
| σ_D − A_matched | 5.7 | 3.2 | 5.0 |
| σ_L (DUT) | 98.6 | 43.6 | 43.3 |
| σ_R (DUT channel) | 66.1 | 44.1 | 44.6 |
| ρ(tL,tR) DUT | 0.104 | -0.004 | 0.274 |
| σ_L (REF) | 71.8 | 50.9 | 45.1 |
| σ_R (REF channel) | 85.8 | 43.7 | 34.3 |
| ρ(tL,tR) REF | -0.147 | 0.224 | 0.049 |
| σ(tDiff)/2 REF | 59.8 | 29.6 | 27.7 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 101 | 80.9 | 47.3 | 0 | 0 | 3 |
| D-M | 101 | 82.1 | 59.0 | 0 | 0 | 1 |
| R-M | 101 | 74.3 | 61.4 | 0 | 0 | 0 |
| L-M | 101 | 111.2 | 70.1 | 1 | 0 | 1 |
| Rch-M | 101 | 86.6 | 71.2 | 0 | 0 | 0 |
| rL-M | 101 | 89.9 | 71.8 | 0 | 0 | 0 |
| rR-M | 101 | 100.6 | 68.8 | 0 | 0 | 2 |
| tDiff_matched | 101 | 112.9 | 62.1 | 1 | 0 | 3 |
| tDiff_direct | 101 | 107.8 | 68.7 | 0 | 0 | 1 |
| REF_tDiff | 101 | 119.6 | 59.2 | 1 | 0 | 4 |
