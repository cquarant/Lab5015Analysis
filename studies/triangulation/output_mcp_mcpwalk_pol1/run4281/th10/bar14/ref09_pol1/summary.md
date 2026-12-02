# Run 4281, th 10, DUT bar 14, REF9 + MCP

Events: 128 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 9285). DUT/REF corrections trained on the 9157 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP pol1, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 822.6 ± 468.6 | 34.6 ± 7.5 | 32.3 ± 8.4 |
| σ_R, REF tAve (triangle) | 8292.8 ± 3625.3 | 43.6 ± 7.9 | 39.5 ± 8.5 |
| σ_M, MCP (triangle) | NaN | 54.1 ± 7.1 | 52.9 ± 7.7 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 48.3 ± 4.5 | 35.3 ± 3.2 | 30.8 ± 3.5 |
| σ(tDiff)/2 DUT, matched corr. | 50.8 ± 5.0 | 37.5 ± 3.5 | 30.3 ± 4.7 |
| σ_D − A_direct | 774.3 ± 469.0 | -0.7 ± 7.9 | 1.5 ± 9.3 |
| σ_D − A_matched | 771.9 ± 469.0 | -2.9 ± 8.2 | 2.0 ± 10.0 |
| σ_L (DUT) | 823.8 ± 468.9 | 46.1 ± 10.1 | 37.0 ± 12.1 |
| σ_R (DUT channel) | 824.6 ± 463.3 | 51.8 ± 8.7 | 40.1 ± 11.3 |
| ρ(tL,tR) DUT | 0.992 ± 0.380 | -0.170 ± 0.338 | -0.234 ± 0.990 |
| σ_L (REF) | 8272.9 ± 3610.3 | 62.6 ± 9.6 | 46.1 ± 9.0 |
| σ_R (REF channel) | 8313.1 ± 3631.1 | 67.6 ± 8.1 | 54.6 ± 8.3 |
| ρ(tL,tR) REF | 1.000 ± 0.218 | 0.518 ± 0.153 | 0.373 ± 0.217 |
| σ(tDiff)/2 REF | 66.6 ± 9.8 | 32.0 ± 3.2 | 28.4 ± 2.7 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 814.2 | 39.8 | 35.1 |
| σ_R, REF tAve (triangle) | 8293.6 | 39.0 | 37.0 |
| σ_M, MCP (triangle) | NaN | 41.2 | 40.4 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 48.3 | 35.3 | 30.8 |
| σ(tDiff)/2 DUT, matched corr. | 50.8 | 37.5 | 30.3 |
| σ_D − A_direct | 765.9 | 4.5 | 4.3 |
| σ_D − A_matched | 763.5 | 2.3 | 4.8 |
| σ_L (DUT) | 815.0 | 41.9 | 41.3 |
| σ_R (DUT channel) | 816.7 | 64.3 | 53.6 |
| ρ(tL,tR) DUT | 0.992 | 0.050 | 0.205 |
| σ_L (REF) | 8273.6 | 61.0 | 50.5 |
| σ_R (REF channel) | 8314.0 | 65.7 | 57.1 |
| ρ(tL,tR) REF | 1.000 | 0.491 | 0.448 |
| σ(tDiff)/2 REF | 66.6 | 32.0 | 28.4 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 128 | 8333.5 | 55.7 | 5 | 2 | 8 |
| D-M | 128 | 175.5 | 64.2 | 2 | 1 | 2 |
| R-M | 128 | 8253.7 | 69.5 | 3 | 2 | 5 |
| L-M | 128 | 180.9 | 71.1 | 2 | 1 | 3 |
| Rch-M | 128 | 184.5 | 74.9 | 2 | 1 | 2 |
| rL-M | 128 | 8233.7 | 82.7 | 3 | 3 | 3 |
| rR-M | 128 | 8274.2 | 86.6 | 4 | 2 | 4 |
| tDiff_matched | 128 | 101.5 | 75.0 | 0 | 0 | 1 |
| tDiff_direct | 128 | 96.7 | 70.6 | 0 | 0 | 1 |
| REF_tDiff | 128 | 133.3 | 64.0 | 2 | 0 | 7 |
