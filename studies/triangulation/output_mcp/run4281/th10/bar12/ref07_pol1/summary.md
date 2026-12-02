# Run 4281, th 10, DUT bar 12, REF7 + MCP

Events: 258 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 14061). DUT/REF corrections trained on the 13803 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 42.2 ± 4.7 | 35.8 ± 3.9 | 35.3 ± 4.0 |
| σ_R, REF tAve (triangle) | 59.5 ± 15.9 | 37.7 ± 3.7 | 37.2 ± 4.0 |
| σ_M, MCP (triangle) | 38.7 ± 4.3 | 32.9 ± 4.3 | 31.1 ± 4.6 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 40.3 ± 4.1 | 30.3 ± 1.7 | 28.5 ± 1.9 |
| σ(tDiff)/2 DUT, matched corr. | 38.2 ± 3.9 | 28.9 ± 1.8 | 28.5 ± 2.2 |
| σ_D − A_direct | 1.9 ± 5.6 | 5.6 ± 4.1 | 6.9 ± 4.5 |
| σ_D − A_matched | 4.0 ± 5.5 | 7.0 ± 4.2 | 6.8 ± 4.5 |
| σ_L (DUT) | 52.2 ± 5.8 | 45.4 ± 5.3 | 44.7 ± 6.1 |
| σ_R (DUT channel) | 61.3 ± 5.2 | 45.9 ± 4.3 | 42.0 ± 4.9 |
| ρ(tL,tR) DUT | 0.102 ± 0.137 | 0.200 ± 0.129 | 0.135 ± 0.183 |
| σ_L (REF) | 55.7 ± 5.4 | 47.6 ± 4.3 | 41.8 ± 6.2 |
| σ_R (REF channel) | 85.8 ± 25.3 | 45.1 ± 4.0 | 46.5 ± 4.4 |
| ρ(tL,tR) REF | 0.388 ± 0.162 | 0.207 ± 0.128 | 0.226 ± 0.176 |
| σ(tDiff)/2 REF | 41.1 ± 6.3 | 29.2 ± 1.4 | 27.5 ± 1.8 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 42.0 | 35.2 | 36.1 |
| σ_R, REF tAve (triangle) | 59.7 | 38.2 | 36.4 |
| σ_M, MCP (triangle) | 37.6 | 32.2 | 30.2 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 40.3 | 30.3 | 28.5 |
| σ(tDiff)/2 DUT, matched corr. | 38.2 | 28.9 | 28.5 |
| σ_D − A_direct | 1.7 | 5.0 | 7.7 |
| σ_D − A_matched | 3.9 | 6.4 | 7.6 |
| σ_L (DUT) | 52.4 | 47.4 | 45.4 |
| σ_R (DUT channel) | 60.9 | 45.7 | 41.7 |
| ρ(tL,tR) DUT | 0.097 | 0.231 | 0.145 |
| σ_L (REF) | 55.7 | 46.7 | 42.9 |
| σ_R (REF channel) | 86.0 | 45.9 | 46.1 |
| ρ(tL,tR) REF | 0.390 | 0.204 | 0.236 |
| σ(tDiff)/2 REF | 41.1 | 29.2 | 27.5 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 258 | 73.0 | 52.0 | 1 | 0 | 2 |
| D-M | 258 | 57.2 | 48.6 | 0 | 0 | 1 |
| R-M | 258 | 71.0 | 50.0 | 1 | 0 | 1 |
| L-M | 258 | 64.9 | 56.1 | 0 | 0 | 1 |
| Rch-M | 258 | 72.5 | 56.4 | 0 | 0 | 1 |
| rL-M | 258 | 67.8 | 57.9 | 0 | 0 | 1 |
| rR-M | 258 | 94.1 | 55.8 | 1 | 1 | 2 |
| tDiff_matched | 258 | 76.3 | 57.7 | 0 | 0 | 2 |
| tDiff_direct | 258 | 80.6 | 60.5 | 1 | 0 | 2 |
| REF_tDiff | 258 | 82.2 | 58.4 | 1 | 0 | 1 |
