# Run 4281, th 10, DUT bar 12, REF8 + MCP

Events: 239 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 13415). DUT/REF corrections trained on the 13176 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 235.7 ± 97.9 | 36.9 ± 3.3 | 37.9 ± 4.4 |
| σ_R, REF tAve (triangle) | 9246.7 ± 5761.2 | 29.0 ± 4.1 | 31.0 ± 6.1 |
| σ_M, MCP (triangle) | NaN | 32.1 ± 3.9 | 31.2 ± 5.4 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 48.9 ± 5.6 | 34.0 ± 2.1 | 30.8 ± 3.2 |
| σ(tDiff)/2 DUT, matched corr. | 47.3 ± 5.6 | 30.6 ± 1.9 | 30.3 ± 2.8 |
| σ_D − A_direct | 186.7 ± 95.4 | 2.9 ± 3.9 | 7.2 ± 5.5 |
| σ_D − A_matched | 188.4 ± 95.7 | 6.3 ± 3.9 | 7.6 ± 5.2 |
| σ_L (DUT) | 250.5 ± 97.5 | 47.0 ± 4.2 | 44.2 ± 5.3 |
| σ_R (DUT channel) | 229.8 ± 91.2 | 53.6 ± 3.8 | 52.6 ± 4.5 |
| ρ(tL,tR) DUT | 0.926 ± 0.333 | 0.266 ± 0.121 | 0.224 ± 0.174 |
| σ_L (REF) | 9232.0 ± 5759.1 | 39.0 ± 4.7 | 36.2 ± 6.3 |
| σ_R (REF channel) | 9261.7 ± 5753.5 | 44.5 ± 4.7 | 46.0 ± 6.1 |
| ρ(tL,tR) REF | 1.000 ± 0.333 | -0.163 ± 0.206 | -0.109 ± 0.371 |
| σ(tDiff)/2 REF | 56.0 ± 10.0 | 31.9 ± 2.1 | 30.8 ± 2.9 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 226.4 | 37.2 | 38.6 |
| σ_R, REF tAve (triangle) | 9246.9 | 28.8 | 30.2 |
| σ_M, MCP (triangle) | NaN | 31.4 | 29.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 48.9 | 34.0 | 30.8 |
| σ(tDiff)/2 DUT, matched corr. | 47.3 | 30.6 | 30.3 |
| σ_D − A_direct | 177.5 | 3.1 | 7.8 |
| σ_D − A_matched | 179.1 | 6.5 | 8.3 |
| σ_L (DUT) | 241.6 | 46.4 | 43.0 |
| σ_R (DUT channel) | 220.5 | 53.3 | 54.7 |
| ρ(tL,tR) DUT | 0.920 | 0.253 | 0.247 |
| σ_L (REF) | 9232.3 | 37.2 | 37.2 |
| σ_R (REF channel) | 9261.9 | 45.8 | 46.2 |
| ρ(tL,tR) REF | 1.000 | -0.173 | -0.080 |
| σ(tDiff)/2 REF | 56.0 | 31.9 | 30.8 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 239 | 9249.7 | 47.0 | 5 | 3 | 5 |
| D-M | 239 | 129.2 | 48.9 | 2 | 1 | 2 |
| R-M | 239 | 9244.6 | 43.3 | 3 | 2 | 3 |
| L-M | 239 | 154.6 | 56.9 | 2 | 1 | 3 |
| Rch-M | 239 | 118.2 | 62.5 | 1 | 1 | 2 |
| rL-M | 239 | 9229.9 | 50.5 | 3 | 1 | 3 |
| rR-M | 239 | 9259.6 | 54.9 | 3 | 3 | 5 |
| tDiff_matched | 239 | 94.5 | 61.2 | 1 | 0 | 5 |
| tDiff_direct | 239 | 97.9 | 68.0 | 1 | 0 | 3 |
| REF_tDiff | 239 | 111.9 | 63.7 | 2 | 1 | 6 |
