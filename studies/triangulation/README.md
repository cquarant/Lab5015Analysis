# Three-detector triangulation of the DUT time resolution

This study measures the DUT bar average-time resolution σ_D **without using tL−tR**. It uses events where the same DUT hit is in coincidence with two REF bars, R1 and R2. It then compares σ_D with Method A, σ(tL−tR)/2, on exactly the same events.

The existing repo scripts are imported read-only and never modified. Background on why the legacy Method B can't differ from Method A is in `../method_comparison/NOTES.md`.

## Files

| file | content |
|---|---|
| `cfg/run<RUN>.cfg` | step1 cfg of runs 4194, 4257, 4281, 4291 (copies of the production `withref.cfg`), input of `preliminary_selection.py` |
| `preliminary_selection.py` | first stage: TOFHIR reco files → per-group `.npz`, with the `moduleCharacterization_step1` selections (see below) |
| `triangulation.py` | analysis + command-line interface (run, bars, REF pairs, walk degree, …) |
| `corrections.py` | `ChannelCorrection`: per-channel time walk polN(E) + binned phase lookup, robust fits; reusable by other analyses (`python3 corrections.py` runs a self-check) |
| `tri_io.py` | input: reads the `preliminary_selection.py` files; for the runs that have it, attaches the archived production corrections (cross-check b) |
| `replot_corrections.py`, `tail_diagnostic.py` | small diagnostics (run 4281, bar 7), on the same inputs |
| `output/` | default output directory (see below) |
| `run_pipeline.py`, `submit_groups.py`, `energy_calibration.py`, `mcp_reco.py`, `calib_dutref.py`, `calib_mcp.py`, `mcp_triangulation.py`, `cfg/G*.cfg` | analysis with the MCP and of groups of runs: see *Triangulation with the MCP*, with the launch instructions in *How to run* |

## Environment

Tested on lxplus9 (AlmaLinux 9) with the system Python 3.9.25, ROOT 6.40.04 (PyROOT), numpy 1.23.5, scipy 1.9.3 and matplotlib 3.4.3. These are the defaults of `python3` on lxplus; no setup script is needed.

ROOT is needed by `preliminary_selection.py`. `triangulation.py` needs it only the first time the archive of a sample is read (cross-check b): a dictionary for `ModuleEventWithRefClass` is built from `interface/AnalysisUtils.h` into `<cache>/root_dictionary`, and the joined archive is cached as `.npz`. The script forces single-threaded BLAS: the many small fits are slower with threads.

## First stage: preliminary selection, reco → npz (`preliminary_selection.py`)

The real starting point of the study is the TOFHIR reco data, `/eos/cms/store/group/dpg_mtd/comm_mtd/TB/MTDTB_H8_Sep2025/TOFHIR/reco/<run>/*_e.root`. `preliminary_selection.py` reads them in one pass (for all REF bars at once) and applies the selections of `main/moduleCharacterization_step1.cpp`. It writes one file per REF bar, DUT bar and threshold:

```
<output>/<label>/refNN/barBB_Vov3.00_thTT.npz      <label> = run number, or runs joined by _ for a merge (4281_4282)
```

**Runs and merging.** The runs come from the `runs` key of the cfg: `runs 4281` for one run, `runs 4281 4282 4283` (or `4281,4282`, or a range `4281-4283`, as in step1) to analyse several runs together. The reco files of all the runs are chained in one pass, as step1 does with a list of runs. The REF and DUT energy windows (cuts 4 and 9) are then fitted on the merged spectra, and the output is a single merged sample. The calibrations of the cfg are applied to all the runs, so merge only runs with the same DUT module and configuration. Every event keeps its `run`.

Each file holds the events of the step1 tree `data_barBBL-R_Vov3.00_thTT` of that REF bar that also pass the extra cuts below (7–9).
Since 2026-12-03 the REF and DUT energy windows are **not** applied when writing (the energy correction of `calib_energy.py` needs the
uncut spectra): `tri_io.load_sample` applies them on reading, after the correction; on the older npz it is a no-op. New branches, DUT and
REF (`r` prefix): `qT1L qT1R` (calibrated phase, cycles), `t1cL t1cR` (t1coarse), `qcL qcR` (qcoarse), `tacL tacR`. Contents: `tL tR` (raw DUT times, also as `keys`), `eL eR` (intercalibrated energies), `phL phR` (t1fine), `totL totR`, the same for the REF bar (`rtL rtR reL reR rphL rphR rtotL rtotR`), the reco chain `entry` (unique event id, also across merged runs: `triangulation.py` matches the two REF samples on it), the `run` of each event, and `runs ref bar vov th ref_energy_window dut_energy_window dut_ch ref_ch` (TOFHIR channels).

```bash
# run 4281, all REF bars (4 5 7 8 9 10 11 12)
python3 preliminary_selection.py --cfg cfg/run4281.cfg
# another run, only some REF bars, and an event-by-event check against the production step1.root
python3 preliminary_selection.py --cfg cfg/run4257.cfg --refs 8 9 --compare
# merge: a cfg with 'runs 4281 4282 4283' -> <output>/4281_4282_4283/
python3 preliminary_selection.py --cfg cfg/my_merge.cfg
```

| option | default | meaning |
|---|---|---|
| `--refs` | 4 5 7 8 9 10 11 12 | REF bars used as coincidence bar |
| `--vov` | `vov` of the cfg | OV selection |
| `--cfg` | **required** | step1 cfg (`cfg/run<RUN>.cfg`). It sets the runs to analyse. Only `label`, `runs`, `vov`, `channelMapping`, `DUTasic`, `REFasic`, `discCalibration`, `interCalibration`, `interCalibration_ref`, `minEnergiesFileName`, `Vov`, `energyMins` are read. The other keys (REF channels, output paths) are ignored |
| `--reco` | the EOS reco folder above | fixed, change only if the data move |
| `--output` | `/eos/home-c/cquarant/TB_Sept2025_Studies4DN/tofhir_reco_skimmed` | output folder (`tri_io.NPZ`) |
| `--plotdir` | `/eos/home-c/cquarant/www/studies_triangulation` | plot root (`tri_io.WWW`); plots go to `<plotdir>/<label>/preselection/refNN/` |
| `--compare` | off | compare every group, field by field, with `<production>/<run>/refNN/step1.root` after cuts 7–9 (cut 9 with the range stored in `refCharacterization.root`, and the fitted range is checked against it); exit code 1 on any difference. Single run only (skipped for a merge) |
| `--production` | `/afs/cern.ch/work/c/cquarant/btl_multiref_selected_20261124/production_final` | used only by `--compare` |

For a new run, copy one of the `cfg/run<RUN>.cfg` files, then set `runs`, the disc calibration (`config_NN.00`) and the DUT intercalibration file of that run's module.

