#!/usr/bin/env python3
"""MCP reconstruction: H4DAQ digitizer waveforms -> MCP time in the TOFHIR time frame, per TOFHIR chain entry.

Steps (one function each, reusable):
1. waveforms   : for every H4DAQ event, MCP amplitude and CFD time (mcp_pulse) and the rising edges of the
                 digitized clock (clock_edges). Default (--mcp-method template, --clock-method multiedge):
                 templates of the clock period and of the MCP pulse are built from the first N_TPL good pulses
                 of the chain (build_templates); the MCP time is the pulse template fit, every clock edge is
                 template-fitted and t_j = t0 + j*T is fitted with a line (TB2025 timing talk, slide 6);
                 delta = t_MCP - (t0 + n*T), n = nearest edge of the line. Old method: --mcp-method cfd
                 --clock-method edge (delta = t_CFD - nearest single edge, clock_phase).
2. matching    : H4DAQ spill N <-> TOFHIR reco file N_e.root. The ch192 trigger times (TOFHIR, ps) and the
                 H4DAQ event times (us) are aligned with a linear time map, refined iteratively; nearest
                 neighbour within --match-window. The trigger spacing (~1 ms) is >> the residual (~30 us).
3. time frame  : TOFHIR measures t192 with ns jitter but the clock is common, so t192 fixes the clock cycle
                 and delta gives the time inside it:
                     u = (t192 - delta) mod T,  c = circular mean of u (one per run),
                     t_mcp = t192 - c - wrap(u - c)     (wrap to [-T/2, T/2))
                 i.e. t_mcp = clock edge chosen by t192 + delta, up to the run constant c. Valid while the
                 t192 jitter is << T/2 (checked: the u distribution is printed and plotted).

The chain entry numbering is the one of preliminary_selection.py (same build_chain), so the output joins
to its npz files on 'entry'. Output: <npz>/<label>/mcp/mcp_hits.npz, plots in <plotdir>/<label>/.

    python3 mcp_reco.py --cfg cfg/run4281.cfg
"""
import argparse
import os
import shutil
from pathlib import Path

import numpy as np

import preliminary_selection as ps

H4DAQ = '/eos/cms/store/group/dpg_mtd/comm_mtd/TB/MTDTB_H8_Sep2025/H4DAQ/dataTree'
NPZ = '/eos/home-c/cquarant/TB_Sept2025_Studies4DN/tofhir_reco_skimmed_mcp'   # preliminary_selection output
PLOTDIR = '/eos/home-c/cquarant/www/studies_triangulation/mcp'
CH192 = 192
PERIOD = 6250.          # TOFHIR clock period [ps]
NSAMP, NCH = 1024, 9    # V1742 group 0: ch0-7 + TR0, 1024 samples each
BAD_SPILLS = {(4307, 2)}   # (run, spill): H4DAQ dataTree file truncated, cannot be deleted on EOS
N_WF = 30               # good-pulse waveforms kept per spill, for the plots

# ----------------------------------------------------------------------------- 1. waveforms

def clock_levels(w):
    """(30%, mid, 70%) levels of the clock waveform."""
    lo, hi = w.min(), w.max()
    return lo + 0.3 * (hi - lo), 0.5 * (lo + hi), lo + 0.7 * (hi - lo)


def clock_edge_samples(w, i, a, b):
    """Samples between the levels a and b on the edge that crosses the mid level after sample i."""
    s = np.arange(max(i - 4, 0), min(i + 6, len(w)))
    return s[(w[s] > a) & (w[s] < b)]


def clock_edges(w, dt):
    """Rising-edge times [ns] at mid amplitude: linear fit of the edge samples between 30% and 70%."""
    a, mid, b = clock_levels(w)
    out = []
    for i in np.nonzero((w[:-1] < mid) & (w[1:] >= mid))[0]:
        s = clock_edge_samples(w, i, a, b)
        if len(s) >= 2:
            p = np.polyfit(s, w[s], 1)
            out.append((mid - p[1]) / p[0] * dt)
        else:
            out.append((i + (mid - w[i]) / (w[i + 1] - w[i])) * dt)
    return np.array(out)


def leading_edge(v, i, amp):
    """(first sample above 20% going back from the maximum i, samples between 20% and 80%) of a positive pulse v."""
    j = i
    while j > 0 and v[j - 1] > 0.2 * amp:
        j -= 1
    s = np.arange(max(j - 1, 0), i + 1)
    return j, s[(v[s] > 0.2 * amp) & (v[s] < 0.8 * amp)]


def mcp_pulse(w, dt, frac):
    """Negative pulse: (amplitude, CFD time [ns], sample of the minimum, baseline rms).
    Baseline = median of the 200 samples ending 30 samples before the minimum (after it if too early).
    CFD time = linear fit of the leading-edge samples between 20% and 80% of the amplitude, at frac."""
    i = int(np.argmin(w))
    bs = w[max(i - 230, 0):i - 30] if i > 60 else w[i + 100:i + 300]
    base = np.median(bs)
    amp = base - w[i]
    v = base - w
    j, s = leading_edge(v, i, amp)
    if len(s) >= 2:
        p = np.polyfit(s, v[s], 1)
        t = (frac * amp - p[1]) / p[0] * dt
    elif j > 0:
        t = (j - 1 + (frac * amp - v[j - 1]) / (v[j] - v[j - 1])) * dt
    else:
        t = np.nan
    return amp, t, i, np.std(bs)


