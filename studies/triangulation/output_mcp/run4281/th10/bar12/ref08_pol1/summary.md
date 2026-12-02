# Run 4281, th 10, DUT bar 12, REF8 + MCP

Events: 239 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 13415). DUT/REF corrections trained on the 13176 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 188.0 ± 88.4 | 35.1 ± 3.2 | 35.8 ± 4.3 |
| σ_R, REF tAve (triangle) | 9247.8 ± 5761.4 | 31.2 ± 4.1 | 33.5 ± 5.7 |
| σ_M, MCP (triangle) | NaN | 30.6 ± 3.8 | 28.1 ± 5.6 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 48.9 ± 5.6 | 34.0 ± 2.1 | 30.8 ± 3.2 |
| σ(tDiff)/2 DUT, matched corr. | 47.3 ± 5.6 | 30.6 ± 1.9 | 30.3 ± 2.8 |
| σ_D − A_direct | 139.1 ± 85.6 | 1.1 ± 3.9 | 5.1 ± 5.5 |
| σ_D − A_matched | 140.7 ± 85.9 | 4.5 ± 3.9 | 5.5 ± 5.1 |
| σ_L (DUT) | 206.5 ± 89.6 | 50.3 ± 4.1 | 44.9 ± 5.2 |
| σ_R (DUT channel) | 180.3 ± 80.4 | 52.4 ± 4.1 | 54.0 ± 4.7 |
| ρ(tL,tR) DUT | 0.889 ± 0.353 | 0.290 ± 0.125 | 0.258 ± 0.173 |
| σ_L (REF) | 9233.1 ± 5759.7 | 41.1 ± 4.5 | 37.9 ± 6.1 |
| σ_R (REF channel) | 9262.8 ± 5753.5 | 47.6 ± 4.6 | 47.2 ± 6.1 |
| ρ(tL,tR) REF | 1.000 ± 0.328 | -0.028 ± 0.196 | -0.037 ± 0.369 |
| σ(tDiff)/2 REF | 56.0 ± 10.0 | 31.9 ± 2.1 | 30.8 ± 2.9 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 192.3 | 36.5 | 37.7 |
| σ_R, REF tAve (triangle) | 9247.7 | 29.6 | 31.3 |
| σ_M, MCP (triangle) | NaN | 30.7 | 28.2 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 48.9 | 34.0 | 30.8 |
| σ(tDiff)/2 DUT, matched corr. | 47.3 | 30.6 | 30.3 |
| σ_D − A_direct | 143.4 | 2.5 | 7.0 |
| σ_D − A_matched | 145.0 | 5.9 | 7.4 |
| σ_L (DUT) | 210.1 | 46.6 | 42.7 |
| σ_R (DUT channel) | 185.1 | 52.9 | 53.9 |
| ρ(tL,tR) DUT | 0.893 | 0.249 | 0.229 |
| σ_L (REF) | 9233.0 | 38.6 | 35.9 |
| σ_R (REF channel) | 9262.7 | 44.9 | 44.3 |
| ρ(tL,tR) REF | 1.000 | -0.161 | -0.173 |
| σ(tDiff)/2 REF | 56.0 | 31.9 | 30.8 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 239 | 9249.7 | 47.0 | 5 | 3 | 5 |
| D-M | 239 | 128.7 | 46.6 | 2 | 1 | 2 |
| R-M | 239 | 9246.8 | 43.7 | 3 | 2 | 3 |
| L-M | 239 | 154.4 | 58.8 | 2 | 1 | 2 |
| Rch-M | 239 | 117.1 | 60.6 | 1 | 1 | 2 |
| rL-M | 239 | 9232.1 | 51.2 | 3 | 1 | 3 |
| rR-M | 239 | 9261.8 | 56.6 | 3 | 3 | 5 |
| tDiff_matched | 239 | 94.5 | 61.2 | 1 | 0 | 5 |
| tDiff_direct | 239 | 97.9 | 68.0 | 1 | 0 | 3 |
| REF_tDiff | 239 | 111.9 | 63.7 | 2 | 1 | 6 |