Run 4281, all 8 REF bars: about 7 min including `--compare` and the plots (about 3.5 min without the plots), 2.9 GB RAM, 430 MB of npz and 22 MB of plots. With `--compare`, every group of run 4281 is identical to the production `step1.root`, and the fitted REF energy windows match the step1 log.

**Plots.** For every REF sample, in `<plotdir>/<label>/preselection/refNN/` (a separate folder per run or merge label), browsable at https://cquarant.webtest.cern.ch/studies_triangulation/ (the gallery `index.php` of `www` is copied into each folder):
- `refNN_energy_tot.png`: the REF bar, one row per threshold. Columns: ⟨E_REF⟩ spectrum with the Landau fit and the REF energy window (cut 4), ToT L/R, ToT vs energy for L and R.
- `dut_energy_thTT.png`: the 16 DUT bars. ⟨E_DUT⟩ spectrum of the step1 events (the fit input) and of the selected events, with the Landau fit and the energyBin01 range (cut 9).
- `dut_tot_thTT.png`: the 16 DUT bars, ToT L and R.
- `dut_tot_vs_energy_thTT.png`: the 16 DUT bars, ToT vs energy for L and R (32 panels).

Except where "selected" is written, the plots show the step1-level events; dashed lines mark the cuts.

**Selections (step1, TB mode, `Coincidence status yes`, `vetoOtherBars 1`, `useTrackInfo 0`)**
1. OV: only reco files whose first entry has `step1` = 3.0, and only entries with `step1` = 3.0. The threshold is `vth1`, decoded from `step2`.
2. REF bar: both REF channels (L, R on the REF ASIC) must have a hit.
3. REF-array shower veto: at most 3 REF bars with both channels, 0.001·ToT in (−10, 100) ns and raw ⟨E⟩ > 0.
4. REF energy window, per threshold: ⟨E_REF⟩ = (E_L+E_R)/2 (REF intercalibration at Vov 3, th 10) must be in [0.7·MPV, 950]. The MPV comes from a Landau fit in [0.7, 1.5]×peak of the ⟨E_REF⟩ spectrum of the events passing 1–3 (peak searched in 200–900; MPV ≤ 20 → lower edge 20).
5. DUT-array shower veto: at most 3 DUT bars with both channels, ToT in (−10, 100) ns and intercalibrated E_L, E_R > 0.
6. DUT bar: both channels with a hit, ToT in (−10, 50) ns, and threshold zero (disc calibration, T1) + vth ≤ 63 on both channels.

**Extra cuts, after step1** (from refCharacterization and the timing-closure `PassSelection`; functions `extra_cuts`, `dut_window`):

7. ToT in [0, 25] ns on all four channels (DUT L, R and REF L, R).
8. Valid DUT energy: E_L and E_R finite, and E_R ≠ 0 (E_L/E_R is the variable of the tDiff correction).
9. DUT energy range (`energyBin01`, from `main/refCharacterization.cpp`): ⟨E_DUT⟩ = (E_L+E_R)/2 in [MPV − 2·|width|, 940). Computed per REF bar, DUT bar and threshold:
   - Landau fit of the ⟨E_DUT⟩ spectrum of the step1 events (512 bins, 0–1024), in two passes.
   - First pass in [0.65, 2.5]×peak. Second pass in [max(MPV − 2·|width|, minE), min(2.5·MPV, 940)].
   - If the fit is unusable, the lower edge is minE.
   - minE is the per-bar value of `Cuts.minEnergiesFileName` in the cfg (100 ADC for most bars).
   - Example: run 4281, bar 7, th 10 → [303.9, 940) with REF8.

Not applied, unlike `PassSelection`: |DUT−REF residual| < 5 ns. For run 4281, bar 7, th 10, the events that are not in the archived `flat_final` files (91 for REF8, 80 for REF9) are exactly those that fail this cut.

## Inputs of `triangulation.py` (defaults)

- `--npz /eos/home-c/cquarant/TB_Sept2025_Studies4DN/tofhir_reco_skimmed`: the output of `preliminary_selection.py` (first run it for the run you want). This is the only input of the nominal analysis. Apart from the reco files and the energy intercalibration factors (in the cfg), the analysis needs nothing from the earlier production: every time correction is re-derived here.
- Archive, for cross-check (b) only, runs 4194, 4257, 4281, 4291:
  - `--flat /afs/cern.ch/work/c/cquarant/btl_multiref_selected_20261124/flat_final`: `<run>/refNN/barBB_Vov3.00_thTT_energyBin01.npz`, production `PassSelection` events with the archived corrected residuals;
  - `--production /afs/cern.ch/work/c/cquarant/btl_multiref_selected_20261124/production_final`: `<run>/refNN/refCharacterization.root`, archived walk-corrected REF times.
  - The archive is joined on the raw DUT timestamp pair. Every archived event must be found in the npz file, with identical raw values, otherwise the script stops. Cross-check (b) uses the triangle events present in the archive of both REF samples (their number is in the summary). Where the archive does not exist, or with `--no-archive`, (b) is skipped.

**Corrections in the archive (used only for cross-check b):**
- REF walk: pol1 vs REF energy. It is fitted on DUT bar 7 events against the raw DUT tAve, and applied to all DUT bars.
- DUT per-channel walk: pol1 vs eL and eR.
- DUT phase: 50-bin profile lookup.
- tDiff walk: pol1 vs eL/eR, plus a mean-phase profile.
- All of these are fitted in-sample, separately for each REF sample.

## Commands

From `studies/triangulation/`:

```bash
# Nominal test: run 4281, th 10, DUT bar 7, REF8+REF9, plus two alternative REF pairs
python3 triangulation.py --run 4281 --threshold 10 --bars 7 --ref-pairs 8,9 7,8 7,9 --bootstrap 500

# Time walk pol2 / pol3 instead of pol1 (applied to all channels; the Method A tDiff correction is always pol3)
python3 triangulation.py --run 4281 --threshold 10 --bars 7 --ref-pairs 8,9 --walk-degree 2

# Several DUT bars (each analysed separately), REF pair chosen automatically per bar
python3 triangulation.py --run 4257 --threshold 10 --bars 5 6 7 8 --ref-pairs auto

# Quick look: fixed corrections in the bootstrap, fewer replicates
python3 triangulation.py --bars 7 --ref-pairs 8,9 --bootstrap 100 --no-boot-train
```

The coincidence counts for every available REF bar, and the largest pairwise overlaps (the triangle sample sizes), are always printed and written to `coincidence_counts.csv`. `auto` picks the two REF bars with the most coincidences, as requested. The best *triangle* pair (largest overlap) can be different; for bar 7 it is REF7+REF8, with 871 events vs 803 for REF8+REF9.

