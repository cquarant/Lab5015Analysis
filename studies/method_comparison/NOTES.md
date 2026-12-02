# Method A (tDiff) vs Method B (triangulation): what the code actually computes

Status: step 1 (reading only). No computation has been run yet.
Sources read: `main/moduleCharacterization_step1.cpp`, `main/refCharacterization.cpp`,
`main/moduleCharacterization_withRef_step2.cpp`, `src/referenceCharacterization_helper.cc`,
`macros/moduleCharacterization_withRef_summaryPlot.py`, `macros/reference_utils.py`,
`main/moduleCharacterization_timingClosure.py`, `main/multiref_statistics.py`,
`main/aggregate_multiref.py`, `TIMING_CLOSURE.md`. I also read the previous study's `PROGRESS.md` on EOS.

Notation for one event, one DUT bar, one threshold, one REF bar (all times in ps):

- `tL`, `tR`: raw DUT channel times. `tL_ref`, `tR_ref`: raw REF channel times. `eL`, `eR`, `phL`, `phR`: DUT energies and `t1fine` phases.
- `Tref = (tL_ref_cor + tR_ref_cor)/2`: the corrected REF average.
- `X = tL - Tref - twL(eL) - phCorL(phL)`
- `Y = tR - Tref - twR(eR) - phCorR(phR)`
- `A = (X+Y)/2`: this is exactly `h1_deltaT_tAve_tAveRefCor_eCor_phaseCor` (step2 l.633).
- `D = X - Y`: the "matched" difference. **The production code never histograms it.**
- `Q = (tL - tR) - twLR(eL/eR) - phCorLR((phL+phR)/2)`: the "direct" difference, `h1_deltaT_tL_tR_eRatioCor_phaseMeanCor`.

## 1. Estimator definitions

### Method A (tDiff)

`sDiff = σ_G(Q) / 2` (summary macro: `derived["sDiff"] = sigma23/2`). This is σ of tDiff divided by 2, which equals σ((tL−tR)/2).
- σ_G is the σ of a Gaussian fit (`FitAndSaveHisto`). The histogram has 400 bins over [−1000, 1000] ps (5 ps per bin). The x range is first set to mean ± 5·RMS, then the fit runs over peak ± 1·RMS, with the fit seed σ = 20.
- σ(Q)/2 equals the single-bar average resolution only if σL = σR and cov(L, R) = 0. In general `Var(Q)/4 = (σL² + σR² − 2 cov(L,R))/4` plus any residual position or walk term. The true average resolution is `(σL² + σR² + 2 cov)/4`.

### Method B (triangulation, summary macro)

It uses three Gaussian widths per (DUT bar, threshold) and one REF bar:
`σ12 = σ_G(X)`, `σ13 = σ_G(Y)`, `σ23 = σ_G(Q)`. Note that σ23 is the direct difference Q, not D.
- `sRef² = (σ12² + σ13² − σ23²)/2`. The `sigma_triplet` function solves the system L–REF, R–REF, L–R assuming all three are mutually uncorrelated.
- `sAve² = σ_G(A)² − sRef²`, where `sAve` is the "DUT avg" (`compute_sigma_differences`).
- Negative radicands silently return **999** (`safe_sqrt`).

### The key algebra: Method B is not an independent measurement

With exact variances, write H = Var(D)/4 and J = Var(Q)/4. Then:

```
Var(A) = (VarX + VarY + 2cov(X,Y))/4
sRef²  = (VarX + VarY − Var(Q))/2
sAve²  = Var(A) − sRef² = Var(Q)/2 − Var(D)/4 = 2J − H
```

- If B used the matched D as σ23, it would give `sAve² = Var(D)/4 = H` **identically**, for any data.
- As implemented, `B² − A² = 2J − H − J = J − H = (Var Q − Var D)/4`.

Consequences:

1. **Method B is a function of the two L−R differences only.** The REF bar cancels, except through the event selection and through the DUT corrections that were fitted against it.
2. **A real L/R correlation cannot produce a difference A ≠ B.** Suppose cov(L,R) = c. The triangle then assigns +c to the REF (`sRef² = σRef² + c`) and returns `sAve² ≈ σ(tDiff)²/4` again. Common-mode terms (clock jitter, shared ASIC noise) are therefore absorbed into the REF term by construction. This is the main masking mechanism. The previous "no significant difference" result is the expected outcome whatever the truth is.
3. **The B−A difference only measures J − H.** That is the difference between two correction schemes for L−R:
   - Q is corrected with the energy ratio and the mean phase, fitted on tL−tR itself.
   - D is corrected per channel, with eL and eR and the individual phases, fitted against REF.
