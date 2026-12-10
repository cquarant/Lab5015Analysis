# DUT edge-bar timing study

All original source files and previous productions are read-only. Study code and current persistent outputs are under `edge_bar_study/` in the AFS project. Run commands from the project root. The primary pilot is 4281, 3 V, T1=10. The equivalence margin is ±2 ps. The two ends of the DUT are separate targets.

## Checkpoint 1 — nominal results and extraction-only controls

```bash
mkdir -p edge_bar_study/outputs/logs
python3 edge_bar_study/extraction.py validate --run 4281 --th 10
python3 edge_bar_study/extraction.py A --run 4281 --th 10 --reps 16
bash edge_bar_study/extend_A.sh
python3 edge_bar_study/raw_cache.py 4281 10
```

Pilot baseline checks cover both correction stages, every DUT, all eight individual REF samples, the two unions and highest-energy REF per event, all four methods and both estimators. Receipts are in outputs/validation, and replicate estimates and failure statuses in outputs/A. The fixed-correction Gaussian direct width for DUT8 is 28.99 ps at full statistics and 28.85 ps on average at each of the two edge target sizes (16 draws). The actual edges are 34.95 and 35.10 ps. These data address extraction only. Raw-event matching, full-statistics retraining validation, B/C and inference remain pending.

## Checkpoint 2 — extension of fixed-correction analysis

The extraction scan finished for all 24 run/threshold configurations (72 donor files). The ROOT audit uses the existing native profiles and UUID-matched closure trees. The spill adapter and calibration gate are separate from the baseline extraction gate. The B and C driver requires an explicit passing calibration receipt. Every replicate is persisted independently; rerunning it skips finished replicates.

```bash
cd /afs/cern.ch/work/c/cquarant/MTDTB/Simona_TB_CERN_Sep25
python3 edge_bar_study/audit.py
python3 edge_bar_study/sensitivity.py
python3 edge_bar_study/raw_cache.py 4281 10
python3 edge_bar_study/training.py 4281 10
for test in B C-DUT C-run; do for bar in 5 8 10; do python3 edge_bar_study/experiments.py 4281 10 "$bar" "$test" --reps 16; done; done
```

The sensitivity test restricts both edge and donor to common support, sampling whole physical-event clusters with identical REF membership masks. A second comparison includes coarse DUT energy, ratio and phase strata. Conditional extraction scatter is distinct from data uncertainty.

## Checkpoint 3 — resumed 25 November

The profile, coverage, cut counts and fit audit completed for four runs. The fixed-correction study and the pilot matched-composition and fit-window checks completed. The report builder was repaired for the installed Matplotlib and pandas versions. A first report was generated in `edge_bar_study/outputs/report`. The evidence below is conditional on the archived corrections.

- For DUT8 with equalized event counts, mean Gaussian direct resolution is 28.85 ps versus 34.95 ps (DUT0) and 35.10 ps (DUT15). Draw scatter is 0.37 and 0.22 ps respectively. The centered Gaussian edge excess above the extraction-only distribution persists for all four methods.
- Exact REF composition matching against DUT8 gives direct gaps 4.53 and 5.16 ps. Also matching coarse energy, energy ratio and mean clock phase gives 2.32 and 4.51 ps. Common support retains about 80% and 94% of the two edge samples in the joint match. This is a conditional comparison of selected populations.
- In the pilot, the direct time-walk fit uses a median 18.5, 15.5 and 15 REF-profile bins for DUT0, 8 and 15, respectively. The typical slope error is 28.2, 22.8 and 27.8 ps per unit ratio. Lower event counts do not imply fewer fitted bins in all cases.

The original uproot read stalled even on a staged file. The new cache reader uses ROOT RDataFrame, a disposable on-node copy per spill and a final HDF5 in AFS. It scans each manifest file at the target voltage for actual per-event thresholds. The raw cache and native calibration validation are separate commands. `native_audit.py` checks Step1 energy spectra and the saved corrections if the replay disagrees. `decomposition.py` verifies the within-REF and between-REF variance identity on the published flat events. `uncertainty.py` uses archived timestamps matched to raw entries and computes paired leave-one-spill-out estimates at fixed calibration. Next step is to read the full-statistics validation receipt and diagnose any discrepancy before starting the reduced-statistics fits.