| option | default | meaning |
|---|---|---|
| `--run`, `--threshold`, `--vov` | 4281, 10, 3.0 | DUT group; `--run` is a run or a merge label (`4281_4282`); a merge has no archive, so cross-check (b) is skipped |
| `--bars` | 7 | one or more DUT bars, analysed separately |
| `--ref-pairs` | `8,9` | one or more pairs `a,b`, or `auto` |
| `--walk-degree` | 1 | time-walk polynomial degree: 1, 2 or 3 (not used for the Method A tDiff, always pol3) |
| `--phase-bins` | 10 | bins of the phase correction (0 = none) |
| `--n-iter` | 3 | DUT↔REF correction iterations |
| `--bootstrap` | 500 | replicates |
| `--no-boot-train` | off | do not refit the corrections in each replicate |
| `--core-window` | 2.0 | Gaussian core window, ±N σ |
| `--outlier-cut` | 0 (off) | drop triangle events beyond N σ_eff in any pair difference |
| `--min-events` | 100 | skip pairs with fewer triangle events |
| `--npz`, `--flat`, `--production` | see Inputs | input and archive paths |
| `--no-archive` | off | skip cross-check (b) |
| `--output`, `--cache` | `./output`, `<output>/cache` | paths |

Runtime is about 4 minutes per REF pair with 500 replicates and refitting (single core).

## Method

**Samples.** S_k = accepted events of REF sample k. Triangle events T = S_1 ∩ S_2, matched on the raw DUT timestamps. Training events = (S_1 ∖ T) ∪ (S_2 ∖ T): disjoint from T, with about 15k events each.

**Corrections, re-derived on the training events only:**
- Each of the six channels (DUT L/R, R1 L/R, R2 L/R) gets a time walk polN(own energy), fitted unbinned with 3·MAD trimming. Energies are clipped to the 0.5–99.5 % training range.
- Each channel also gets a binned phase lookup: 10 equal-width bins over the 0.5–99.5 % phase range, with the trimmed mean of the residual per bin. Bins with < 20 events get no correction, so there is no empty-bin shift.
- The REF channels are fitted against the corrected DUT tAve. The DUT channels are fitted against the corrected average of their REF, after removing the per-REF offset. This is iterated 3 times.
- The tDiff correction for Method A follows the production scheme, but it is always a pol3 (`TDIFF_DEGREE`), whatever `--walk-degree` is: pol3(eL/eR), then a phase lookup vs (phL+phR)/2, fitted on tL−tR.

These fitting procedures differ from the production ones (unbinned trimmed fit instead of `TProfile` + pol1, and 10 instead of 50 phase bins). The equations being solved are the same.

**Triangle**, with V = variance under a given metric, D = (tL^c + tR^c)/2, and R_k = (tL^c_k + tR^c_k)/2:

```
σ_D²  = [V(D−R1) + V(D−R2) − V(R1−R2)]/2
σ_R1² = [V(D−R1) + V(R1−R2) − V(D−R2)]/2
σ_R2² = [V(D−R2) + V(R1−R2) − V(D−R1)]/2
```

The assumption is that D, R1 and R2 are mutually uncorrelated. tL−tR is not used.

**Channel decomposition**, with σ_Rk from the triangle, averaged over k = 1, 2:

```
σ_L²     = <V(tL^c − R_k) − σ_Rk²>
σ_Rch²   = <V(tR^c − R_k) − σ_Rk²>
cov(L,R) = [σ_L² + σ_Rch² − V(tL^c − tR^c)]/2
ρ        = cov/(σ_L σ_Rch)
```

The same decomposition, with D as the third detector, gives ρ for each REF bar's own L/R channels.

**Comparison.**
- Method A is computed both ways: `A_direct` = σ(tDiff with the direct eL/eR + mean-phase correction)/2, and `A_matched` = σ(tL^c − tR^c)/2.
- `delta_* = σ_D − A_*`, with z = delta / bootstrap SD, and a two-sided bootstrap p-value.
- Ratio check: σ_D/A_matched vs √((1+ρ)/(1−ρ)). With exact variances and σ_L = σ_Rch this is an algebraic identity, not an independent test. The general form, `pred_ratio_general`, is exact for any σ_L, σ_Rch. The physics information is therefore the measured ρ itself: ρ ≠ 0 ⇔ σ_D ≠ A_matched.

**Metrics.** Each variance V is computed in three ways:
- `rms`: the sample variance, including tails;
- `eff`: σ_eff², the half-width of the shortest 68.27 % interval;
- `core`: a self-consistent Gaussian core. The mean and the truncation-corrected variance inside μ ± 2σ are iterated to convergence. For Gaussian data this is equivalent to a Gaussian fit in ±2σ, without binning.

The residual plots also show a binned χ² Gaussian fit in the same window as a check.

**Uncertainties.**
- Each replicate resamples whole triangle events, so all differences stay correlated.
- It also resamples the training events and refits all corrections. Use `--no-boot-train` to freeze them.
- Central value = nominal sample. Error = bootstrap SD. The 16/84 % percentiles and the fraction of non-finite replicates are also given.
- A negative variance combination gives **NaN**, is listed in `negative_variance_flags`, and is never clamped.

**Cross-checks** (same tables):
- (a) **two-fold inside the triangle sample**: train on one half, evaluate on the other, then swap;
- (b) **archived in-sample production corrections** (only runs with the archive, on the triangle events present in it). Here the DUT correction differs between the two REF samples; its event-by-event RMS mismatch is reported.

## Outputs

`output/run<RUN>/th<TH>/`:
- `summary_pol<N>.csv`: one row per bar × REF pair × metric, with every number and its bootstrap error.
- `bar<BB>/coincidence_counts.csv`: events per REF bar, and pairwise overlaps.
- `bar<BB>/ref<a>_ref<b>_pol<N>/`:
  - `summary.md`: results tables (nominal + both cross-checks), outlier table, hardware flags;
  - `results.json`: everything, including the variances in ps², outlier counts, archived invalid-phase counts, settings and runtime;
  - `residuals.png`, `residuals_logy.png`: triangle-event distributions of D−R1, D−R2, R1−R2, tL−R1, tR−R1, the matched and direct tDiff, and each REF's own L−R. Each panel shows the Gaussian core (red curve), its window (shaded), and RMS, σ_eff, core σ and the binned fit;
  - `bootstrap.png`: bootstrap distributions of σ_D, A_direct, A_matched, the two differences, ρ, σ_R1, σ_R2, REF ρ, σ_L and σ_Rch, for all three metrics;
  - `corrections.png`: fit input data (2D histograms), trimmed-mean profiles and fitted walk curves and phase lookups. To redraw it without the bootstrap: `python3 replot_corrections.py output <a> <b> <deg>`;
  - `bootstrap_replicates.npz`: all replicate values (`<metric>__<quantity>`).