4. **"Different REF bars give consistent results" is not a test of the independence assumption.** For the same reason as point 1, it is close to trivially satisfied.
5. **ρ(tL, tR) after corrections is not directly measurable from DUT data alone.** Raw tL and tR share the particle time, so they are ≈ 100 % correlated. With one REF, `cov(X,Y) = cov(L,R) + Var(Tref) − cov(L,Tref) − cov(R,Tref)`. One more equation than unknowns is missing.
   - To identify cov(L,R), and the true DUT average resolution, Var(Tref) has to be known independently. A sketch of how is in §5.

## 2. Corrections: what is applied, where it is derived

| Correction | Applied to | Derived on | Function |
|---|---|---|---|
| REF time walk L/R (refCharacterization) | `tL_ref`, `tR_ref` → `_cor` | `tL_ref − (tL+tR)/2` vs `eL_ref`. Uses raw DUT average, DUT events in the narrow energy window (MPV ± 1σ_Landau). Only **DUT bar 7** (`useAmpWalkPerBar 0`, `ampWalkFixedDUTBar 7`). The same function is applied to all DUT bars. | pol1 (`FitAndSaveProfile`, 50 bins, mean ± 2 RMS bins) |
| DUT per-channel walk `twL(eL)`, `twR(eR)` | X, Y, A (Method B) | `tL − Tref` vs `eL` (and the R analogue), on all accepted events of that bar | pol1 (`FitAndSaveTimeWalkProfile`). Bins with ≥5 entries, \|y − mean\| < 2 RMS, error floor 30/√n. Anchor: Landau MPV of eL. |
| DUT phase `phCorL`, `phCorR` | X, Y, A | profile of X (after walk) vs `t1fineL` / `t1fineR`. 50 bins in [100, 1000]. **Binned lookup, no fit**, referenced to the bin of the mean phase. | profile bin content |
| DUT ratio walk `twLR(eL/eR)` | Q (Method A, and σ23 of Method B) | `tL − tR` vs `eL/eR`. 200 bins in [0, 4]. Same accepted events. | pol1, anchor = Gaussian peak of eL/eR |
| DUT mean-phase `phCorLR` | Q | profile of Q (after ratio walk) vs `(phL+phR)/2`, binned lookup | profile bin content |
| Energy intercalibration | – | `interCalibration 0`, `interCalibration_ref 0` in the run-4281 cfg (TOFHIR-only calibration) | – |
| Position along the bar | **none explicitly** | `useTrackInfo 0`, so there is no tracking. The x-dependence enters only implicitly: eL/eR depends monotonically on x (attenuation). The ratio-walk pol1 therefore acts mostly as a position correction for Q. The per-channel walk vs eL also partly absorbs x. | – |

Observations:

- **All corrections are derived and applied on the same events** (no train/test split). Expected overfitting:
  - The pol1 fits have 2 parameters each, negligible.
  - The 50-bin phase profiles lower the variance by about 50/N. For N ≈ 15k this is ≈ 0.3 % in variance, so ≲ 0.1 ps in σ.
  - Bar 7 is in-sample for the REF walk.
  - I will verify all of this with a split-half test rather than assume it.
- **The Q corrections are optimised for tDiff (they minimise Var Q). The X/Y corrections are optimised for DUT−REF.** Nothing is optimised for tAve. By construction Q should beat D (J ≤ H), which pushes B below A (`B² = 2J − H`).
- **Position:** the beam spot along x inflates tL−tR by about 2x/v, while tAve is to first order insensitive. Only the eL/eR proxy removes it, and only through a pol1 in the *ratio*. Physically, x ∝ ln(eL/eR), so the pol1 is a nonlinear approximation. Any residual inflates Method A and leaves the triangle's `A` unaffected. The run-4281 cfg name contains `angle52`: the inclined track also spreads the light emission along x inside one event. I need the tilt axis to quantify this.
- **Hardware:** L and R of a DUT bar are on the same ASIC (DUT ASIC 7). REF is on ASIC 4 (chL 137, chR 150, i.e. REF bar 7). Shared ASIC/TDC noise therefore cancels in tL−tR but not in tAve. This is the physically plausible common-mode term, and exactly the one point 2 of §1 hides.

## 3. Event selection

Step 1 (per event, per DUT bar):
- the chosen OV;
- REF bar both channels present, and REF avg energy in [0.7·Landau MPV, 950];
- REF module ≤ 3 active bars (shower veto);
- DUT bar ToT in (−10, 50) both channels;
- threshold+zero ≤ 63;
- DUT shower veto ≤ 3 active bars (if `vetoOtherBars`).

A DUT event can enter several DUT-bar trees. Nothing requires the DUT bar to be the max-energy bar.

refCharacterization and step2 (`PassSelection`):
- \|raw DUT−REF and REF−DUT residuals\| < 5000 ps;
- all four ToT in [0, 25];
- DUT avg energy in [MPV − 2σ_Landau, 940], one energy bin only.

The REF correction additionally uses only events in the narrow DUT energy window.