# ----------------------------------------------------------------------------- 1b. template fits
# Clock (TB2025 timing talk, slide 6): average of many aligned clock periods = 'ideal period' template; every
# rising edge j of the event is fitted with it (time shift, scale, offset), then t_j = t0 + j*T_CLK + eps_j is
# fitted with a line and the line, not the single edge, is the clock reference: sigma_t0 ~ sigma_t / sqrt(N).
# MCP: template of the normalised pulse (average of aligned pulses), fitted with time shift, scale, offset.

CLK_WIN = (-1.0, 4.5)   # clock snippet around a rising edge [ns]: edge, high level, falling edge
TPL_STEP = 0.02         # template grid [ns]
N_TPL = 3000            # good-pulse events used to build the templates


def template_fit(x, y, tpl, iters=4):
    """Least squares y = A*T(x - tau) + B for every row of x, y (n, m) [ns, any unit]; Gauss-Newton from tau = 0.
    Returns tau [ns], A, rms of the residuals."""
    g, T, dT = tpl
    tau = np.zeros(len(x))
    for _ in range(iters):
        u = x - tau[:, None]
        f, d = np.interp(u, g, T), np.interp(u, g, dT)
        X = np.stack([f, np.ones_like(f), -d], -1)                    # d/d(params) of A*T + B - (A*dtau)*T'
        M = np.einsum('nmi,nmj->nij', X, X) + 1e-9 * np.eye(3)
        p = np.linalg.solve(M, np.einsum('nmi,nm->ni', X, y)[..., None])[..., 0]
        tau += np.clip(p[:, 2] / np.where(p[:, 0] != 0, p[:, 0], np.nan), -0.2, 0.2)
    u = x - tau[:, None]
    f = np.interp(u, g, T)
    A = np.einsum('nm,nm->n', f - f.mean(1, keepdims=True), y) / np.einsum('nm,nm->n', f - f.mean(1, keepdims=True), f)
    res = y - (A[:, None] * f + (y - A[:, None] * f).mean(1, keepdims=True))
    return tau, A, res.std(1)


def make_template(x, y, level, lo, hi):
    """Binned mean of the (x, y) points on a TPL_STEP grid in [lo, hi], shifted so that the rising crossing of
    `level` nearest to 0 is at x = 0. Returns (grid, template, derivative)."""
    g = np.arange(lo, hi + TPL_STEP / 2, TPL_STEP)
    k = np.clip(np.round((x - lo) / TPL_STEP).astype(int), 0, len(g) - 1)
    n = np.bincount(k, minlength=len(g))
    T = np.bincount(k, y, minlength=len(g)) / np.maximum(n, 1)
    ok = n > 0
    T = np.interp(g, g[ok], T[ok])
    up = np.nonzero((T[:-1] < level) & (T[1:] >= level))[0]
    i = up[np.argmin(np.abs(g[up]))]
    g = g - (g[i] + (level - T[i]) / (T[i + 1] - T[i]) * TPL_STEP)
    return g, T, np.gradient(T, TPL_STEP)


def clock_snippets(w, e, dt):
    """Normalised clock samples around every rising edge e [ns]: (edges kept, x = t - e [ns], y), fixed length."""
    lo, mid, hi = clock_levels(w)
    v = (w - mid) / (0.5 * (hi - lo) / 0.4)          # ~[-1, 1]: 30%..70% levels -> -0.4..0.4
    k0 = np.floor((e + CLK_WIN[0]) / dt).astype(int)
    m = int(round((CLK_WIN[1] - CLK_WIN[0]) / dt)) + 1
    ok = (k0 >= 0) & (k0 + m <= len(w))
    k = k0[ok][:, None] + np.arange(m)
    return e[ok], k * dt - e[ok][:, None], v[k]


def mcp_snippet(w, base, amp, t, dt, win):
    """Normalised (positive, amplitude 1) MCP samples in t + win [ns]: x = t_sample - t, y."""
    k0 = int(np.floor((t + win[0]) / dt))
    m = int(round((win[1] - win[0]) / dt)) + 1
    if k0 < 0 or k0 + m > len(w):
        return None, None
    k = k0 + np.arange(m)
    return k * dt - t, (base - w[k]) / amp


def multiedge_phase(t, e, T_, nedges):
    """delta = t - (t0 + n*T), with t_j = t0 + j*T fitted on the template edge times e (nedges nearest to t, 0 = all).
    Returns (delta [ns], fitted period T [ns], rms of the line residuals [ns])."""
    if nedges:
        e = e[np.sort(np.argsort(np.abs(e - t))[:nedges])]
    if len(e) < 2:
        return np.nan, np.nan, np.nan
    j = np.round((e - e[0]) / T_)
    for _ in range(2):                                 # second pass without the edges off the line by > 150 ps
        p = np.polyfit(j, e, 1)
        r = e - np.polyval(p, j)
        keep = np.abs(r) < 0.15
        if keep.all() or keep.sum() < 2:
            break
        j, e = j[keep], e[keep]
    T, t0 = p
    return t - (t0 + np.round((t - t0) / T) * T), T, r.std()