- `output/logs/`: console logs. `output/cache/`: joined archive events and the ROOT dictionary (safe to delete).

## Caveats

- **Biased subsample.** Triangle events are about 5 % of each REF sample. Their REF energies are higher (median ≈ 355 vs 280 ADC), and the DUT−REF tails are much larger. The overlaps also include REF pairs up to 8 bars apart. These are probably showers or multi-particle events, not one track crossing two bars. The absolute resolutions apply to this subsample. The A vs B comparison is valid because both are computed on the same events.
- **Shared ASIC.** All REF bars are on one TOFHIR ASIC (4); the DUT is on ASIC 7. Noise common to R1 and R2 cancels in R1−R2. It shifts σ_D² by +cov(R1,R2), and σ_R1² and σ_R2² each by −cov(R1,R2). The flag is printed. Terms common to *all* channels (board clock) cancel everywhere and can't be measured.
- **Only RMS is additive.** The triangle algebra and the ratio identity hold exactly only for true variances (`rms`). σ_eff and the Gaussian core are not additive for non-Gaussian distributions. Their triangle is an approximation, and their ρ and ratio check are not mutually consistent: the table shows this directly.
- **RMS errors.** With ns-scale outliers in the sample, the RMS bootstrap distributions are broad and multi-peaked. Their SD and z are not meaningful. Use `--outlier-cut 5` for a usable RMS result (example output in `output_outliercut5/`).
- **Two-fold cross-check.** It trains on about 400 events, and its bootstrap keeps those corrections fixed. Its errors are therefore underestimated, and it is less reliable than the nominal disjoint training.
- The tilt (52°) was the same for the whole test beam and is not treated.

## Status and conclusions (run 4281, th 10, DUT bar 7) — 2026-11-25

The Method A tDiff correction was polN(eL/eR) with the N of each row (pol3 is used since 2026-11-30). These numbers were obtained with the old inputs (`flat_final` events, i.e. with the `energyBin01` and 5 ns cuts); they have not been redone on the `preliminary_selection.py` samples.

Scope kept to one run, one threshold, one DUT bar. Nominal pair REF8+REF9 (803 triangle events), pol1, 500 bootstrap replicates with refitting; REF7+REF8 and REF7+REF9 as alternatives. Values in ps.

| REF pair, walk | metric | σ_D (triangle) | A_direct = σ(tDiff)/2 | σ_D − A_direct |
|---|---|---|---|---|
| 8+9, pol1 | σ_eff | 43.6 ± 2.8 | 42.7 ± 1.8 | +0.9 ± 3.2 |
| 8+9, pol1 | core | 38.8 ± 3.6 | 35.8 ± 2.2 | +2.9 ± 4.2 |
| 8+9, pol2 | σ_eff | 40.5 ± 3.2 | 42.4 ± 1.9 | −1.9 ± 3.5 |
| 8+9, pol3 | σ_eff | 41.3 ± 3.2 | 41.6 ± 1.7 | −0.3 ± 3.4 |
| 8+9, pol1, cut 5σ_eff | RMS | 40.8 ± 3.1 | 50.7 ± 1.9 | −9.9 ± 3.4 |
| 7+9, pol1 | σ_eff | 48.2 ± 3.8 | 43.6 ± 2.4 | +4.6 ± 4.3 |
| 7+8, pol1 | σ_eff | 35.5 ± 5.5 | 46.6 ± 1.8 | −11.1 ± 5.7 |

1. **The 1 DUT + 2 REF triangle works.** It gives a finite, stable σ_D with no tL−tR input. The precision is about ±3 ps from about 800 events. The result does not depend on the walk degree (pol1/2/3 agree within 3 ps).
2. **On the Gaussian core / σ_eff, it agrees with Method A** for REF8+REF9, within 1σ: ρ(tL,tR) ≈ 0.0–0.2, consistent with zero.
3. **Raw RMS is unusable.** ns-scale outliers (about 5 % of triangle events) make V(D−R) and V(R1−R2) huge, and σ_D ≈ 150 ± 50. Use `--outlier-cut 5`.
4. **After the cut, RMS σ_D is about 10 ps *below* σ(tDiff)/2 (ρ = −0.37).** `tail_diagnostic.py` explains this. 32/745 events still sit at tDiff ≈ ±300–400 ps:
   - In these events tL and tR shift in opposite directions: corr(L−R̄, R−R̄) = −0.53, against +0.11 in the core.
   - The shift cancels in tAve: rms(D−R̄) is 89 ps here, against a tDiff/2 of 151 ps.
   - They correlate with log(eL/eR), which is wider in the tails. corr(tDiff, log eL/eR) = −0.67 for the matched correction and −0.37 for the direct one.

   This is the signature of a hit-position (light-sharing) effect along the bar that the pol(eL/eR) tDiff correction does not fully remove. It inflates σ(tDiff)/2 but not tAve. The triangle is insensitive to it by construction. This is the main argument for the method.
5. **Open: REF7+REF8 is low.** σ_D is 28–35, against A ≈ 45, by −11 to −16 ps (2–2.5σ). It persists after the outlier cut. A positive cov(D, R_k) would cause this. So would a REF7–REF8 correlation of the opposite sign to the ASIC common mode. Adjacent REF bars (cross-talk, shared clusters) are suspect. Until this is understood, prefer non-adjacent REF pairs (8+9 is adjacent too, but it is consistent). The deficit **disappears in the two-fold cross-check**, where the corrections are trained inside the triangle sample: σ_D − A_direct = +5.1 ± 3.4 (σ_eff), and σ_R1(REF7) drops from 69 to 55 ps. So the corrections trained on non-triangle events seem not to describe the REF7/REF8 triangle events. REF7's own tL−tR has satellite peaks at ±300 ps.

Next steps, if the approach is pursued:
- Understand REF7+8 by measuring cov(R1,R2) on events with no DUT hit.
- Add a position-aware (eL/eR) term to the REF/DUT corrections, and check that the ρ < 0 RMS tail disappears.
- Only then extend to other bars, thresholds and runs.

HTML report: `python3 make_report.py` writes it to `/eos/home-c/cquarant/TB_Sept2025_Studies4DN/studies_triangulation/`.

# Triangulation with the MCP (DUT – REF – MCP)

Separate steps, each with files as input and output (redesigned 2026-12-01; the previous single-script code is in
`/eos/home-c/cquarant/TB_Sept2025_Studies4DN/triangulation_code_backup_20261201/`). `run_pipeline.py --cfg CFG --steps ...` runs any subset.

