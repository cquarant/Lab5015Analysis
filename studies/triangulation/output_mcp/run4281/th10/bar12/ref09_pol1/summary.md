# Run 4281, th 10, DUT bar 12, REF9 + MCP

Events: 146 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 10738). DUT/REF corrections trained on the 10592 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | NaN | 22.4 ± 5.5 | 28.2 ± 7.4 |
| σ_R, REF tAve (triangle) | 58.3 ± 16.4 | 35.2 ± 4.7 | 31.3 ± 6.2 |
| σ_M, MCP (triangle) | 246.1 ± 131.5 | 44.8 ± 4.0 | 47.6 ± 5.3 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 35.9 ± 3.8 | 28.7 ± 2.1 | 27.1 ± 2.1 |
| σ(tDiff)/2 DUT, matched corr. | 33.8 ± 3.7 | 26.6 ± 2.4 | 27.2 ± 2.4 |
| σ_D − A_direct | NaN | -6.3 ± 5.8 | 1.1 ± 7.6 |
| σ_D − A_matched | NaN | -4.2 ± 5.7 | 0.9 ± 7.5 |
| σ_L (DUT) | NaN | 32.7 ± 7.1 | 27.0 ± 9.4 |
| σ_R (DUT channel) | 43.6 ± 15.3 | 45.9 ± 5.5 | 42.2 ± 6.9 |
| ρ(tL,tR) DUT | NaN | 0.117 ± 0.311 | -0.203 ± 0.811 |
| σ_L (REF) | 51.6 ± 7.0 | 31.0 ± 7.2 | 31.6 ± 9.8 |
| σ_R (REF channel) | 77.6 ± 21.2 | 47.2 ± 6.3 | 49.2 ± 6.2 |
| ρ(tL,tR) REF | 0.612 ± 0.286 | 0.192 ± 0.213 | 0.296 ± 0.238 |
| σ(tDiff)/2 REF | 30.8 ± 2.4 | 25.6 ± 2.0 | 25.0 ± 2.0 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | NaN | 30.4 | 30.9 |
| σ_R, REF tAve (triangle) | 57.9 | 28.6 | 28.6 |
| σ_M, MCP (triangle) | 246.3 | 42.9 | 44.3 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 35.9 | 28.7 | 27.1 |
| σ(tDiff)/2 DUT, matched corr. | 33.8 | 26.6 | 27.2 |
| σ_D − A_direct | NaN | 1.7 | 3.7 |
| σ_D − A_matched | NaN | 3.9 | 3.6 |
| σ_L (DUT) | NaN | 31.3 | 31.5 |
| σ_R (DUT channel) | 44.8 | 40.1 | 40.8 |
| ρ(tL,tR) DUT | NaN | -0.092 | -0.121 |
| σ_L (REF) | 52.0 | 35.4 | 32.1 |
| σ_R (REF channel) | 76.9 | 46.9 | 50.9 |
| ρ(tL,tR) REF | 0.604 | 0.251 | 0.344 |
| σ(tDiff)/2 REF | 30.8 | 25.6 | 25.0 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 146 | 56.2 | 41.8 | 0 | 0 | 1 |
| D-M | 146 | 245.6 | 50.1 | 1 | 1 | 2 |
| R-M | 146 | 252.9 | 57.0 | 1 | 1 | 1 |
| L-M | 146 | 246.0 | 55.5 | 1 | 1 | 1 |
| Rch-M | 146 | 249.9 | 64.1 | 1 | 1 | 2 |
| rL-M | 146 | 251.5 | 54.5 | 1 | 1 | 1 |
| rR-M | 146 | 258.1 | 65.1 | 1 | 1 | 1 |
| tDiff_matched | 146 | 67.7 | 53.1 | 0 | 0 | 2 |
| tDiff_direct | 146 | 71.8 | 57.5 | 0 | 0 | 1 |
| REF_tDiff | 146 | 61.5 | 51.2 | 0 | 0 | 0 |