def build_templates(h4files, a):
    """Clock and MCP templates from the first N_TPL good pulses of the given H4DAQ files (two refinement passes:
    first aligned on single edges / CFD, then on the template fits). Also returns snippets for the plots."""
    import uproot
    M, C = [], []
    for h4 in h4files:
        for x in uproot.open(str(h4) + ':H4tree')['digiSampleValue'].array(library='np'):
            W = x.reshape(NCH, NSAMP).astype(float)
            m = W[a.mcp_ch]
            if np.median(m[:100]) - m.min() > a.min_amp and m.min() > a.wmin_sat:
                M.append(m); C.append(W[a.clock_ch])
            if len(M) >= N_TPL:
                break
        if len(M) >= N_TPL:
            break
    if len(M) < 100:
        raise SystemExit(f'[ERROR] only {len(M)} good MCP pulses to build the templates')
    # clock
    snips = [clock_snippets(c, clock_edges(c, a.dt), a.dt) for c in C]
    tc = None
    for _ in range(3):
        xs, ys = [], []
        for e, x, y in snips:
            if not len(e):
                continue
            tau = template_fit(x, y, tc)[0] if tc else 0.
            xs.append((x - np.atleast_1d(tau)[:, None]).ravel()); ys.append(y.ravel())
        tc = make_template(np.concatenate(xs), np.concatenate(ys), 0., CLK_WIN[0] - 0.5, CLK_WIN[1] + 0.5)
    # MCP
    P = []
    for m in M:
        amp, t, i, _ = mcp_pulse(m, a.dt, a.cfd)
        base = m[i] + amp
        x, y = mcp_snippet(m, base, amp, t, a.dt, (-3.0, 6.0)) if np.isfinite(t) else (None, None)
        if x is not None:
            P.append((x, y))
    X, Y = np.array([p[0] for p in P]), np.array([p[1] for p in P])
    tm = make_template(X.ravel(), Y.ravel(), a.cfd, -3.5, 6.5)
    for _ in range(2):
        sel = (X >= a.mcp_window[0]) & (X <= a.mcp_window[1])
        tau = np.array([template_fit(x[s][None], y[s][None], tm)[0][0] for x, y, s in zip(X, Y, sel)])
        tm = make_template((X - tau[:, None]).ravel(), Y.ravel(), a.cfd, -3.5, 6.5)
        peak = tm[1].max()
        tm = make_template(tm[0], tm[1] / peak, a.cfd, -3.5, 6.5)  # amplitude 1, 0 at the CFD fraction
    print(f'templates from {len(M)} good pulses ({len(snips)} clock waveforms)')
    return dict(clock=tc, mcp=tm, clock_x=np.concatenate(xs)[:200000], clock_y=np.concatenate(ys)[:200000],
                mcp_x=(X - tau[:, None]).ravel(), mcp_y=Y.ravel())


def analyze_waveforms(fname, mcp_ch, clock_ch, dt, frac, min_amp, wmin_sat, edge='previous', tpl=None, a=None):
    """Per H4DAQ event of one spill: event time [us], amp, t_cfd [ns], delta [ns], min sample, noise, period [ns].
    With tpl (build_templates) and a.mcp_method / a.clock_method: MCP time from the pulse template fit (t_fit) and
    delta from the multi-edge clock fit; delta_edge = same pulse time - nearest single edge, for comparison.
    Also the MCP and clock waveforms of the first N_WF good pulses, for the plots: array (n, 2, NSAMP)."""
    import uproot
    a_ = a
    a = uproot.open(fname + ':H4tree').arrays(['evtNumber', 'evtTime', 'digiChannel', 'digiSampleValue'], library='np')
    n = len(a['evtTime'])
    out = {k: np.full(n, np.nan) for k in ('amp', 't_cfd', 'delta', 'wmin', 'noise', 'clk_period',
                                           't_fit', 'delta_edge', 'clk_res', 'fit_rms')}
    out['evtTime'] = np.array([x[0] for x in a['evtTime']], np.int64)
    out['evtNumber'] = a['evtNumber'].astype(np.int64)
    layout = np.repeat(np.arange(NCH), NSAMP)
    wf = []
    for k in range(n):
        if not np.array_equal(a['digiChannel'][k], layout):
            raise RuntimeError(f'{fname} event {k}: unexpected digitizer layout (expected {NCH}x{NSAMP})')
        W = a['digiSampleValue'][k].reshape(NCH, NSAMP)
        m = W[mcp_ch]
        quick = np.median(m[:100]) - m.min()
        out['wmin'][k] = m.min()
        if quick < min_amp:          # no MCP pulse: amplitude only
            out['amp'][k] = quick
            continue
        amp, t, i, noise = mcp_pulse(m, dt, frac)
        e = clock_edges(W[clock_ch], dt)
        out['amp'][k], out['t_cfd'][k], out['noise'][k] = amp, t, noise
        out['clk_period'][k] = np.diff(e).mean() if len(e) > 2 else np.nan
        if tpl is not None and np.isfinite(t):
            if a_.mcp_method == 'template':
                x, y = mcp_snippet(m, m[i] + amp, amp, t, dt, a_.mcp_window)
                if x is None:
                    t = np.nan
                else:
                    tau, _, out['fit_rms'][k] = (v[0] for v in template_fit(x[None], y[None], tpl['mcp']))
                    t = t + tau
                out['t_fit'][k] = t
            out['delta_edge'][k] = clock_phase(t, e, edge)
            if a_.clock_method == 'multiedge':
                e0, x, y = clock_snippets(W[clock_ch].astype(float), e, dt)
                et = e0 + template_fit(x, y, tpl['clock'])[0] if len(e0) else e0
                out['delta'][k], out['clk_period'][k], out['clk_res'][k] = multiedge_phase(t, et, PERIOD / 1e3, a_.clock_nedges)
            else:
                out['delta'][k] = out['delta_edge'][k]
        else:
            out['delta'][k] = clock_phase(t, e, edge)
        if len(wf) < N_WF and good_pulse({c: out[c][k] for c in ('amp', 'wmin', 't_cfd', 'delta')}, min_amp, wmin_sat):
            wf.append(W[[mcp_ch, clock_ch]])
    return out, wf