| step | file | output |
|---|---|---|
| (once per group) energy intercalibration | `energy_calibration.py` | `TB_Sept2025_Studies4DN/energy_calibrations/<label>/TOFHIR_calibration_factors.csv` |
| `presel` | `preliminary_selection.py` | `<npz>/<label>/refNN/barBB_VovV_thTT.npz` |
| `mcpreco` (only `mcp yes`) | `mcp_reco.py` | `<npz>/<label>/mcp/mcp_hits.npz` |
| `calib_energy` | `calib_energy.py` | `<npz>/<label>/calib_energy/energy_thTT.json`; plots `<out>/<label>/thTT/calib_energy/` |
| `calib_dut_mcp` (only `mcp yes`) | `calib_vs_mcp.py --side dut` | `<out>/<label>/thTT/calib_dut_mcp/barBB_refRR.json`, `.png` |
| `calib_ref_mcp` (only `mcp yes`) | `calib_vs_mcp.py --side ref` | `<out>/<label>/thTT/calib_ref_mcp/refRR_barBB.json`, `.png` |
| `calib_dutref` (default only without MCP) | `calib_dutref.py` | `<out>/<label>/thTT/calib_dutref/barBB_refRR.json`, `.png` |
| `calib_mcp` (only `mcp yes`) | `calib_mcp.py` | `<out>/<label>/thTT/calib_mcp/mcp.json`, `.png`, `mcp_compare.png` |
| `triangulation` | `mcp_triangulation.py` (`mcp yes`), else `triangulation.py` | `<out>/<label>/thTT/triangulation/` |
| synthetic self-checks | `mcp_selfcheck.py`, `corrections.py`, `calib_energy.py --selfcheck`, `calib_vs_mcp.py --selfcheck` | — |

**v2 calibration chain** (2026-12-03, `PLAN_calib_v2.md`; default for `mcp yes`, tested on R4306 only):
- `calib_energy`: E vs QDC integration time ti = ((qcoarse − t1coarse) mod 1024) + qT1, model dE/dti = c0 + c1·E per (channel, run),
  fitted on quantiles of the uncut spectra; every event moved to ti = 4. Applied by `tri_io.load_sample` to all the later steps.
- Events of every v2 step (`mt.load_events`): every DUT and REF channel above 0.8 × the peak of its energy distribution
  (`mt.channels_above_peak_fraction`; peak per pair, searched in the 1–75 % range so that the G74 saturation pile-up is not taken). Below it t − M is 80–200 ps off with 1.5–5× the core σ_eff (R4306); the cut removes
  0.2 % (DUT) / 0.6 % (REF) of the events per channel there. Since 2026-12-04 (`PLAN_calibration_adjusted.md`).
- `calib_dut_mcp` / `calib_ref_mcp`: **one calibration per (DUT bar, REF bar) pair** (since 2026-12-04), on its MCP events, at least
  `--min-events` 500; `--side dut` fits the DUT channels, `--side ref` the REF channels of the same events. Alternating
  fit: channel L, R = walk pol1(E) + 12-bin qT1 lookup **per run** (8 TACs together); MCP = quadrature walk + delta lookup.
  5-fold (fold = entry % 5). Both sides: Method A residual of the pair, pol3(eL/eR) + lookup in the mean phase `mt.qmean`
  (never in qT1L − qT1R: it is the fine time of tL − tR itself, wraps at the clock cycle and shrinks tDiff artificially); the
  triangulation uses the DUT one. Why per pair: each pair has its own offset (signal path lengths in the electronics; M − D differs
  by up to 40 ps between the REF bars of one DUT bar), and with one offset per bar these offsets became a fake MCP walk
  (R4306: 22–40 instead of 13–16 ps).
- `calib_mcp` on M − (D+R)/2 with these D, R; fold f uses the fold-f DUT/REF fits, so no triangle event is corrected by a fit that saw it.
- `mcp_triangulation.py --scheme mcp` (default) uses them; `--scheme dutref` the old `calib_dutref` (output `triangulation_dutref/`;
  `calib_mcp.py --scheme dutref` too, in a separate `--out`, since it writes the same `calib_mcp/`).
- R4306 test, σ_eff, median change per sample: v2 per pair vs v1: Method A −1.6, σ_M −0.3, σ_R −0.1, σ_D +0.4 ps; vs v2 per bar
  (2026-12-03): σ_D −0.2, σ_R −0.4, Method A −0.3 ps. Groups G72–G76 (weighted means, v1 → v2): Method A −1.5 to −2.4 ps,
  σ_M −0.6 to −2.4, σ_R −0.6 to −4.7, σ_D −0.1 (3 V) to −3.6 ps (0.9 V); see the report page v1_vs_v2.html. Small pairs (~500 events: REF 4, 10) are worse. MCP walk per pair, in the
  amplitude range of the pair: from D, from R and final agree within ~2 ps (median), except the REF 4 / REF 10 pairs.
- Previous results: `www/studies_triangulation_v1/` = v1 group results (G72–G76, DUT–REF scheme) and R4306 v2 per bar, copied on
  2026-12-04 before the reruns; the report shows both (`make_group_report.py`: `RES_V1`, pages `G7x.html` = v1, `G7x_v2.html` = v2).

`<npz>` = `/eos/home-c/cquarant/TB_Sept2025_Studies4DN/tofhir_reco_skimmed_mcp`, `<out>` = `www/studies_triangulation` (`tri_io.WWW`).

**Output layout** (since 2026-12-02, one folder per label; `migrate_www.py` moved the older per-step folders):

```
www/studies_triangulation/<label>/
    preselection/refNN/     plots of preliminary_selection.py      (preselection_nomcp/: older selection without the ch192 window)
    mcp_reco/               plots of mcp_reco.py (variants in mcp_reco/mcp_hits_<name>/)
    thTT/calib_energy/  thTT/calib_dut_mcp/  thTT/calib_ref_mcp/  thTT/calib_mcp/  thTT/triangulation/
    thTT/calib_dutref/  thTT/triangulation_dutref/      (v1 scheme)
    variants/<name>/thTT/   old variant runs (MCP timing test on R4306_Vov3.00, G73 tests); new variants: a separate --out
    variants_v2/<name>/<label>/thTT/   MCP timing test variants with the v2 per-pair chain (R4306_Vov3.00, 2026-12-04)
www/studies_triangulation/legacy_4281/   old run-4281 report pages
```

A group of runs is one cfg (`cfg/G72_Vov3.00.cfg` … `G76_Vov1.20.cfg`, from `logbook_groups/`). Extra cfg keys: `label` (output name),
`vov` (default of `--vov`), `threshold` (ith1 analysed), `mcp yes|no`, `mcpSource h4daq|scope` (MCP from the digitizer, default,
or from the LeCroy scope: `mcp_reco.py --source scope`), `mcpCalib` (label whose MCP calibration the triangulation applies).

