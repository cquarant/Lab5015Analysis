# Run 4281, th 10, DUT bar 12, REF7 + MCP

Events: 258 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 14061). DUT/REF corrections trained on the 13803 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 42.8 ± 4.7 | 36.5 ± 3.9 | 34.3 ± 4.0 |
| σ_R, REF tAve (triangle) | 59.2 ± 15.8 | 37.0 ± 3.6 | 38.1 ± 3.9 |
| σ_M, MCP (triangle) | 39.1 ± 4.3 | 33.9 ± 4.1 | 32.3 ± 4.3 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 40.3 ± 4.1 | 30.3 ± 1.7 | 28.5 ± 1.9 |
| σ(tDiff)/2 DUT, matched corr. | 38.2 ± 3.9 | 28.9 ± 1.8 | 28.5 ± 2.2 |
| σ_D − A_direct | 2.5 ± 5.6 | 6.2 ± 4.1 | 5.8 ± 4.6 |
| σ_D − A_matched | 4.6 ± 5.5 | 7.6 ± 4.2 | 5.8 ± 4.6 |
| σ_L (DUT) | 52.6 ± 5.9 | 46.2 ± 5.6 | 43.2 ± 6.9 |
| σ_R (DUT channel) | 61.6 ± 5.2 | 48.3 ± 4.2 | 42.5 ± 5.1 |
| ρ(tL,tR) DUT | 0.114 ± 0.134 | 0.254 ± 0.134 | 0.114 ± 0.206 |
| σ_L (REF) | 55.4 ± 5.5 | 46.0 ± 4.3 | 41.9 ± 6.4 |
| σ_R (REF channel) | 85.5 ± 25.1 | 46.1 ± 4.0 | 46.0 ± 4.5 |
| ρ(tL,tR) REF | 0.382 ± 0.163 | 0.195 ± 0.132 | 0.218 ± 0.180 |
| σ(tDiff)/2 REF | 41.1 ± 6.3 | 29.2 ± 1.4 | 27.5 ± 1.8 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 42.5 | 35.7 | 35.7 |
| σ_R, REF tAve (triangle) | 59.4 | 37.8 | 36.8 |
| σ_M, MCP (triangle) | 37.3 | 32.7 | 30.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 40.3 | 30.3 | 28.5 |
| σ(tDiff)/2 DUT, matched corr. | 38.2 | 28.9 | 28.5 |
| σ_D − A_direct | 2.2 | 5.4 | 7.2 |
| σ_D − A_matched | 4.3 | 6.8 | 7.2 |
| σ_L (DUT) | 52.9 | 46.4 | 45.0 |
| σ_R (DUT channel) | 61.0 | 47.7 | 41.8 |
| ρ(tL,tR) DUT | 0.107 | 0.247 | 0.138 |
| σ_L (REF) | 55.5 | 44.8 | 42.9 |
| σ_R (REF channel) | 85.7 | 45.2 | 46.0 |
| ρ(tL,tR) REF | 0.385 | 0.158 | 0.233 |
| σ(tDiff)/2 REF | 41.1 | 29.2 | 27.5 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 258 | 73.0 | 52.0 | 1 | 0 | 2 |
| D-M | 258 | 57.9 | 49.9 | 0 | 0 | 1 |
| R-M | 258 | 70.9 | 50.2 | 1 | 0 | 1 |
| L-M | 258 | 65.6 | 57.3 | 0 | 0 | 1 |
| Rch-M | 258 | 73.0 | 59.1 | 0 | 0 | 0 |
| rL-M | 258 | 67.8 | 57.1 | 0 | 0 | 1 |
| rR-M | 258 | 94.0 | 57.3 | 1 | 1 | 2 |
| tDiff_matched | 258 | 76.3 | 57.7 | 0 | 0 | 2 |
| tDiff_direct | 258 | 80.6 | 60.5 | 1 | 0 | 2 |
| REF_tDiff | 258 | 82.2 | 58.4 | 1 | 0 | 1 |