**The two methods use exactly the same event sample**, the same `accept` map, per group. The differences are only in:
- **(i) corrections**, see §2;
- **(ii) histogram/fit:** each Gaussian window is peak ± 1·RMS *of its own histogram*. Tails in X, Y, A (REF tails, phase outliers) and in Q are therefore cut at different relative depths;
- **(iii) multi-REF:** the previous study takes the union of separately calibrated DUT–REF pairs over REF 4, 5, 7–12.
  - The per-REF A offsets span about 850 ps. An uncentered union makes the Gaussian fits of X/Y/A meaningless, so the "centered" variant is the relevant one.
  - About 9 % of DUT observations appear with ≥ 2 REF bars. The bootstrap clusters them, and the calibrations are held fixed.

## 4. Possible bugs / issues found (reported, not fixed)

1. **Empty phase-profile bins (step2 l.612–622).** `GetBinContent` = 0 for an empty bin. The correction becomes −(content of the mean-phase bin).
   - For X and Y that content is ≈ +1500 ps (the DUT−REF offset). The event therefore gets a ~1.5 ns shift in X, Y and A.
   - For Q the offset is ≈ 0, so Q is barely affected.
   - These are asymmetric outliers. The Gaussian core hides them; RMS and effective σ do not. The flat caches flag them (`invalid_phase`); I will count them.
2. **Error propagation in `reference_utils.err` / `compute_sigma_differences`.** σ12, σ13, σ23 and σ(A) come from the same events and are strongly correlated, but are combined as independent. The error bars on Method B, and on B−A, are not meaningful.
3. **`safe_sqrt` returns 999** for a negative radicand instead of NaN. It could leak into averages; plots with ylim (0, 100) hide it.
4. **`sigma_triplet` / `ilTriangoloNo`, `sR` line.** `sigmaCorr²` is outside the factor 0.5, unlike the other two lines. It is inactive while sigmaCorr = 0.
5. **Summary macro histogram regex** ignores the `_energyBinNN` suffix, so several energy bins would overwrite each other. Inactive (one bin).
6. The summary macro mixes Q (σ23) with per-channel corrections (σ12, σ13, σ(A)). This is the "mixed" estimator = 2J − H, already noted in `TIMING_CLOSURE.md`. Not a bug, but it should be stated explicitly in any note.
7. Minor: step1 `int maxEn` is compared to a float energy (unused for TB).

## 5. Proposed plan for steps 2–5 (awaiting your go-ahead)

Inputs: the validated per-event caches
`/afs/cern.ch/work/c/cquarant/btl_multiref_selected_20261124/flat_final/<run>/refNN/*.npz`:
- raw DUT timestamps (as event key), energies, phases;
- X, Y, A, D, Q at both correction stages;
- REF corrected tL−tR, REF energy;
- invalid-phase flag.

These were verified bit-for-bit against the published replay. Raw step-1 trees are used only where re-deriving corrections needs them.

- **Baseline.** Recompute A = √J and B = √(2J − H), Gaussian and moments, per run/bar/T1. Match them to the EOS `aggregate/` and `report/data` JSON.
- **A genuinely independent Method B, using three detectors.** Take events where the same DUT hit is paired with two REF bars a and b (≈1.5 M such observations exist). Then:
  - `Var(A_a − A_b) = Var(Tref_a − Tref_b)`, and `a_D = [Var(A_a) + Var(A_b) − Var(A_a − A_b)]/2`. This assumes only REFa ⟂ REFb and DUT ⟂ REF, and does **not** use tL−tR at all.
  - It also identifies Var(Tref) and hence `cov(L,R)` and `ρ(L,R)` per bar.
  - Systematics: compare adjacent with non-adjacent REF pairs (cross-talk and energy sharing), and check against REF's own tDiff.
- **L/R:** σ(D), σ(Q), σ(X+Y), and the identified ρ(L,R), per bar and per run.
- **Corrections:** split-half re-derivation (even/odd events): fit on one half, apply to the other. Both correction schemes, plus a tAve-optimised one. This gives J − H with and without overfitting.
- **Position:** tDiff and tAve vs eL/eR (x proxy), in bins; a residual-x test with ln(eL/eR) instead of the ratio; check whether `x_WC` exists in the reco files despite `useTrackInfo 0`.
- **Energy/amplitude:** A, B and the three-detector estimate in energy bins, and vs the energy cut.
- **Metric:** Gaussian with windows ±1/±1.5/±2 RMS and ±2σ iterative; RMS; σ_eff (68 % shortest interval); and the effect of the invalid-phase events.
- **Statistics:** paired cluster bootstrap over DUT events, refitting the corrections inside the bootstrap where feasible. Every difference is quoted from the paired distribution.

## Needed from you

- Confirm that the 4 runs are **4194, 4257, 4281, 4291**, as in the previous study, and that the flat caches above are acceptable inputs.
- The run-settings table (OV, thresholds, temperature, DUT ID, angle and its axis), pasted as CSV.