## How to run

All commands from `studies/triangulation/`, with the default `python3` of lxplus. `--help` of each script lists all the options.

**1. cfg of the group** (one cfg = one analysis; the runs listed in it are merged). Copy an existing one, for example `cfg/G73_Vov2.00.cfg`, and change:

```
label G73_Vov2.00             # output name: use a new one, outputs with the same label are overwritten
runs 4329 4330
threshold 20                  # ith1 of the DUT to analyse
mcp yes                       # no: mcpreco and calib_mcp are skipped, two-REF triangulation
mcpCalib G72_Vov3.00          # MCP calibration to apply. Needs cfg/G72_Vov3.00.cfg and its calib_mcp output. Absent: its own
vov 2.00
discCalibration .../configs/config_90.00/disc_calibration.tsv
interCalibration .../energy_calibrations/G73_Vov2.00/TOFHIR_calibration_factors.csv     # from step 2
interCalibration_ref .../DM0348_OV3p00_SM32110020004519_Conf87_Run4257/TOFHIR_calibration_factors.csv
```

Comments must be on their own line in a real cfg. Merge only runs with the same DUT, OV, ith1 and settings (`logbook_groups/gruppi.md`).

**2. Energy intercalibration**, once per group and before `presel`. Not part of the pipeline nor of the DAG. A few minutes, on lxplus.
Not needed if `interCalibration` already has the factors for this OV and threshold (G72 uses the official Conf90_Run4306 file).
The default `--lo` and `--sensor-module` are those of FE4587: change them for another DUT.

```bash
python3 energy_calibration.py --cfg cfg/G73_Vov2.00.cfg
```

**3a. Locally, step by step**

```bash
python3 run_pipeline.py --cfg cfg/G73_Vov2.00.cfg                             # all the steps (calib_dutref only without MCP)
python3 run_pipeline.py --cfg cfg/G73_Vov2.00.cfg --steps presel --refs 7 8   # selection, REF bars 7 and 8 only
python3 run_pipeline.py --cfg cfg/G73_Vov2.00.cfg --steps mcpreco             # MCP times from the waveforms
python3 run_pipeline.py --cfg cfg/G73_Vov2.00.cfg --steps calib_energy        # energy vs QDC integration time
python3 run_pipeline.py --cfg cfg/G73_Vov2.00.cfg --steps calib_dut_mcp calib_ref_mcp   # DUT and REF time calibrations vs MCP
python3 run_pipeline.py --cfg cfg/G73_Vov2.00.cfg --steps calib_mcp           # MCP calibration
python3 run_pipeline.py --cfg cfg/G73_Vov2.00.cfg --steps triangulation
# v1 scheme for comparison (a separate --out: calib_mcp.py writes the same calib_mcp/ folder)
V=/eos/home-c/cquarant/TB_Sept2025_Studies4DN/variants/v1_dutref
python3 calib_dutref.py --label G73_Vov2.00 --vov 2 --threshold 20 --out $V
python3 calib_mcp.py --label G73_Vov2.00 --vov 2 --threshold 20 --out $V --scheme dutref
python3 mcp_triangulation.py --label G73_Vov2.00 --vov 2 --threshold 20 --out $V --scheme dutref
```

Steps always run in the order of the table. `--bars` defaults to 10–14 (under the MCP), `--refs` to 4 5 7 8 9 10 11 12.
Use condor for `presel` and `mcpreco` of large groups (time and memory).

**Skipping the steps already done.** Each step reads only the files of the previous ones, so list in `--steps` only the steps to redo:
the others are read from disk and must exist with the same label (and the same `--out`). Typical cases:

```bash
# new MCP reconstruction (mcp_reco.py changed): the calibrations vs the MCP depend on it
python3 run_pipeline.py --cfg cfg/G72_Vov3.00.cfg --steps mcpreco calib_dut_mcp calib_ref_mcp calib_mcp triangulation
# then the groups that use the G72 MCP calibration (mcpCalib G72_Vov3.00) need the same steps again
python3 run_pipeline.py --cfg cfg/G73_Vov2.00.cfg --steps mcpreco calib_dut_mcp calib_ref_mcp calib_mcp triangulation
# only the triangulation (amplitude cut, bootstrap, other mcpCalib)
python3 run_pipeline.py --cfg cfg/G73_Vov2.00.cfg --steps triangulation
```

What to rerun after a change:

| change | rerun from |
|---|---|
| runs, energy intercalibration, reco files | `presel` **and** `mcpreco` (the chain signature must match) if the reco files or the runs change; `presel` only for the energy intercalibration; then everything after |
| npz written before 2026-12-03 (no qT1, cut spectra) | `presel` (needed by `calib_energy` and `calib_*_mcp`) |
| `mcp_reco.py` (MCP/clock method, template window, CFD, digitizer channels, matching window, dataTree files) | `mcpreco`, then `calib_dut_mcp calib_ref_mcp calib_mcp triangulation` |
| energy model, `--min-events` of `calib_energy` | `calib_energy` and all the later steps |
| walk degree, qT1 bins, folds, MCP walk of `calib_vs_mcp.py`; trigger window | `calib_dut_mcp calib_ref_mcp calib_mcp triangulation` (folds: the same `--folds` in `calib_mcp`) |
| DUT–REF walk degree, phase bins (v1) | `calib_dutref` |
| MCP walk, MCP phase bins of `calib_mcp` | `calib_mcp` |
| MCP amplitude cut, bootstrap, which MCP calibration to apply | `triangulation` |
| `calib_mcp` of the group used as `mcpCalib` | `triangulation` of **every** group that uses it |

Options that `run_pipeline.py` does not have go to the step script directly, with the label instead of the cfg. A separate `--out` keeps the
nominal results. The calibrations are read from the same `--out`, so it must also hold those of the `mcpCalib` group:

```bash
# variant: pol2 walk for DUT and REF, with the G72 MCP calibration redone in the same way
V=/eos/home-c/cquarant/TB_Sept2025_Studies4DN/variants/pol2
for s in "G72_Vov3.00 --vov 3 --threshold 20" "G73_Vov2.00 --vov 2 --threshold 20"; do
    python3 calib_dutref.py --label $s --walk-degree 2 --out $V
    python3 calib_mcp.py    --label $s --out $V
done
python3 mcp_triangulation.py --label G73_Vov2.00 --vov 2 --threshold 20 --mcp-calib G72_Vov3.00 --out $V
# MCP calibration made at another threshold than the analysed one
python3 mcp_triangulation.py --label G75_Vov0.90 --vov 0.9 --threshold 10 --mcp-calib G72_Vov3.00 --mcp-calib-threshold 20
# nominal calibrations, MCP amplitude > 400 ADC -> .../triangulation_amp400/ ; events beyond 5 sigma_eff dropped
python3 mcp_triangulation.py --label G73_Vov2.00 --vov 2 --threshold 20 --mcp-calib G72_Vov3.00 --mcp-min-amp 400 --outlier-cut 5
```

