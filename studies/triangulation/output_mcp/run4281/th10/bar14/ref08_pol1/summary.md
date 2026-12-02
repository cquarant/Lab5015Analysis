# Run 4281, th 10, DUT bar 14, REF8 + MCP

Events: 200 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 11048). DUT/REF corrections trained on the 10848 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 169.0 ± 77.0 | 25.4 ± 4.3 | 24.2 ± 4.4 |
| σ_R, REF tAve (triangle) | 4900.1 ± 3043.8 | 37.1 ± 3.2 | 38.0 ± 3.3 |
| σ_M, MCP (triangle) | NaN | 31.4 ± 3.7 | 32.0 ± 3.9 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 45.0 ± 4.8 | 31.1 ± 2.2 | 30.2 ± 1.9 |
| σ(tDiff)/2 DUT, matched corr. | 45.4 ± 5.0 | 30.8 ± 2.0 | 29.9 ± 2.2 |
| σ_D − A_direct | 124.0 ± 77.5 | -5.7 ± 4.7 | -6.0 ± 4.5 |
| σ_D − A_matched | 123.6 ± 77.6 | -5.5 ± 4.7 | -5.7 ± 4.9 |
| σ_L (DUT) | 174.8 ± 72.2 | 44.6 ± 5.2 | 39.9 ± 5.3 |
| σ_R (DUT channel) | 175.2 ± 71.5 | 42.7 ± 4.7 | 38.7 ± 5.8 |
| ρ(tL,tR) DUT | 0.865 ± 0.378 | 0.001 ± 0.181 | -0.160 ± 0.243 |
| σ_L (REF) | 4892.2 ± 3029.3 | 51.9 ± 4.2 | 53.0 ± 4.5 |
| σ_R (REF channel) | 4908.6 ± 3031.4 | 41.3 ± 4.7 | 37.4 ± 5.5 |
| ρ(tL,tR) REF | 1.000 ± 0.668 | 0.227 ± 0.138 | 0.255 ± 0.171 |
| σ(tDiff)/2 REF | 55.9 ± 9.4 | 29.2 ± 2.3 | 28.3 ± 3.2 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 175.9 | 26.6 | 25.4 |
| σ_R, REF tAve (triangle) | 4899.9 | 36.2 | 37.2 |
| σ_M, MCP (triangle) | NaN | 29.0 | 31.0 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 45.0 | 31.1 | 30.2 |
| σ(tDiff)/2 DUT, matched corr. | 45.4 | 30.8 | 29.9 |
| σ_D − A_direct | 130.9 | -4.4 | -4.8 |
| σ_D − A_matched | 130.4 | -4.2 | -4.6 |
| σ_L (DUT) | 181.5 | 44.8 | 40.5 |
| σ_R (DUT channel) | 181.8 | 43.6 | 42.3 |
| ρ(tL,tR) DUT | 0.875 | 0.027 | -0.046 |
| σ_L (REF) | 4892.0 | 52.8 | 53.5 |
| σ_R (REF channel) | 4908.3 | 43.6 | 36.9 |
| ρ(tL,tR) REF | 1.000 | 0.275 | 0.260 |
| σ(tDiff)/2 REF | 55.9 | 29.2 | 28.3 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 200 | 4903.0 | 45.0 | 3 | 1 | 3 |
| D-M | 200 | 71.3 | 40.3 | 1 | 0 | 2 |
| R-M | 200 | 4897.7 | 48.6 | 1 | 1 | 1 |
| L-M | 200 | 84.2 | 54.5 | 1 | 0 | 3 |
| Rch-M | 200 | 84.9 | 53.0 | 2 | 0 | 2 |
| rL-M | 200 | 4889.8 | 60.6 | 1 | 1 | 2 |
| rR-M | 200 | 4906.2 | 51.8 | 1 | 1 | 7 |
| tDiff_matched | 200 | 90.9 | 61.7 | 0 | 0 | 3 |
| tDiff_direct | 200 | 90.0 | 62.1 | 0 | 0 | 3 |
| REF_tDiff | 200 | 111.7 | 58.5 | 3 | 0 | 6 |
