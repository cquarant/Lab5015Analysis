"""Input layer for the three-detector triangulation.

Main input, one file per (run, REF bar, DUT bar, Vov, threshold), written by preliminary_selection.py:
    <npz>/<label>/refNN/barBB_VovV_thTT.npz   (label = run, or runs joined by _ for a merge)
It holds raw DUT and REF times, energies, phases and ToT of the selected events.

Optional archive (only runs 4194, 4257, 4281, 4291), used only for cross-check (b):
* flat file  <flat>/<run>/refNN/barBB_VovV_thTT_energyBin01.npz : production PassSelection events
  and the archived corrected residuals;
* raw tree   <production>/<run>/refNN/refCharacterization.root : the archived REF walk-corrected times.
They are joined on the raw DUT timestamp pair (timeL, timeR) and cached under <cache>.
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
FLAT, PRODUCTION = f'{ARCHIVE}/flat_final', f'{ARCHIVE}/production_final'

# ROOT expressions read from the ModuleEventWithRefClass tree (archive join).
FIELDS = {
    'tL': 'event.timeL', 'tR': 'event.timeR',                       # DUT raw times [ps], int64
    'eL': 'event.energyL', 'eR': 'event.energyR',
    'phL': 'event.t1fineL', 'phR': 'event.t1fineR',
    'rtL': 'event.timeL_ref', 'rtR': 'event.timeR_ref',             # REF raw times [ps], int64
    'rtLc': 'event.timeL_ref_cor', 'rtRc': 'event.timeR_ref_cor',   # REF archived walk-corrected
    'reL': 'event.energyL_ref', 'reR': 'event.energyR_ref',
    'rphL': 'event.t1fineL_ref', 'rphR': 'event.t1fineR_ref',
}

_ROOT = None


def _root(cache):
    """Import ROOT once and build the event dictionary from the repo header (read-only)."""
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


def flat_path(flat, run, ref, bar, vov, th):
    return Path(flat) / str(run) / f'ref{ref:02d}' / (label(bar, vov, th) + '_energyBin01.npz')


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


def load_sample(npz, run, ref, bar, vov, th, archive=None, raw=False):
    """Per-event arrays of one REF sample. archive = dict(flat=, production=, cache=) attaches the archived
    corrections when they exist for this sample ('in_arch' marks the events found in the archive).
    Unless raw: if calib_energy.py has run for this label and threshold, eL, eR, reL, reR are corrected for the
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
    s['has_arch'] = False
    if archive and flat_path(archive['flat'], run, ref, bar, vov, th).is_file() and \
            (Path(archive['production']) / str(run) / f'ref{ref:02d}' / 'refCharacterization.root').is_file():
        a = _load_archive(archive['production'], archive['flat'], run, ref, bar, vov, th, archive['cache'])
        index = {(int(x), int(y)): i for i, (x, y) in enumerate(s['keys'])}
        try:
            pos = np.array([index[(int(x), int(y))] for x, y in zip(a['tL'], a['tR'])], dtype=np.int64)
        except KeyError as missing:
            raise RuntimeError(f'Archived event {missing} not in {npz_path(npz, run, ref, bar, vov, th)}')
        for k in ('eL', 'eR', 'phL', 'phR', 'rtL', 'rtR', 'reL', 'reR'):
            if not np.array_equal(s[k][pos], a[k]):
                raise RuntimeError(f'Archive and npz disagree in {k} (run {run}, ref {ref}, bar {bar}, th {th})')
        n = len(s['keys'])
        s['in_arch'] = np.zeros(n, bool)
        s['in_arch'][pos] = True
        s['arch_full'] = np.full((n, 5), np.nan)
        s['arch_full'][pos] = a['arch_full']
        for k in ('rtLc', 'rtRc'):
            s[k] = np.zeros(n, np.int64)
            s[k][pos] = a[k]
        s['invalid_phase'] = np.zeros(n, np.int32)
        s['invalid_phase'][pos] = a['invalid_phase']
        s['has_arch'] = True
    return s


def _load_archive(production, flat, run, ref, bar, vov, th, cache):
    """Archived production events joined with refCharacterization.root, in flat-file order (cached)."""
    fp = flat_path(flat, run, ref, bar, vov, th)
    with np.load(fp) as d:
        fl = {k: d[k] for k in d.files}
    cfile = Path(cache) / str(run) / f'ref{ref:02d}' / (label(bar, vov, th) + '_energyBin01.npz')
    if cfile.is_file():
        with np.load(cfile) as c:
            if str(c['closure_uuid']) == str(fl['closure_uuid']):
                return {k: c[k] for k in c.files}
    ROOT = _root(cache)
    rfile = Path(production) / str(run) / f'ref{ref:02d}' / 'refCharacterization.root'
    f = ROOT.TFile.Open(str(rfile))
    if not f or f.IsZombie():
        raise RuntimeError(f'Cannot open {rfile}')
    if f.GetUUID().AsString() != str(fl['reference_uuid']):
        raise RuntimeError(f'UUID mismatch between {rfile} and {fp}')
    tname = f'data_bar{bar:02d}L-R_Vov{vov:.2f}_th{th:02d}'
    tree = f.Get(tname)
    if not tree:
        raise RuntimeError(f'Missing tree {tname} in {rfile}')
    df = ROOT.RDataFrame(tree)
    for k, e in FIELDS.items():
        df = df.Define('v_' + k, e)
    raw = df.AsNumpy(['v_' + k for k in FIELDS])
    raw = {k: raw['v_' + k] for k in FIELDS}
    f.Close()
    # Join on the raw DUT timestamp pair.
    index = {(int(a), int(b)): i for i, (a, b) in enumerate(zip(raw['tL'], raw['tR']))}
    if len(index) != len(raw['tL']):
        raise RuntimeError(f'Duplicated DUT timestamp pair in {tname}')
    try:
        pos = np.array([index[(int(a), int(b))] for a, b in fl['keys']], dtype=np.int64)
    except KeyError as missing:
        raise RuntimeError(f'Flat event {missing} not found in {rfile}:{tname}')
    out = {k: np.asarray(v)[pos] for k, v in raw.items()}
    if not (np.array_equal(out['eL'], fl['energyL']) and np.array_equal(out['phL'], fl['phaseL'])):
        raise RuntimeError('Joined tree and flat events disagree in DUT energy/phase')
    out['arch_full'] = fl['full']          # archived X, Y, A, D(=X-Y), Q  (walk + phase)
    out['arch_tw'] = fl['tw']              # archived, walk only
    out['invalid_phase'] = fl['invalid_phase']
    out['closure_uuid'] = fl['closure_uuid']
    out['reference_uuid'] = fl['reference_uuid']
    cfile.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(cfile, **out)
    return out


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