Except for `--mcp-min-amp`, variants write in the same `triangulation/` folder: give a different `--out` to keep both.

**3b. Groups on HTCondor**

```bash
python3 submit_groups.py cfg/G7*.cfg                    # groups 72-76, all the steps
python3 submit_groups.py cfg/G72_Vov3.00.cfg cfg/G73_Vov2.00.cfg
python3 submit_groups.py cfg/G7*.cfg --steps mcpreco calib_dut_mcp calib_ref_mcp calib_mcp triangulation   # only the MCP part
python3 submit_groups.py cfg/G7*.cfg --steps triangulation                     # only the last step
python3 submit_groups.py cfg/G7*.cfg --dry-run          # writes groups.dag and step.sub, submits nothing
```

It builds a DAG of 14 jobs per cfg with the MCP: 8 `presel` (one per REF bar) and `mcpreco` in parallel, then `calib_energy` →
(`calib_dut_mcp`, `calib_ref_mcp` in parallel) → `calib_mcp` → `triangulation`. Without the MCP: presel → `calib_energy` → `calib_dutref`
→ `triangulation`. With `--steps` (same names as `run_pipeline.py`) only those jobs are in the DAG, chained in the same order; the steps
left out are read from disk.
The triangulation also waits for the `calib_mcp` of the `mcpCalib` group, **if that group is in the same submission**; otherwise its calibration
must already exist. A group with more than 10 runs gets 18 GB / 6 CPUs for `presel`, the others 6 GB / 2 CPUs. Time limit: 8 h per job.

- **One submission at a time.** The DAG has a fixed name: while one is running do not launch `submit_groups.py` again, not even with `--dry-run`.
- Jobs run the scripts in this folder, not a copy: do not edit them until the DAG is finished.

Monitoring (`W=/afs/cern.ch/work/c/cquarant/condor_triangulation`):

```bash
condor_q                                                # summary; condor_q -nobatch: one line per job
tail $W/groups.dag.dagman.out                           # Done / Queued / Un-Ready / Failed counts
condor_tail <JobId>                                     # output of a running job (mcp_reco prints in blocks of ~70 spills)
cat $W/log/G73_Vov2p00_mcpreco.{out,err}                # written when the job ends; '.' of the label becomes 'p'
condor_q -hold                                          # held jobs and reason; then condor_release <JobId>
condor_rm <DAGMan JobId>                                # stops the DAG and all its jobs
```

After a failure (each job is retried once) DAGMan writes `groups.dag.rescue001`. Fix the problem, then resume from the missing jobs:

```bash
cd $W && condor_submit_dag groups.dag                   # no -f: it would ignore the rescue file
```

**4. Results**: `<out>/<label>/thTT/triangulation/summary.csv` (one row per bar, REF bar, metric and block) and one folder per sample;
plots at https://cquarant.webtest.cern.ch/studies_triangulation/<label>/. `block = nominal`: MCP calibration of `mcpCalib`;
`own_mcp`: of the group itself. Check also the plots in `calib_energy/`, `calib_dut_mcp/`, `calib_ref_mcp/`, `calib_mcp/` (and
`mcp_compare.png`) and `www/studies_triangulation/<label>/mcp_reco/`.

**5. HTML report** (groups 72–76), after the DAG has finished:

```bash
python3 make_group_report.py                            # -> /eos/home-c/cquarant/www/studies_triangulation_mcp/
python3 make_group_report.py --out /some/other/www/dir
```

It reads the step outputs in `www/studies_triangulation/<label>/` and `<npz>/<label>/mcp/mcp_hits.npz`, and the DAG status from
`$W/groups.dag.dagman.out` (so it reports the last DAG submitted, also if it was a `--steps` one). Pages: overview with σ vs OV, MCP
calibration, one page per group, *Calibrations v2* (energy, DUT/REF vs MCP, MCP from D vs from R, Method A before/after and v2 vs v1, for
the groups and for R4306_Vov3.00 when they have them; per sample it shows the v2 calibration plots if present, else the v1 DUT–REF ones),
checks, and *MCP timing test* if `www/studies_triangulation/R4306_Vov3.00/variants/` exists; *Old vs new MCP reco* from the backup of the old results. Plots are linked,
not copied. The group list (`GROUPS`) and the nominal MCP calibration (`NOMINAL`) are at the top of the script: edit them for other groups.
Web: https://cquarant.webtest.cern.ch/studies_triangulation_mcp/

**Calibrations**
- *Energy.* The intercalibration factors are keyed on (OV, threshold), and missing keys silently give 1. Each group has its own set.
  The method reproduces the official Conf90_Run4306 factors within 0.5 % (SD); at 0.9 V the factors differ from it by up to 20 %.
  The REF module stays at OV 3 in all these runs, so its factors are always those of Conf87_Run4257.
- *DUT and REF vs MCP* (v2, default with the MCP): per DUT bar / REF bar, 5-fold on the MCP events; see *v2 calibration chain* above.
- *DUT–REF* (v1): per label, DUT bar and REF bar, from the events without MCP.
- *MCP*: one fit per label, all bars and REF bars pooled (median of each sample removed). `mcpCalib G72_Vov3.00` in every cfg: the MCP does not
  depend on the DUT OV, and DUT and REF are better references at 3 V. Every label also has its own MCP calibration; the triangulation
  reports both (`nominal` = `mcpCalib`, `own_mcp` = same label).
- For the label that the MCP calibration comes from, each event uses the fold fit it did not enter (fold = entry % k).
- Bootstrap: events only, calibrations fixed (before, the MCP fit was redone in each replicate).
- Selection and MCP table must have the same `chain_sig` (same reco files): otherwise the scripts stop.
- Check on run 4281 th 10 against the previous code: same 17 samples and events, mean σ_D +1.0, σ_M −1.0, A_direct 0.0 ps.

Without MCP, `triangulation.py` still trains its own DUT–REF corrections (shared by its two REF bars); it does not read `calib_dutref`.

**The reco must have ch192 in the same event as the bars** (wider group window): the trigger arrives about 147 ns after the bar hits, beyond
the 125 ns of `group_time_window = 20`. Run 4303 still has the old reco: it enters the DUT–REF training but gives no MCP events.