def clock_phase(t, e, edge):
    """delta = t - reference clock edge [ns]. 'previous': last edge before t, delta in [0, T).
    'nearest': closest edge, delta in [-T/2, T/2) (shorter distance on the DRS4 time base, which is not
    calibrated). Both are used modulo T afterwards, so they define the same clock cycle."""
    if edge == 'previous':
        before = e[e <= t]
        return t - before.max() if len(before) else np.nan
    return t - e[np.argmin(np.abs(e - t))] if len(e) else np.nan

# ----------------------------------------------------------------------------- 2. matching

def match_times(x_us, y_ps, window_us, n_start=10, iters=3):
    """Align H4DAQ times x [us] with TOFHIR trigger times y [ps] of one spill.
    Returns (index into y for each x, or -1; residual [us]). The start offset is chosen among the first
    n_start H4DAQ events (TOFHIR can miss triggers) as the one with most matches."""
    x = (x_us - x_us[0]).astype(float)
    y = (y_ps - y_ps[0]).astype(float) / 1e6
    best = None
    for k in range(min(n_start, len(x))):
        a, b = -x[k], 1.0
        for _ in range(iters):
            p = a + b * x
            j = np.clip(np.searchsorted(y, p), 1, len(y) - 1)
            j = np.where(np.abs(y[j - 1] - p) < np.abs(y[j] - p), j - 1, j)
            r = y[j] - p
            m = np.abs(r) < window_us
            if m.sum() < 10:
                break
            b, a = np.polyfit(x[m], y[j][m], 1)
        if best is None or m.sum() > best[0]:
            best = (m.sum(), j, r, m)
    _, j, r, m = best
    idx = np.where(m, j, -1)
    # one TOFHIR trigger for at most one H4DAQ event: keep the closest
    for v in np.unique(idx[idx >= 0]):
        dup = np.nonzero(idx == v)[0]
        if len(dup) > 1:
            idx[dup[np.argsort(np.abs(r[dup]))[1:]]] = -1
    return idx, r

# ----------------------------------------------------------------------------- 3. time frame

def wrap(x, period=PERIOD):
    return np.mod(x + period / 2, period) - period / 2


def phase_constant(t192, delta_ps, period=PERIOD):
    """Circular mean c of u = (t192 - delta) mod T, and the wrapped residuals u - c."""
    u = np.mod(t192 - delta_ps, period)
    c = np.angle(np.mean(np.exp(2j * np.pi * u / period))) * period / (2 * np.pi)
    return c, wrap(u - c, period)


def mcp_time(t192, delta_ps, c, period=PERIOD):
    """MCP time in the TOFHIR frame [ps, float relative to t192]: returns t_mcp - t192 (int64-safe offset)."""
    return -c - wrap(np.mod(t192 - delta_ps, period) - c, period)

# ----------------------------------------------------------------------------- driver

def tofhir_triggers(fname, start):
    """(chain entry, t192 [ps]) of the entries of one reco file with a ch192 hit, time-ordered."""
    import uproot
    t = uproot.open(fname + ':data').arrays(['channelIdx', 'time'], library='np')
    ci = np.stack(t['channelIdx'])[:, CH192]
    ev = np.nonzero(ci >= 0)[0]
    t192 = np.array([t['time'][i][ci[i]] for i in ev], np.int64)
    o = np.argsort(t192)
    return start + ev[o], t192[o]