```bash
cd /afs/cern.ch/work/c/cquarant/MTDTB/Simona_TB_CERN_Sep25
python3 edge_bar_study/decomposition.py > edge_bar_study/outputs/logs/decomposition.log 2>&1
python3 edge_bar_study/raw_cache.py 4281 10 > edge_bar_study/outputs/logs/raw_pilot_root.log 2>&1
python3 edge_bar_study/training.py 4281 10 > edge_bar_study/outputs/logs/gate_4281_10.log 2>&1
python3 edge_bar_study/native_audit.py 4281 10
python3 edge_bar_study/uncertainty.py 4281 10
python3 edge_bar_study/report.py
```

## Checkpoint 4 — validated pilot retraining and inference

The 4281/T1=10 full-statistics replay matched all 128 pairs of DUT/REF groups exactly by accepted DUT timestamps. The largest absolute corrected-residual discrepancy was 5.7 × 10⁻⁹ ps. The archived native step1 REF and DUT energy bin counts matched exactly. All pilot variants ran for 16 repetitions, three donors, both primary edges and four other sample fractions. Run-wide thinning preserved run/spill/entry identity across all DUT and REF bars. Held-out validation uses spills 10, 34 and 58. Raw data and the existing outputs were accessed read-only.

- For donor DUT8, the direct Gaussian edge gap before any time corrections on final selected events is 5.05 ps (DUT0) and 7.79 ps (DUT15). With full calibration the gaps are 5.96 and 6.11 ps.
- Training-only thinning changes the direct core by +0.31 and +0.21 ps on the same independent validation spills. Separately reducing phase training changes it by +0.30 and +0.23 ps. Reducing only time-walk training changes it by about +0.11 ps at each edge. These estimates are paired, and their shifts are not added.
- After run-wide thinning, the remaining direct gap is 5.92 ps [4.94, 6.90] at DUT0 and 6.15 ps [5.04, 7.27] at DUT15. Intervals are paired 95% delete-one-spill intervals with all corrections refitted. The Gaussian paired matched-channel differences also remain above 2 ps at both ends. Mixed and CatR are less conclusive. Monte Carlo standard errors for direct are about 0.05 ps. Across all pilot Gaussian comparisons they are about 7–12% of the paired data standard error, so 16 repetitions adequately resolve the main differences. The C-run training samples use about 98% of the actual edge acceptance after the newly fitted energy selections.
- Additional effects are required for the pilot. Counts and correction-training precision cannot explain the observed edge gap. The joint composition match and raw edge gap are evidence of selected-population or detector-response differences. They do not isolate a detector mechanism.
- Run 4257/T1=10 has a 0.0377 ps constant right-channel anchor shift in DUT0/REF4. The native slopes, spectra, windows and per-REF centered shapes reproduce. The gate now records an explicit constant-offset allowance only below 0.1 ps and with centered differences below 10⁻⁵ ps. All input keys still must match. The uncentered and absolute-bin Gaussian sensitivity outputs inherit this sub-bin offset. The primary centered comparison does not.

```bash
cd /afs/cern.ch/work/c/cquarant/MTDTB/Simona_TB_CERN_Sep25
bash edge_bar_study/extend_A.sh --secondary
bash edge_bar_study/workflow.sh 4281 10 16
export OPENBLAS_NUM_THREADS=1
python3 edge_bar_study/physical_inference.py 4281 10 blocks | xargs -P 3 -n 1 bash -c 'python3 edge_bar_study/physical_inference.py 4281 10 one --reps 16 --omit "$1"' _
python3 edge_bar_study/physical_inference.py 4281 10 summary --reps 16
python3 edge_bar_study/report.py
python3 edge_bar_study/verify.py
```

All fixed-correction, nominal, profile and fit audits cover every combination of the four runs, six thresholds, 16 DUT bars and eight selected REF bars. Retraining extension samples the ordinary threshold 10 and the low threshold 3 on each run. A dedicated cache holds pre-window ROOT events in HDF5 and verifies the REF spectra before returning a final file. Use `--scan-all` to reread all 3 V spills if rebuilding the cache without the manifest shortcut. The AFS artifacts live under `edge_bar_study/outputs/`. The study-level conclusions are verified for the pilot. The remaining steps are to finish and verify the extension tables and publish the separate report and archive on EOS.

## Checkpoint 5 — four-run controls and selection audit