**`mcp_reco.py`**
- H4DAQ `dataTree/<run>/<spill:04d>.root`, V1742 group 0 at 5 GS/s: MCP on ch1, common 160 MHz clock on ch3 (ch0 is another copy of the clock, ch8 is the digitized trigger).
- Since 2026-12-02 (default, `--mcp-method template --clock-method multiedge`): templates of the clock period and of the MCP pulse are built from the first 3000 good pulses of the chain. MCP time = pulse template fit in −1.0…+0.6 ns around the 50 % point (`--mcp-window`; shift, scale and offset free). Every rising clock edge is template-fitted and t_j = t0 + j·T is fitted with a line (edges more than 150 ps off the line dropped; `--clock-nedges N` uses only the N edges nearest the MCP). `delta` = t_MCP − line at the nearest edge.
- Old method: `--mcp-method cfd --clock-method edge` (CFD at 50 %, linear fit of the leading edge between 20 % and 80 %; `delta` = t_CFD − nearest single edge at mid-amplitude, `--clock-edge nearest|previous`). `--name` writes a variant next to `mcp_hits.npz`.
- Test on run 4306 (`cfg/R4306_Vov3.00.cfg`, same events for all, own calibrations; page *MCP timing test*): mean σ_M (σ_eff) 39.7 ps old → 35.7 clock line only → 35.6 template only → **31.2 ps both**; σ_D and σ_R unchanged (32.5–32.9, 33.5–33.7). Edge RMS around the line 12.6 ps.
- Matching: spill N ↔ TOFHIR reco file `N_e.root`. The ch192 times (ps) and the H4DAQ event times (µs) are aligned with a linear map (nearest neighbour, ±300 µs). Run 4281: 99.5 % of the ch192 triggers are matched, with a residual of about 33 µs against a minimum trigger spacing of 956 µs. About 2 % of H4DAQ events have no TOFHIR trigger.
- MCP time in the TOFHIR frame: t192 has about 0.7 ns of jitter and only selects the clock cycle; the time inside the cycle comes from `delta`. With u = (t192 − delta) mod T and c the circular mean of u: `t_mcp = t192 − c − wrap(u − c)`. This holds while the t192 jitter is ≪ T/2. Run 4281: c is stable spill by spill within ±60 ps, and 0.28 % of events have |u − c| > T/4.
- Good pulse: amplitude > 100 ADC, waveform not saturated (minimum > 20 ADC), with a CFD time and a clock phase. Run 4281: 64,859 of 239,670 triggers.
- Diagnostic plots: `mcp_signal.png` (typical pulses, selection), `mcp_fine_time.png` (CFD and clock edge step by step), `mcp_clock.png`; they are in the report page *MCP diagnostics*.
- `mcp_reco.png` and `mcp_phase.png` are the checks: the (t192 − delta) mod T peak (common clock and correct match), match residual and efficiency, phase constant per spill.

**`mcp_triangulation.py`**
- Events: one sample per DUT bar × REF bar, with a good MCP pulse and the trigger in time (|t192 − tL − peak| < `--t192-window`, 3 ns). `--mcp-min-amp` raises the amplitude cut (output in `triangulation_amp<ADC>/`).
- MCP correction (`calib_mcp.py`): walk QuadratureWalk(amplitude) (`--mcp-walk quad`, default), events beyond 3·MAD dropped, plus a lookup vs `delta`.
- Triangle with D = DUT tAve, R = REF tAve, M = MCP: σ_D² = [V(D−R)+V(D−M)−V(R−M)]/2, and the same for σ_R and σ_M. With the MCP as reference it also gives σ_L, σ_R and ρ(tL,tR) of the DUT and of the REF. Method A is computed on the same events. Metrics and bootstrap are those of `triangulation.py`.
- Unlike the two-REF triangulation, the MCP is read out by another system, so the TOFHIR ASIC common mode enters only D−R.
- Outputs per sample: `summary.md`, `results.json`, `residuals*.png`, `bootstrap.png`. Per label: `summary.csv` (blocks `nominal` and `own_mcp`).

**First results, run 4281, th 10, σ_eff, 17 samples (bars 10–14 × REF 5/7/8/9, 100–270 events each).** The samples of the same bar share MCP events, so the means are indicative:

| quantity | mean | spread between samples |
|---|---|---|
| σ_D (DUT tAve) | 31.1 ± 1.1 ps | 5.3 |
| σ(tDiff)/2 (Method A, pol3) | 29.2 ± 0.5 ps | 2.6 |
| σ_D − A_direct | +1.2 ± 1.2 ps | 4.7 |
| σ_R (REF tAve) | 34.1 ± 1.0 ps | 3.0 |
| σ_M (MCP + digitizer + clock) | 38.0 ± 1.0 ps | 5.0 |

Method A uses pol3(eL/eR) and the MCP the quadrature-sum walk since 2026-11-30. Earlier results: `output_mcp_mcpwalk_pol1/` (MCP pol1) and `output_mcp_tdiff_pol1/` (also tDiff pol1).

**Caveats and open points**
- **Statistics.** The trigger fires on about 2 % of TOFHIR events, only about 27 % of the triggers have an MCP pulse, and the run is split over 6 thresholds. The result is 100–270 events per sample, with ±3–7 ps errors per sample.
- **σ_M ≈ 39 ps (old CFD + single edge) is worse than an MCP alone.** It includes the uncalibrated DRS4 time base (MCP and clock edge are up to 3 ns apart), the clock jitter, and the CFD. The template fit of the pulse and the line fit of all the clock edges (default since 2026-12-02) bring it to about 31 ps on run 4306; a DRS4 time calibration is still not done. The numbers of run 4281 above are with the old method.
- **RMS is unusable.** Some events have a REF or DUT hit from another particle (ns–µs). Use `--outlier-cut 5` for RMS numbers.
- The ch192 jitter has two populations 1.3 ns apart (visible in `mcp_phase.png`). This does not matter as long as it stays ≪ T/2.
- **MCP walk.** Function `t0 + sqrt((a/A)^2 + (b/sqrt(A))^2 + c^2)` (A = amplitude/100 ADC). t0 is needed because M − (D+R)/2 contains the fixed ~145 ns delay of t192; without it c would absorb the delay and cancel the walk. c and t0 are almost degenerate (c can come out at thousands of ps), so a, b and c must not be read separately: only the curve is meaningful. Pooling all samples the fit gives b = 0.
- **The correction does not improve σ_eff.** M − (D+R)/2, all samples pooled, mean over 20 fold splits (SD 0.2–0.3 ps): 46.9 ps raw; 48.1 pol1; 47.9 pol1 with the outlier preselection; 47.6 quadrature sum. Mean σ_M over the samples: 39.5 ps without any MCP correction, 40.2 pol1, 39.2 quadrature sum. All of these agree within the errors (about ±4 ps per sample). The fits have only 50–140 events per fold.
