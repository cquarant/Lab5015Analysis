"""Input layer of the triangulation scripts.

Main input, one file per (run, REF bar, DUT bar, Vov, threshold), written by preliminary_selection.py:
    <npz>/<label>/refNN/barBB_VovV_thTT.npz   (label = run, or runs joined by _ for a merge)
It holds raw DUT and REF times, energies, phases and ToT of the selected events.
"""
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
NPZ = '/eos/home-c/cquarant/TB_Sept2025_Studies4DN/tofhir_reco_skimmed'   # preliminary_selection.py output
# plots and calibrations, one folder per label: <WWW>/<label>/{preselection/refNN, mcp_reco, thTT/{calib_*,triangulation}}
WWW = '/eos/home-c/cquarant/www/studies_triangulation'
ARCHIVE = '/afs/cern.ch/work/c/cquarant/btl_multiref_selected_20261124'
PRODUCTION = f'{ARCHIVE}/production_final'   # preliminary_selection.py --compare

_ROOT = None


def _root(cache):
    """Import ROOT once and build the event dictionary from the repo header (read-only; preliminary_selection.py --compare)."""
    global _ROOT
    if _ROOT is None:
        sys.path.insert(0, str(REPO / 'main'))
        import ROOT
        from moduleCharacterization_timingClosure import event_dictionary
        ROOT.gROOT.SetBatch(True)
        d = Path(cache) / 'root_dictionary'
        d.mkdir(parents=True, exist_ok=True)
        event_dictionary(ROOT, REPO, d)
        _ROOT = ROOT
    return _ROOT


def label(bar, vov, th):
    return f'bar{bar:02d}_Vov{vov:.2f}_th{th:02d}'


def npz_path(npz, run, ref, bar, vov, th):
    return Path(npz) / str(run) / f'ref{ref:02d}' / (label(bar, vov, th) + '.npz')


def available_refs(npz, run, bar, vov, th):
    """REF bars that have an input file for this DUT group."""
    return [r for r in range(16) if npz_path(npz, run, r, bar, vov, th).is_file()]


def load_keys(npz, run, ref, bar, vov, th):
    """Event identifiers (reco chain entry) of one sample."""
    with np.load(npz_path(npz, run, ref, bar, vov, th)) as d:
        return d['entry']


_JSON = {}


def _json_cached(f):
    if f not in _JSON:
        _JSON[f] = json.loads(Path(f).read_text())
    return _JSON[f]


META = ('runs', 'dut_ch', 'ref_ch', 'ref_energy_window', 'dut_energy_window', 'chain_sig')   # not per event


def apply_windows(s):
    """REF energy window (lo <= <E_REF> <= hi, float32 as in the selection) and DUT energyBin01 window, on the
    current energies. A no-op on the npz written before 2026-12-03, which were already cut."""
    n = len(s['entry'])
    av = (0.5 * (s['reL'].astype(np.float32) + s['reR'].astype(np.float32))).astype(np.float32)
    (rlo, rhi), (dlo, dhi) = s['ref_energy_window'], s['dut_energy_window']
    e = 0.5 * (s['eL'].astype(np.float32) + s['eR'].astype(np.float32)).astype(np.float64)
    keep = (av >= rlo) & (av <= rhi) & (e >= dlo) & (e < dhi)
    for k, v in s.items():
        if k not in META and isinstance(v, np.ndarray) and v.ndim >= 1 and len(v) == n:
            s[k] = v[keep]
    return s


def load_sample(npz, run, ref, bar, vov, th, raw=False):
    """Per-event arrays of one REF sample. Unless raw: if calib_energy.py has run for this label and threshold, eL, eR, reL, reR are corrected for the
    QDC integration time ('energy_corrected' is set), then the REF and DUT energy windows are applied.
    raw=True: uncorrected energies, no energy windows (input of calib_energy.py)."""
    with np.load(npz_path(npz, run, ref, bar, vov, th)) as d:
        s = {k: d[k] for k in d.files}
    s['energy_corrected'] = False
    if not raw:
        if 'qT1L' in s:
            import calib_energy
            f = calib_energy.path(npz, run, th)
            if f.is_file():
                calib_energy.apply(s, _json_cached(f))
        if 'ref_energy_window' in s:
            apply_windows(s)
    return s


def write_json(path, obj):
    def conv(o):
        if isinstance(o, dict):
            return {str(k): conv(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [conv(v) for v in o]
        if isinstance(o, np.ndarray):
            return conv(o.tolist())
        if isinstance(o, (np.floating, float)):
            return float(o) if np.isfinite(o) else None
        if isinstance(o, (np.integer,)):
            return int(o)
        if isinstance(o, np.bool_):
            return bool(o)
        return o
    Path(path).write_text(json.dumps(conv(obj), indent=1) + '\n')
