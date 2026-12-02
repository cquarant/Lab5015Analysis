# Run 4281, th 10, DUT bar 14, REF8 + MCP

Events: 200 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 11048). DUT/REF corrections trained on the 10848 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 166.1 ± 75.2 | 28.3 ± 4.2 | 26.3 ± 4.6 |
| σ_R, REF tAve (triangle) | 4900.2 ± 3044.1 | 34.9 ± 3.3 | 36.5 ± 3.4 |
| σ_M, MCP (triangle) | NaN | 29.8 ± 3.6 | 31.4 ± 3.9 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 45.0 ± 4.8 | 31.1 ± 2.2 | 30.2 ± 1.9 |
| σ(tDiff)/2 DUT, matched corr. | 45.4 ± 5.0 | 30.8 ± 2.0 | 29.9 ± 2.2 |
| σ_D − A_direct | 121.0 ± 75.7 | -2.8 ± 4.5 | -3.9 ± 4.8 |
| σ_D − A_matched | 120.6 ± 75.8 | -2.6 ± 4.5 | -3.6 ± 5.1 |
| σ_L (DUT) | 171.9 ± 70.4 | 46.7 ± 5.0 | 40.6 ± 5.7 |
| σ_R (DUT channel) | 172.5 ± 69.8 | 44.0 ± 4.8 | 38.5 ± 6.0 |
| ρ(tL,tR) DUT | 0.861 ± 0.375 | 0.075 ± 0.175 | -0.146 ± 0.264 |
| σ_L (REF) | 4892.3 ± 3029.5 | 52.3 ± 4.4 | 52.7 ± 4.4 |
| σ_R (REF channel) | 4908.7 ± 3031.7 | 42.5 ± 4.6 | 38.4 ± 4.7 |
| ρ(tL,tR) REF | 1.000 ± 0.674 | 0.252 ± 0.134 | 0.259 ± 0.169 |
| σ(tDiff)/2 REF | 55.9 ± 9.4 | 29.2 ± 2.3 | 28.3 ± 3.2 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 173.4 | 26.6 | 25.4 |
| σ_R, REF tAve (triangle) | 4899.9 | 36.3 | 37.2 |
| σ_M, MCP (triangle) | NaN | 30.7 | 30.9 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 45.0 | 31.1 | 30.2 |
| σ(tDiff)/2 DUT, matched corr. | 45.4 | 30.8 | 29.9 |
| σ_D − A_direct | 128.3 | -4.5 | -4.8 |
| σ_D − A_matched | 127.9 | -4.3 | -4.6 |
| σ_L (DUT) | 179.1 | 43.1 | 40.5 |
| σ_R (DUT channel) | 179.4 | 42.4 | 40.3 |
| ρ(tL,tR) DUT | 0.871 | -0.040 | -0.098 |
| σ_L (REF) | 4892.1 | 51.5 | 53.2 |
| σ_R (REF channel) | 4908.4 | 42.8 | 39.0 |
| ρ(tL,tR) REF | 1.000 | 0.241 | 0.278 |
| σ(tDiff)/2 REF | 55.9 | 29.2 | 28.3 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 200 | 4903.0 | 45.0 | 3 | 1 | 3 |
| D-M | 200 | 71.7 | 41.1 | 1 | 0 | 2 |
| R-M | 200 | 4897.9 | 45.9 | 1 | 1 | 1 |
| L-M | 200 | 84.3 | 55.4 | 1 | 0 | 2 |
| Rch-M | 200 | 85.5 | 53.2 | 2 | 0 | 2 |
| rL-M | 200 | 4890.0 | 60.2 | 1 | 1 | 2 |
| rR-M | 200 | 4906.4 | 51.9 | 1 | 1 | 7 |
| tDiff_matched | 200 | 90.9 | 61.7 | 0 | 0 | 3 |
| tDiff_direct | 200 | 90.0 | 62.1 | 0 | 0 | 3 |
| REF_tDiff | 200 | 111.7 | 58.5 | 3 | 0 | 6 |
