# Run 4281, th 10, DUT bar 14, REF9 + MCP

Events: 128 with an unsaturated, in-time MCP pulse, amplitude > 100 ADC (DUT-REF sample 9285). DUT/REF corrections trained on the 9157 events without MCP; MCP correction 2-fold cross-fit. Walk pol1 (MCP quad, Method A tDiff pol3), phase bins 10 (MCP 5). Bootstrap 200 (retrain=True). Values in ps.

## Nominal (DUT/REF: disjoint training, MCP: k-fold)

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 819.2 ± 467.4 | 37.1 ± 7.0 | 30.5 ± 8.7 |
| σ_R, REF tAve (triangle) | 8293.1 ± 3625.6 | 41.5 ± 6.9 | 40.9 ± 8.5 |
| σ_M, MCP (triangle) | NaN | 44.8 ± 6.8 | 45.0 ± 8.1 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 48.3 ± 4.5 | 35.3 ± 3.2 | 30.8 ± 3.5 |
| σ(tDiff)/2 DUT, matched corr. | 50.8 ± 5.0 | 37.5 ± 3.5 | 30.3 ± 4.7 |
| σ_D − A_direct | 770.8 ± 467.6 | 1.8 ± 7.4 | -0.3 ± 9.6 |
| σ_D − A_matched | 768.4 ± 467.6 | -0.4 ± 7.7 | 0.2 ± 10.4 |
| σ_L (DUT) | 819.9 ± 466.6 | 47.2 ± 8.4 | 47.8 ± 10.3 |
| σ_R (DUT channel) | 821.6 ± 460.6 | 57.2 ± 7.9 | 48.9 ± 9.9 |
| ρ(tL,tR) DUT | 0.992 ± 0.303 | -0.023 ± 0.296 | 0.215 ± 0.416 |
| σ_L (REF) | 8273.1 ± 3610.5 | 56.7 ± 8.6 | 49.5 ± 8.6 |
| σ_R (REF channel) | 8313.6 ± 3631.4 | 59.1 ± 8.0 | 57.8 ± 8.1 |
| ρ(tL,tR) REF | 1.000 ± 0.225 | 0.389 ± 0.147 | 0.447 ± 0.188 |
| σ(tDiff)/2 REF | 66.6 ± 9.8 | 32.0 ± 3.2 | 28.4 ± 2.7 |

## Cross-check: MCP correction in-sample

| quantity | RMS | σ_eff | Gaussian core |
|---|---|---|---|
| σ_D, DUT tAve (triangle) | 819.2 | 38.0 | 31.3 |
| σ_R, REF tAve (triangle) | 8293.1 | 40.7 | 40.3 |
| σ_M, MCP (triangle) | NaN | 38.7 | 40.4 |
| σ(tDiff)/2 DUT, direct corr. (Method A) | 48.3 | 35.3 | 30.8 |
| σ(tDiff)/2 DUT, matched corr. | 50.8 | 37.5 | 30.3 |
| σ_D − A_direct | 770.9 | 2.7 | 0.5 |
| σ_D − A_matched | 768.4 | 0.5 | 1.0 |
| σ_L (DUT) | 820.0 | 49.2 | 47.0 |
| σ_R (DUT channel) | 821.6 | 62.0 | 51.8 |
| ρ(tL,tR) DUT | 0.992 | 0.106 | 0.251 |
| σ_L (REF) | 8273.1 | 61.7 | 51.6 |
| σ_R (REF channel) | 8313.5 | 57.8 | 55.5 |
| ρ(tL,tR) REF | 1.000 | 0.427 | 0.439 |
| σ(tDiff)/2 REF | 66.6 | 32.0 | 28.4 |

## Outliers (relative to median)

| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |
|---|---|---|---|---|---|---|
| D-R | 128 | 8333.5 | 55.7 | 5 | 2 | 8 |
| D-M | 128 | 176.2 | 58.2 | 3 | 1 | 3 |
| R-M | 128 | 8254.4 | 61.1 | 3 | 2 | 6 |
| L-M | 128 | 179.7 | 65.1 | 3 | 1 | 3 |
| Rch-M | 128 | 187.0 | 72.6 | 2 | 1 | 3 |
| rL-M | 128 | 8234.4 | 72.3 | 3 | 3 | 3 |
| rR-M | 128 | 8275.0 | 74.2 | 4 | 2 | 6 |
| tDiff_matched | 128 | 101.5 | 75.0 | 0 | 0 | 1 |
| tDiff_direct | 128 | 96.7 | 70.6 | 0 | 0 | 1 |
| REF_tDiff | 128 | 133.3 | 64.0 | 2 | 0 | 7 |