def process(a, ROOT):
    cfg = ps.read_cfg(a.cfg)
    runs = ps.parse_runs(cfg['runs'])
    label = ps.run_label(runs, cfg)
    chain, (starts, owners) = ps.build_chain(ROOT, a.reco, runs, a.vov)
    sig = ps.chain_signature(chain, starts)
    files = [f.GetTitle() for f in chain.GetListOfFiles()]
    cols = {k: [] for k in ('entry', 'run', 'spill', 'evtNumber', 't192', 'match_res_us',
                            'amp', 't_cfd', 'delta', 'wmin', 'noise', 'clk_period', 't_fit', 'delta_edge', 'clk_res', 'fit_rms')}
    stats, waves = [], []
    tpl = None
    if a.mcp_method == 'template' or a.clock_method == 'multiedge':
        h4s = []
        for f, run in zip(files, owners):
            spill = int(Path(f).name.split('_')[0])
            h4 = Path(a.h4daq) / str(run) / f'{spill:04d}.root'
            if (int(run), spill) not in BAD_SPILLS and h4.is_file() and h4.stat().st_size > 0:
                h4s.append(h4)
        tpl = build_templates(h4s, a)
    for f, start, run in zip(files, starts, owners):
        spill = int(Path(f).name.split('_')[0])
        if (int(run), spill) in BAD_SPILLS:
            print(f'[WARN] run {run} spill {spill}: in BAD_SPILLS, skipped')
            continue
        h4 = Path(a.h4daq) / str(run) / f'{spill:04d}.root'
        if not h4.is_file():
            print(f'[WARN] run {run} spill {spill}: no H4DAQ file {h4}, skipped')
            continue
        entry, t192 = tofhir_triggers(f, start)
        if len(t192) < 10 or h4.stat().st_size == 0:
            print(f'[WARN] run {run} spill {spill}: {len(t192)} ch192 triggers, H4DAQ file of {h4.stat().st_size} bytes, skipped')
            continue
        w, wf = analyze_waveforms(str(h4), a.mcp_ch, a.clock_ch, a.dt, a.cfd, a.min_amp, a.wmin_sat, a.clock_edge, tpl, a)
        if len(w['evtTime']) < 10:
            print(f'[WARN] run {run} spill {spill}: {len(w["evtTime"])} H4DAQ events, skipped')
            continue
        waves += wf
        idx, res = match_times(w['evtTime'], t192, a.match_window)
        m = idx >= 0
        if not m.any():
            print(f'[WARN] run {run} spill {spill}: no match, skipped')
            continue
        stats.append((run, spill, len(t192), len(idx), int(m.sum())))
        print(f'run {run} spill {spill:3d}: ch192 {len(t192)}, H4DAQ {len(idx)}, matched {m.sum()} '
              f'({m.sum() / max(len(t192), 1):.1%} of ch192), residual rms {res[m].std():.1f} us')
        cols['entry'].append(entry[idx[m]]); cols['t192'].append(t192[idx[m]])
        cols['run'].append(np.full(m.sum(), run)); cols['spill'].append(np.full(m.sum(), spill))
        cols['match_res_us'].append(res[m])
        for k in ('evtNumber', 'amp', 't_cfd', 'delta', 'wmin', 'noise', 'clk_period', 't_fit', 'delta_edge', 'clk_res', 'fit_rms'):
            cols[k].append(w[k][m])
    if not stats:
        raise SystemExit('[ERROR] no spill matched')
    o = {k: np.concatenate(v) for k, v in cols.items()}
    order = np.argsort(o['entry'])
    o = {k: v[order] for k, v in o.items()}
    good = good_pulse(o, a.min_amp, a.wmin_sat)
    c, r = phase_constant(o['t192'][good], 1e3 * o['delta'][good])
    o['t_mcp_minus_t192'] = np.full(len(o['entry']), np.nan)
    o['t_mcp_minus_t192'][good] = mcp_time(o['t192'][good], 1e3 * o['delta'][good], c)
    o['good'] = good
    se = 0.5 * np.diff(np.percentile(r, [15.865, 84.135]))[0]
    print(f'{label}: {len(o["entry"])} matched triggers, {good.sum()} with a good MCP pulse; '
          f'phase constant c = {c:.0f} ps, t192 jitter (68% half-width) {se:.0f} ps, '
          f'|u-c| > {PERIOD / 4:.0f} ps: {np.mean(np.abs(r) > PERIOD / 4):.2%}')
    out = Path(a.output) / label / 'mcp'
    out.mkdir(parents=True, exist_ok=True)
    T = {} if tpl is None else {f'tpl_{k}_{n}': v for k in ('clock', 'mcp') for n, v in zip(('grid', 'y'), tpl[k][:2])}
    np.savez_compressed(out / a.name, **o, phase_c=c, runs=runs, chain_sig=sig, period=PERIOD,
                        settings=str(vars(a)), spill_stats=np.array(stats), **T)
    print(f'written {out / a.name}')
    pdir = Path(a.plotdir) / label / ('' if a.name == 'mcp_hits.npz' else Path(a.name).stem)
    plot(o, r, c, stats, pdir)
    plot_waveforms(o, np.array(waves[::len(waves) // 2000 + 1]), a, pdir)
    if tpl is not None:
        plot_templates(o, tpl, a, pdir)


def good_pulse(o, min_amp, wmin_sat):
    """MCP pulse above threshold, not saturated, with a CFD time and a clock phase."""
    return (o['amp'] > min_amp) & (o['wmin'] > wmin_sat) & np.isfinite(o['t_cfd']) & np.isfinite(o['delta'])

# ----------------------------------------------------------------------------- plots

def plot(o, r, c, stats, pdir):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    pdir.mkdir(parents=True, exist_ok=True)
    if Path(ps.INDEX_PHP).is_file():
        shutil.copy(ps.INDEX_PHP, pdir / 'index.php')
    g = o['good']
    fig, ax = plt.subplots(2, 3, figsize=(16, 9))
    ax[0, 0].hist(o['amp'], bins=200, range=(0, 4000), histtype='step')
    ax[0, 0].set_yscale('log'); ax[0, 0].set_title('MCP amplitude (all matched triggers)'); ax[0, 0].set_xlabel('ADC')
    ax[0, 1].hist(o['t_cfd'][g], bins=200, histtype='step'); ax[0, 1].set_title('MCP CFD time in the window'); ax[0, 1].set_xlabel('ns')
    ax[0, 2].hist(o['delta'][g], bins=100, range=(-3.5, 6.5), histtype='step')
    ax[0, 2].set_title('delta = t_CFD - reference clock edge'); ax[0, 2].set_xlabel('ns')
    ax[1, 0].hist(np.mod(o['t192'][g] - 1e3 * o['delta'][g], PERIOD) / 1e3, bins=125, range=(0, 6.25), histtype='step', label='(t192 - delta) mod T')
    ax[1, 0].hist(np.mod(o['t192'][g], PERIOD) / 1e3, bins=125, range=(0, 6.25), histtype='step', label='t192 mod T')
    ax[1, 0].axvline(np.mod(c, PERIOD) / 1e3, color='k', ls='--'); ax[1, 0].legend(fontsize=8)
    ax[1, 0].set_title('clock phase check (peak = common clock, correct match)'); ax[1, 0].set_xlabel('ns')
    ax[1, 1].hist(o['match_res_us'], bins=100, histtype='step'); ax[1, 1].set_title('H4DAQ-TOFHIR match residual'); ax[1, 1].set_xlabel('us')
    st = np.array(stats)
    x = np.arange(len(st))
    ax[1, 2].plot(x, st[:, 4] / st[:, 2], 'o', ms=3, label='matched / ch192')
    ax[1, 2].plot(x, st[:, 4] / st[:, 3], 's', ms=3, label='matched / H4DAQ')
    ax[1, 2].set_ylim(0.9, 1.005); ax[1, 2].legend(fontsize=8); ax[1, 2].set_xlabel('spill'); ax[1, 2].set_title('matching efficiency')
    fig.tight_layout(); fig.savefig(pdir / 'mcp_reco.png', dpi=100); plt.close(fig)
    # phase constant per spill: must be stable
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    key = 1000 * o['run'] + o['spill']
    ks = np.unique(key[g])
    sp = np.arange(len(ks))
    cs = [phase_constant(o['t192'][g & (key == s)], 1e3 * o['delta'][g & (key == s)])[0] for s in ks]
    ax[0].plot(sp, wrap(np.array(cs) - c), 'o', ms=3); ax[0].set_xlabel('spill, all runs in sequence'); ax[0].set_ylabel('c(spill) - c [ps]')
    ax[0].set_title('phase constant per spill')
    ax[1].hist(r, bins=125, range=(-PERIOD / 2, PERIOD / 2), histtype='step'); ax[1].set_xlabel('u - c [ps]')
    ax[1].set_title('t192 jitter w.r.t. the MCP (must be << T/2)')
    fig.tight_layout(); fig.savefig(pdir / 'mcp_phase.png', dpi=100); plt.close(fig)
    print(f'plots in {pdir}')


def plot_templates(o, tpl, a, pdir):
    """Clock and MCP templates with the aligned samples, and the per-event quality of the template fits."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.colors import LogNorm
    g = o['good']
    fig, ax = plt.subplots(2, 3, figsize=(18, 9))
    for axx, k, rng, title in ((ax[0, 0], 'clock', ((CLK_WIN[0], CLK_WIN[1]), (-1.6, 1.6)), 'clock: aligned edge snippets and template'),
                               (ax[0, 1], 'mcp', ((-3, 6), (-0.3, 1.2)), 'MCP: aligned normalised pulses and template')):
        h = axx.hist2d(tpl[f'{k}_x'], tpl[f'{k}_y'], bins=(200, 120), range=rng, norm=LogNorm(), cmap='Blues')
        axx.plot(tpl[k][0], tpl[k][1], color='#d62728', lw=1.5, label='template')
        axx.legend(); axx.set(title=title, xlabel='t - fitted time [ns]')
    ax[0, 1].axvspan(*a.mcp_window, color='#2ca02c', alpha=0.1, label='fit window'); ax[0, 1].legend()
    ax[0, 2].hist(1e3 * o['clk_res'][g], bins=100, range=(0, 60), histtype='step')
    ax[0, 2].set(title=f'RMS of the edge times around the line t0 + j*T: median {1e3 * np.nanmedian(o["clk_res"][g]):.1f} ps', xlabel='ps')
    ax[1, 0].hist(1e3 * o['clk_period'][g], bins=100, range=(PERIOD - 40, PERIOD + 40), histtype='step')
    ax[1, 0].axvline(PERIOD, color='k', ls='--'); ax[1, 0].set(title=f'fitted clock period: SD {1e3 * np.nanstd(o["clk_period"][g]):.1f} ps', xlabel='ps')
    d = 1e3 * (o['delta'][g] - o['delta_edge'][g])
    d = (d + PERIOD / 2) % PERIOD - PERIOD / 2
    ax[1, 1].hist(d, bins=120, range=(-150, 150), histtype='step')
    q = np.nanpercentile(d, [16, 84])
    ax[1, 1].set(title=f'delta(multi-edge) - delta(nearest edge): 68% half-width {(q[1] - q[0]) / 2:.1f} ps', xlabel='ps')
    tt = 1e3 * (o['t_fit'][g] - o['t_cfd'][g])
    if np.isfinite(tt).any():   # only with --mcp-method template
        ax[1, 2].hist2d(o['amp'][g], tt, bins=(100, 100), range=((0, 2000), (-300, 300)), norm=LogNorm(), cmap='Blues')
        ax[1, 2].set(title='t_template - t_CFD vs amplitude', xlabel='amplitude [ADC]', ylabel='ps')
    fig.tight_layout(); fig.savefig(pdir / 'mcp_templates.png', dpi=100); plt.close(fig)


def plot_waveforms(o, waves, a, pdir):
    """Typical MCP signal (mcp_signal.png) and how the fine time is obtained (mcp_fine_time.png, mcp_clock.png)."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.colors import LogNorm
    dt, grid = a.dt, np.arange(-4, 8.001, 0.05)
    P = []                                              # (amp, t_cfd, pulse, clock, edges, delta)
    for mcp, clk in waves.astype(float):
        amp, t, i, _ = mcp_pulse(mcp, dt, a.cfd)
        e = clock_edges(clk, dt)
        P.append((amp, t, mcp[i] + amp - mcp, clk, e, clock_phase(t, e, a.clock_edge)))
    x = np.arange(NSAMP) * dt
    amps = np.array([p[0] for p in P])
    ali = np.array([np.interp(grid, x - p[1], p[2]) for p in P])     # aligned on t_CFD
    norm = ali / amps[:, None]
    ref = int(np.argsort(amps)[len(amps) // 2])                      # example event: median amplitude

    # typical signal
    fig, ax = plt.subplots(2, 2, figsize=(14, 10))
    for p in P[:: max(len(P) // 40, 1)]:
        ax[0, 0].plot(x - p[1], p[2], lw=0.6, alpha=0.6)
    ax[0, 0].set(xlim=(-4, 8), title='MCP pulses, baseline subtracted and inverted (40 examples)', xlabel='t - t_CFD [ns]', ylabel='ADC')
    tt = np.broadcast_to(grid, norm.shape)
    h = ax[0, 1].hist2d(tt.ravel(), norm.ravel(), bins=(len(grid) - 1, 120), range=((-4, 8), (-0.3, 1.2)), norm=LogNorm(), cmap='Blues')
    fig.colorbar(h[3], ax=ax[0, 1])
    ax[0, 1].plot(grid, np.median(norm, axis=0), color='#d62728', lw=1.5, label='median pulse')
    ax[0, 1].legend(); ax[0, 1].set(title=f'{len(P)} pulses normalised to their amplitude', xlabel='t - t_CFD [ns]', ylabel='pulse / amplitude')
    q = np.unique(np.percentile(amps, [0, 25, 50, 75, 100]))
    for lo, hi in zip(q[:-1], q[1:]):
        m = (amps >= lo) & (amps <= hi)
        ax[1, 0].plot(grid, np.median(norm[m], axis=0), label=f'{lo:.0f}-{hi:.0f} ADC')
    ax[1, 0].set(xlim=(-2, 3), title='Median pulse per amplitude quartile', xlabel='t - t_CFD [ns]', ylabel='pulse / amplitude')
    ax[1, 0].legend()
    b, sat = np.linspace(0, 4000, 201), o['wmin'] <= a.wmin_sat
    for m, l, col in ((~sat & (o['amp'] <= a.min_amp), f'amplitude <= {a.min_amp:g} ADC', '#999999'),
                      (o['good'], 'good pulses', '#1f77b4'), (sat, f'saturated (minimum <= {a.wmin_sat:g} ADC)', '#d62728')):
        ax[1, 1].hist(o['amp'][m], bins=b, histtype='stepfilled', alpha=0.6, label=f'{l}: {m.sum()}', color=col)
    ax[1, 1].axvline(a.min_amp, color='k', ls='--'); ax[1, 1].set_yscale('log'); ax[1, 1].legend()
    ax[1, 1].set(title='MCP amplitude, all matched triggers', xlabel='ADC', ylabel='triggers')
    fig.tight_layout(); fig.savefig(pdir / 'mcp_signal.png', dpi=100); plt.close(fig)

    # fine time, step by step, on the example event
    amp, t, v, clk, e, delta = P[ref]
    i = int(np.argmax(v)); s = leading_edge(v, i, amp)[1]
    edge = t - delta
    fig, ax = plt.subplots(2, 2, figsize=(14, 10))
    ax[0, 0].plot(x, v / amp, label='MCP / amplitude'); ax[0, 0].plot(x, (clk - clk.min()) / np.ptp(clk) - 1.3, label='clock (shifted)')
    ax[0, 0].axvline(t, color='k', ls='--', lw=0.8); ax[0, 0].axvspan(x[max(i - 230, 0)], x[max(i - 30, 0)], color='#2ca02c', alpha=0.1, label='baseline samples')
    ax[0, 0].legend(loc='upper left', fontsize=8); ax[0, 0].set(title=f'Example event (amplitude {amp:.0f} ADC): full window', xlabel='ns')
    z = slice(max(i - 15, 0), i + 15)
    ax[0, 1].plot(x[z], v[z], 'o-', ms=4, color='#1f77b4', label='MCP samples')
    for f, l in ((0.2, '20%'), (0.8, '80%'), (a.cfd, f'CFD {a.cfd:.0%}')):
        ax[0, 1].axhline(f * amp, color='#d62728' if l.startswith('CFD') else '#999999', ls='--', lw=1, label=l)
    if len(s) >= 2:
        c = np.polyfit(s, v[s], 1)
        xf = np.array([s[0] - 1, s[-1] + 1])
        ax[0, 1].plot(x[s], v[s], 'o', color='#ff7f0e', ms=7, label='fit samples')
        ax[0, 1].plot(xf * dt, np.polyval(c, xf), color='#ff7f0e')
    ax[0, 1].axvline(t, color='k', lw=1, label=f't_CFD = {t:.3f} ns')
    ax[0, 1].legend(fontsize=8); ax[0, 1].set(title='1. MCP: linear fit of the leading edge', xlabel='ns', ylabel='ADC')
    lo, mid, hi = clock_levels(clk)
    k = int(edge / dt); z = slice(max(k - 12, 0), k + 13)
    ax[1, 0].plot(x[z], clk[z], 'o-', ms=4, color='#1f77b4', label='clock samples')
    for y, l in ((lo, '30%'), (hi, '70%'), (mid, 'mid level')):
        ax[1, 0].axhline(y, color='#d62728' if l.startswith('mid') else '#999999', ls='--', lw=1, label=l)
    s = clock_edge_samples(clk, k, lo, hi)
    if len(s) >= 2:
        c = np.polyfit(s, clk[s], 1)
        xf = np.array([s[0] - 1, s[-1] + 1])
        ax[1, 0].plot(x[s], clk[s], 'o', color='#ff7f0e', ms=7, label='fit samples')
        ax[1, 0].plot(xf * dt, np.polyval(c, xf), color='#ff7f0e')
    ax[1, 0].axvline(edge, color='k', lw=1, label=f'edge = {edge:.3f} ns')
    ax[1, 0].legend(fontsize=8); ax[1, 0].set(title='2. Clock: linear fit of the rising edge', xlabel='ns', ylabel='ADC')
    ax[1, 1].plot(x, v / amp, label='MCP / amplitude'); ax[1, 1].plot(x, (clk - clk.min()) / np.ptp(clk) - 1.3, label='clock (shifted)')
    for t_e in e:
        ax[1, 1].axvline(t_e, color='#999999', lw=0.6)
    ax[1, 1].plot([edge] * 2, [-1.4, 1.1], color='k'); ax[1, 1].plot([t] * 2, [-1.4, 1.1], color='k')
    ax[1, 1].annotate('', (t, 1.05), (edge, 1.05), arrowprops=dict(arrowstyle='<->', color='#d62728', lw=1.5))
    ax[1, 1].text(max(t, edge) + 0.4, 1.02, f'delta = {1e3 * delta:.0f} ps', color='#d62728')
    ax[1, 1].set(xlim=(t - 12, t + 12), title=f"3. delta = t_CFD - clock edge ('{a.clock_edge}'); grey: all rising edges", xlabel='ns')
    ax[1, 1].legend(loc='upper left', fontsize=8)
    fig.tight_layout(); fig.savefig(pdir / 'mcp_fine_time.png', dpi=100); plt.close(fig)

    # clock
    fig, ax = plt.subplots(1, 3, figsize=(18, 5))
    g = o['good']
    clk_n = np.concatenate([(p[3] - p[3].min()) / np.ptp(p[3]) for p in P])
    near = np.concatenate([x - p[4][np.argmin(np.abs(p[4][:, None] - x), axis=0)] for p in P])
    h = ax[0].hist2d(near, clk_n, bins=(125, 100), range=((-3.5, 3.5), (-0.05, 1.05)), norm=LogNorm(), cmap='Blues')
    fig.colorbar(h[3], ax=ax[0])
    ax[0].set(title=f'Clock waveforms ({len(P)} events), aligned to the nearest rising edge', xlabel='t - edge [ns]', ylabel='normalised')
    d = np.concatenate([np.diff(p[4]) for p in P])
    ax[1].hist(1e3 * d, bins=120, range=(PERIOD - 300, PERIOD + 300), histtype='step')
    ax[1].axvline(PERIOD, color='k', ls='--'); ax[1].set(title=f'Distance of consecutive rising edges: mean {1e3 * d.mean():.1f}, SD {1e3 * d.std():.1f} ps', xlabel='ps')
    ax[2].hist(1e3 * o['clk_period'][g], bins=100, range=tuple(np.nanpercentile(1e3 * o['clk_period'][g], [0.1, 99.9])), histtype='step')
    ax[2].axvline(PERIOD, color='k', ls='--'); ax[2].set(title='Mean clock period per event (good pulses)', xlabel='ps')
    fig.tight_layout(); fig.savefig(pdir / 'mcp_clock.png', dpi=100); plt.close(fig)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--cfg', required=True, help='step1 cfg, as for preliminary_selection.py (runs, Vov)')
    p.add_argument('--vov', type=float, default=None, help='same as preliminary_selection.py (file selection)')
    p.add_argument('--reco', default=ps.RECO)
    p.add_argument('--h4daq', default=H4DAQ, help='H4DAQ dataTree folder: <h4daq>/<run>/<spill:04d>.root')
    p.add_argument('--output', default=NPZ, help='writes <output>/<label>/mcp/mcp_hits.npz')
    p.add_argument('--plotdir', default=PLOTDIR)
    p.add_argument('--name', default='mcp_hits.npz', help='output file name in <output>/<label>/mcp/ (for variants)')
    p.add_argument('--mcp-ch', type=int, default=1, help='digitizer channel of the MCP')
    p.add_argument('--clock-ch', type=int, default=3, help='digitizer channel of the common clock')
    p.add_argument('--clock-edge', choices=['previous', 'nearest'], default='nearest',
                   help='clock edge used for the MCP phase delta')
    p.add_argument('--clock-method', choices=['multiedge', 'edge'], default='multiedge',
                   help="clock reference: line fit of all template-fitted edges (TB2025 slide 6) or one edge (--clock-edge)")
    p.add_argument('--clock-nedges', type=int, default=0, help='multiedge: fit only the N edges nearest the MCP (0 = all)')
    p.add_argument('--mcp-method', choices=['template', 'cfd'], default='template',
                   help='MCP time: pulse template fit or linear CFD on the leading edge')
    p.add_argument('--mcp-window', type=float, nargs=2, default=[-1.0, 0.6], metavar=('LO', 'HI'),
                   help='template fit window around the CFD time [ns]')
    p.add_argument('--dt', type=float, default=0.2, help='digitizer sample period [ns] (5 GS/s)')
    p.add_argument('--cfd', type=float, default=0.5, help='CFD fraction')
    p.add_argument('--min-amp', type=float, default=100., help='MCP amplitude threshold [ADC]')
    p.add_argument('--wmin-sat', type=float, default=20., help='saturated if the waveform minimum is <= this [ADC]')
    p.add_argument('--match-window', type=float, default=300., help='H4DAQ-TOFHIR match window [us]')
    a = p.parse_args()
    if a.vov is None:
        a.vov = float(ps.read_cfg(a.cfg).get('vov', ['3.0'])[0])
    import ROOT
    ROOT.gROOT.SetBatch(True)
    process(a, ROOT)


if __name__ == '__main__':
    main()