- All eight retraining configurations passed replay and completed Tests B, DUT-only C and run-wide C, with three donors and 16 draws per setting. Every run has scans at T1=10 and T1=3. The extraction-only scans also cover DUT1 and DUT14 as secondary edge targets, with both primary edges, all six thresholds and all four runs.
- The paired spill refits for threshold 10 give direct Gaussian residual gaps above +2 ps at both edges for runs 4257, 4281 and 4291. Run 4194 is inconclusive at the ±2 ps tolerance. The run-wide effect for DUT8 at threshold 10 is −0.04 to +0.55 ps, versus actual remaining gaps of 1.03 to 7.09 ps. Threshold 3 has larger and more variable shifts, including large tails and substantial fit-window sensitivity. Those eight point estimates do not support a common statistical explanation across bars.
- The exact threshold-3 check of run 4257 identified another constant DUT0/REF4 right-channel anchor difference of 0.128 ps. It changes the centered Gaussian estimates by at most 0.005 ps. The 4257/T1=10 change is below 0.010 ps in the centered estimates. The final replay check requires exact input keys and identical per-REF shapes for a constant-shift exception, caps such shifts at 0.25 ps and verifies an aggregate width difference below 0.02 ps. These exceptions are labeled in CSVs.
- Native Gaussian fit quality and per-REF associations augment the profile diagnostics. The raw cutflow scanner reads only explicit manifest spills and uses exact nominal REF energy spectra to verify the manifest shortcut, falling back to the complete 3 V manifest as needed. The four primary selection stages are archived for all settings. Early rows based on rounded logged REF thresholds are labeled approximate, with the exact archived Step1 count alongside them.
- The publish script writes only the two dedicated new EOS directories. Important intermediate caches and refit receipts stay on AFS. New publication directories exist. Pending before publication is a successful full report verification.

```bash
cd /afs/cern.ch/work/c/cquarant/MTDTB/Simona_TB_CERN_Sep25
export OPENBLAS_NUM_THREADS=1
export EDGE_SKIP_REPORT=1
for run in 4194 4257 4281 4291; do
    for th in 3 10; do bash edge_bar_study/workflow.sh "$run" "$th" 16; done
    bash edge_bar_study/run_inference.sh "$run" 10 16
    python3 edge_bar_study/sensitivity.py --run "$run" --th 3
done
for run in 4194 4257 4281 4291; do for th in 3 10 5 7 15 20; do printf '%s %s\n' "$run" "$th"; done; done | xargs -P 3 -n 2 bash -c 'python3 edge_bar_study/raw_cache.py "$1" "$2" --counts-only' _
python3 edge_bar_study/fit_quality.py
python3 edge_bar_study/associations.py
python3 edge_bar_study/report.py
python3 edge_bar_study/verify.py --training 4194_3 4194_10 4257_3 4257_10 4281_3 4281_10 4291_3 4291_10
bash edge_bar_study/publish.sh
```

The reproduction environment on lxplus is ROOT/PyROOT 6.40.04, NumPy 1.23.5, h5py 3.7.0, pandas 2.3.1 and SciPy 1.9.3, with Matplotlib. The archived nominal sources are `/afs/cern.ch/work/c/cquarant/btl_multiref_selected_20261124/{production_final,flat_final}` and the nominal all-results table in `timing_closure_multiref_selected_TOFHIR/report/data` under the EOS studies directory. The raw manifest is in `timing_closure_withref_TOFHIR/input_spills.csv`. The study needs the existing ROOT helpers and archived inputs. Its Python files and shell commands are stored together in the project and copied into the EOS archive. The run-4291 DUT5 donor cannot reach the DUT15 event target at thresholds 3 or 10. Those attempts are flagged as insufficient support. Other donors cover those targets.

The remaining cutflow jobs independently scan the few thresholds with no saved raw-event cache. These jobs retain only count summaries and verify the REF spectra before writing a receipt per configuration. All raw HDF5 caches, native validation CSVs, statistical replicas and paired refits are under the dedicated AFS output directory and remain available for follow-up studies.

## Checkpoint 6 — report validation

All 24 early-stage cutflows, all 24 sets of REF comparison plots, four Gaussian-fit audits, eight retraining scans and four threshold-10 paired-refit studies finished. The final verifier passed 16,896 nominal rows, the archived full-statistics outputs, all local report links and the retraining receipts. The primary report is `edge_bar_study/outputs/report/index.html`. See `outputs/logs/verified_final.log`. Publication is the next step and can be resumed with `bash edge_bar_study/publish.sh` from the project root.
