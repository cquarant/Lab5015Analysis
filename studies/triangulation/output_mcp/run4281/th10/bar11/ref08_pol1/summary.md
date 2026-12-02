# Run 4281, th 10, DUT bar 11, REF8 + MCP

Events: 273 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 15779). DUT/REF corrections trained on the 15506 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 105.9 ± 49.5 | 30.7 ± 3.1 | 31.6 ± 3.9 |
| σ_R, REF tAve (triangle) | 37.4 ± 3.5 | 30.6 ± 3.4 | 30.4 ± 5.1 |
| σ_M, MCP (triangle) | 33.9 ± 4.0 | 34.4 ± 3.0 | 36.6 ± 4.2 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 36.4 ± 3.8 | 26.6 ± 1.5 | 25.3 ± 2.1 |
| σ(tDiff)/2 DUT, matched corr. | 35.4 ± 3.2 | 26.2 ± 1.2 | 23.9 ± 1.9 |
| σ_D − A_direct | 69.5 ± 48.5 | 4.1 ± 3.2 | 6.3 ± 4.2 |
| σ_D − A_matched | 70.4 ± 48.6 | 4.5 ± 3.1 | 7.7 ± 3.9 |
| σ_L (DUT) | 118.2 ± 53.2 | 37.5 ± 4.0 | 37.6 ± 5.4 |
| σ_R (DUT channel) | 104.7 ± 37.6 | 40.7 ± 4.5 | 37.5 ± 7.8 |
| ρ(tL,tR) DUT | 0.804 ± 0.409 | 0.104 ± 0.168 | 0.192 ± 0.277 |
| σ_L (REF) | 53.1 ± 4.1 | 49.2 ± 3.9 | 47.5 ± 4.6 |
| σ_R (REF channel) | 57.2 ± 4.5 | 43.9 ± 4.0 | 36.6 ± 6.0 |
| ρ(tL,tR) REF | -0.083 ± 0.125 | 0.183 ± 0.148 | -0.009 ± 0.210 |
| σ(tDiff)/2 REF | 40.6 ± 3.5 | 29.8 ± 1.8 | 30.1 ± 1.8 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 106.2 | 31.6 | 31.6 |
| σ_R, REF tAve (triangle) | 36.4 | 29.7 | 30.4 |
| σ_M, MCP (triangle) | 34.3 | 34.2 | 36.0 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 36.4 | 26.6 | 25.3 |
| σ(tDiff)/2 DUT, matched corr. | 35.4 | 26.2 | 23.9 |
| σ_D − A_direct | 69.9 | 5.0 | 6.3 |
| σ_D − A_matched | 70.8 | 5.4 | 7.7 |
| σ_L (DUT) | 118.6 | 36.6 | 37.9 |
| σ_R (DUT channel) | 104.9 | 39.4 | 36.4 |
| ρ(tL,tR) DUT | 0.806 | 0.051 | 0.175 |
| σ_L (REF) | 52.3 | 47.5 | 46.9 |
| σ_R (REF channel) | 56.6 | 43.6 | 36.7 |
| ρ(tL,tR) REF | -0.110 | 0.146 | -0.022 |
| σ(tDiff)/2 REF | 40.6 | 29.8 | 30.1 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 273 | 112.3 | 43.3 | 1 | 1 | 1 |
| D-M | 273 | 111.2 | 46.1 | 1 | 1 | 1 |
| R-M | 273 | 50.5 | 46.0 | 0 | 0 | 0 |
| L-M | 273 | 123.0 | 50.9 | 1 | 1 | 1 |
| Rch-M | 273 | 110.0 | 53.3 | 1 | 1 | 3 |
| rL-M | 273 | 63.0 | 60.0 | 0 | 0 | 0 |
| rR-M | 273 | 66.5 | 55.8 | 0 | 0 | 0 |
| tDiff_matched | 273 | 70.9 | 52.4 | 0 | 0 | 3 |
| tDiff_direct | 273 | 72.7 | 53.2 | 0 | 0 | 3 |
| REF_tDiff | 273 | 81.2 | 59.6 | 0 | 0 | 4 |
