# Run 4281, th 10, DUT bar 13, REF8 + MCP

Events: 228 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 11965). DUT/REF corrections trained on the 11737 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 152.8 ± 51.9 | 27.2 ± 4.2 | 25.6 ± 5.6 |
| σ_R, REF tAve (triangle) | 76.5 ± 31.9 | 28.6 ± 3.5 | 30.2 ± 4.8 |
| σ_M, MCP (triangle) | 23.3 ± 9.2 | 36.8 ± 3.0 | 37.2 ± 3.9 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 37.6 ± 5.2 | 25.8 ± 1.6 | 25.8 ± 1.6 |
| σ(tDiff)/2 DUT, matched corr. | 42.7 ± 6.6 | 24.7 ± 1.5 | 22.4 ± 1.6 |
| σ_D − A_direct | 115.2 ± 51.3 | 1.5 ± 4.4 | -0.2 ± 5.8 |
| σ_D − A_matched | 110.1 ± 50.7 | 2.5 ± 4.3 | 3.2 ± 5.8 |
| σ_L (DUT) | 171.5 ± 53.5 | 31.9 ± 5.2 | 29.5 ± 7.4 |
| σ_R (DUT channel) | 144.6 ± 47.3 | 38.9 ± 5.2 | 34.4 ± 6.5 |
| ρ(tL,tR) DUT | 0.868 ± 0.185 | 0.035 ± 0.290 | 0.023 ± 0.451 |
| σ_L (REF) | 51.8 ± 6.8 | 40.8 ± 4.2 | 41.5 ± 4.8 |
| σ_R (REF channel) | 136.4 ± 64.0 | 37.9 ± 4.7 | 38.7 ± 5.9 |
| ρ(tL,tR) REF | 0.148 ± 0.165 | 0.138 ± 0.171 | 0.081 ± 0.215 |
| σ(tDiff)/2 REF | 69.3 ± 28.2 | 25.9 ± 1.6 | 27.2 ± 1.7 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 153.0 | 27.0 | 27.2 |
| σ_R, REF tAve (triangle) | 76.1 | 28.8 | 28.8 |
| σ_M, MCP (triangle) | 23.6 | 36.7 | 37.0 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 37.6 | 25.8 | 25.8 |
| σ(tDiff)/2 DUT, matched corr. | 42.7 | 24.7 | 22.4 |
| σ_D − A_direct | 115.4 | 1.3 | 1.4 |
| σ_D − A_matched | 110.3 | 2.3 | 4.8 |
| σ_L (DUT) | 171.9 | 33.6 | 28.2 |
| σ_R (DUT channel) | 144.6 | 37.7 | 32.9 |
| ρ(tL,tR) DUT | 0.868 | 0.039 | -0.068 |
| σ_L (REF) | 50.7 | 38.8 | 40.9 |
| σ_R (REF channel) | 136.4 | 35.7 | 39.0 |
| ρ(tL,tR) REF | 0.142 | 0.040 | 0.074 |
| σ(tDiff)/2 REF | 69.3 | 25.9 | 27.2 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 228 | 170.8 | 39.5 | 4 | 2 | 4 |
| D-M | 228 | 154.5 | 45.8 | 3 | 2 | 3 |
| R-M | 228 | 79.9 | 46.6 | 1 | 0 | 1 |
| L-M | 228 | 173.1 | 48.7 | 3 | 3 | 4 |
| Rch-M | 228 | 146.4 | 53.6 | 2 | 1 | 4 |
| rL-M | 228 | 56.8 | 55.0 | 0 | 0 | 0 |
| rR-M | 228 | 138.4 | 52.8 | 1 | 1 | 2 |
| tDiff_matched | 228 | 85.4 | 49.5 | 1 | 0 | 4 |
| tDiff_direct | 228 | 75.2 | 51.5 | 1 | 0 | 3 |
| REF_tDiff | 228 | 138.6 | 51.7 | 2 | 1 | 3 |
