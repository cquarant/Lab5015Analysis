# Run 4281, th 10, DUT bar 14, REF7 + MCP

Events: 200 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 11041). DUT/REF corrections trained on the 10841 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 51.5 ± 8.7 | 33.4 ± 3.7 | 29.7 ± 4.6 |
| σ_R, REF tAve (triangle) | 123.9 ± 59.4 | 33.8 ± 4.0 | 33.7 ± 4.7 |
| σ_M, MCP (triangle) | 39.0 ± 6.4 | 36.9 ± 3.7 | 37.9 ± 3.9 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 36.7 ± 2.7 | 31.0 ± 1.8 | 29.9 ± 2.9 |
| σ(tDiff)/2 DUT, matched corr. | 36.6 ± 3.0 | 31.1 ± 1.8 | 28.0 ± 1.9 |
| σ_D − A_direct | 14.8 ± 8.8 | 2.4 ± 3.7 | -0.2 ± 5.2 |
| σ_D − A_matched | 14.9 ± 8.9 | 2.3 ± 3.9 | 1.7 ± 4.9 |
| σ_L (DUT) | 66.6 ± 9.7 | 43.8 ± 5.8 | 38.4 ± 8.5 |
| σ_R (DUT channel) | 59.6 ± 7.0 | 44.1 ± 4.6 | 36.4 ± 5.6 |
| ρ(tL,tR) DUT | 0.331 ± 0.162 | -0.002 ± 0.182 | -0.118 ± 0.411 |
| σ_L (REF) | 132.9 ± 56.8 | 46.6 ± 4.8 | 48.8 ± 6.3 |
| σ_R (REF channel) | 128.6 ± 51.1 | 45.1 ± 4.2 | 46.7 ± 5.0 |
| ρ(tL,tR) REF | 0.795 ± 0.456 | 0.285 ± 0.176 | 0.123 ± 0.315 |
| σ(tDiff)/2 REF | 41.9 ± 5.5 | 27.4 ± 2.8 | 31.6 ± 5.3 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 50.7 | 33.2 | 29.5 |
| σ_R, REF tAve (triangle) | 124.2 | 34.1 | 33.9 |
| σ_M, MCP (triangle) | 37.6 | 35.7 | 37.5 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 36.7 | 31.0 | 29.9 |
| σ(tDiff)/2 DUT, matched corr. | 36.6 | 31.1 | 28.0 |
| σ_D − A_direct | 14.1 | 2.2 | -0.4 |
| σ_D − A_matched | 14.1 | 2.1 | 1.5 |
| σ_L (DUT) | 65.1 | 43.1 | 40.5 |
| σ_R (DUT channel) | 59.9 | 44.9 | 41.0 |
| ρ(tL,tR) DUT | 0.317 | 0.002 | 0.059 |
| σ_L (REF) | 133.1 | 44.6 | 44.4 |
| σ_R (REF channel) | 129.1 | 42.2 | 44.6 |
| ρ(tL,tR) REF | 0.796 | 0.203 | -0.009 |
| σ(tDiff)/2 REF | 41.9 | 27.4 | 31.6 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 200 | 134.2 | 47.5 | 1 | 1 | 3 |
| D-M | 200 | 64.6 | 49.8 | 0 | 0 | 1 |
| R-M | 200 | 129.9 | 50.0 | 1 | 1 | 1 |
| L-M | 200 | 77.1 | 57.3 | 1 | 0 | 1 |
| Rch-M | 200 | 71.3 | 57.5 | 0 | 0 | 2 |
| rL-M | 200 | 138.5 | 59.4 | 1 | 1 | 2 |
| rR-M | 200 | 134.4 | 58.3 | 1 | 1 | 3 |
| tDiff_matched | 200 | 73.2 | 62.2 | 0 | 0 | 1 |
| tDiff_direct | 200 | 73.4 | 62.0 | 0 | 0 | 1 |
| REF_tDiff | 200 | 83.8 | 54.8 | 1 | 0 | 3 |
