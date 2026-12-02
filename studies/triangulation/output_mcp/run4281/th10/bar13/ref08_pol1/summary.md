# Run 4281, th 10, DUT bar 13, REF8 + MCP

Events: 228 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 11965). DUT/REF corrections trained on the 11737 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 152.2 ± 51.6 | 25.7 ± 4.2 | 22.6 ± 5.7 |
| σ_R, REF tAve (triangle) | 77.6 ± 31.8 | 30.0 ± 3.4 | 32.5 ± 4.5 |
| σ_M, MCP (triangle) | 20.4 ± 9.0 | 36.3 ± 3.1 | 37.4 ± 4.2 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 37.6 ± 5.2 | 25.8 ± 1.6 | 25.8 ± 1.6 |
| σ(tDiff)/2 DUT, matched corr. | 42.7 ± 6.6 | 24.7 ± 1.5 | 22.4 ± 1.6 |
| σ_D − A_direct | 114.6 ± 51.0 | -0.1 ± 4.4 | -3.2 ± 5.9 |
| σ_D − A_matched | 109.5 ± 50.5 | 1.0 ± 4.4 | 0.2 ± 5.9 |
| σ_L (DUT) | 171.1 ± 53.1 | 33.1 ± 4.7 | 27.1 ± 7.7 |
| σ_R (DUT channel) | 143.9 ± 47.1 | 38.8 ± 5.2 | 33.1 ± 6.1 |
| ρ(tL,tR) DUT | 0.867 ± 0.186 | 0.061 ± 0.299 | -0.097 ± 0.763 |
| σ_L (REF) | 52.9 ± 7.1 | 41.6 ± 4.1 | 42.0 ± 4.6 |
| σ_R (REF channel) | 137.3 ± 63.9 | 37.4 ± 4.4 | 38.1 ± 5.5 |
| ρ(tL,tR) REF | 0.168 ± 0.169 | 0.145 ± 0.162 | 0.082 ± 0.202 |
| σ(tDiff)/2 REF | 69.3 ± 28.2 | 25.9 ± 1.6 | 27.2 ± 1.7 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 152.3 | 25.9 | 24.0 |
| σ_R, REF tAve (triangle) | 77.3 | 29.8 | 31.5 |
| σ_M, MCP (triangle) | 21.0 | 36.2 | 35.9 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 37.6 | 25.8 | 25.8 |
| σ(tDiff)/2 DUT, matched corr. | 42.7 | 24.7 | 22.4 |
| σ_D − A_direct | 114.7 | 0.2 | -1.8 |
| σ_D − A_matched | 109.6 | 1.2 | 1.7 |
| σ_L (DUT) | 171.3 | 33.0 | 30.4 |
| σ_R (DUT channel) | 143.9 | 37.8 | 33.7 |
| ρ(tL,tR) DUT | 0.867 | 0.026 | 0.028 |
| σ_L (REF) | 52.0 | 39.9 | 41.4 |
| σ_R (REF channel) | 137.3 | 38.1 | 39.8 |
| ρ(tL,tR) REF | 0.165 | 0.123 | 0.104 |
| σ(tDiff)/2 REF | 69.3 | 25.9 | 27.2 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 228 | 170.8 | 39.5 | 4 | 2 | 4 |
| D-M | 228 | 153.6 | 44.5 | 3 | 2 | 3 |
| R-M | 228 | 80.2 | 47.1 | 1 | 0 | 1 |
| L-M | 228 | 172.3 | 49.1 | 3 | 3 | 4 |
| Rch-M | 228 | 145.4 | 53.2 | 2 | 1 | 4 |
| rL-M | 228 | 56.6 | 55.2 | 0 | 0 | 0 |
| rR-M | 228 | 138.8 | 52.1 | 1 | 1 | 2 |
| tDiff_matched | 228 | 85.4 | 49.5 | 1 | 0 | 4 |
| tDiff_direct | 228 | 75.2 | 51.5 | 1 | 0 | 3 |
| REF_tDiff | 228 | 138.6 | 51.7 | 2 | 1 | 3 |
