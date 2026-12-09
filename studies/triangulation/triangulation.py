#!/usr/bin/env python3
"""Three-detector triangulation of the DUT bar time resolution, without tL-tR.

For each DUT bar and each REF pair (R1, R2) the script does the following.

1. It selects the "triangle" events, where the same DUT hit is accepted in both REF samples.
2. It re-derives all channel corrections from raw times on *disjoint* training events
   (the single-REF events of the two samples), then evaluates them on the triangle events.
   - Corrections: time walk polN(energy) and a binned phase lookup, for DUT L, DUT R,
     R1 L/R and R2 L/R. The corrections are fitted iteratively against the other
     detector's average time.
   - The direct tDiff correction is pol3(eL/eR) + phase(mean), the scheme used for Method A. It is
     always a pol3, whatever the --walk-degree of the other corrections.
3. It solves the triangle Var(D-R1), Var(D-R2), Var(R1-R2) for sigma_D, sigma_R1, sigma_R2.
   It then decomposes the DUT channels: sigma_L, sigma_R(DUT), cov(tL,tR), rho.
4. It compares sigma_D with Method A, sigma(tL-tR)/2, on the same events. Both the direct
   and the matched corrected difference are used.

Every number is computed with three resolution metrics: RMS, effective sigma (half the
shortest 68.27% interval) and a Gaussian core. Uncertainties come from an event bootstrap
that resamples the triangle events and, by default, also the training events with the
corrections refitted.

Cross-checks:
(a) a two-fold split inside the triangle sample;
(b) the archived in-sample production corrections, read from the original flat files. Only for the runs
    that have them (4194, 4257, 4281, 4291), and only on the triangle events present there; skipped otherwise.

Input: the .npz files of preliminary_selection.py (raw times, intercalibrated energies, phases); see tri_io.py.

Example:
    python3 studies/triangulation/triangulation.py --run 4281 --threshold 10 --bars 7 \
        --ref-pairs 8,9 7,8 7,9
"""
import argparse
import csv
import itertools
import os
import time
from pathlib import Path

# Multi-threaded BLAS makes the many small fits slower (thread contention on lxplus).
for _v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '1')

import numpy as np
from scipy.optimize import curve_fit
from scipy.stats import norm

import tri_io
from corrections import ChannelCorrection, inlier

METRICS = ('rms', 'eff', 'core')
TDIFF_DEGREE = 3   # walk vs eL/eR of the Method A tDiff

# ----------------------------------------------------------------------------- metrics

def sigma_eff(x):
    """Half-width of the shortest interval that contains 68.27% of the values."""
    x = np.sort(x)
    n = len(x)
    k = int(np.ceil(0.6827 * n))
    if n < 10 or k >= n:
        return np.nan
    return 0.5 * np.min(x[k - 1:] - x[:n - k + 1])


def _trunc_factor(w):
    # Variance of a unit Gaussian truncated to +-w.
    return 1. - 2. * w * norm.pdf(w) / (2. * norm.cdf(w) - 1.)


def core_gauss(x, window=2.0, iters=50):
    """Self-consistent Gaussian core in mu +- window*sigma.

    The method iterates: mu = mean in the window, sigma^2 = variance in the window divided
    by the truncation factor, then the window is recentred. For Gaussian data it is
    equivalent to a Gaussian fit in +-window*sigma, but has no binning or fit-convergence
    issues. Returns (sigma, mu, lo, hi, n_in).
    """
    c = _trunc_factor(window)
    mu, s = np.median(x), sigma_eff(x)
    if not np.isfinite(s) or s <= 0:
        return np.nan, np.nan, np.nan, np.nan, 0
    for _ in range(iters):
        sel = np.abs(x - mu) < window * s
        if sel.sum() < 10:
            return np.nan, np.nan, np.nan, np.nan, int(sel.sum())
        mu_new, s_new = x[sel].mean(), np.sqrt(x[sel].var(ddof=1) / c)
        done = abs(s_new - s) < 1e-4 * s and abs(mu_new - mu) < 1e-4 * s
        mu, s = mu_new, s_new
        if done:
            break
    return s, mu, mu - window * s, mu + window * s, int((np.abs(x - mu) < window * s).sum())


def variance(x, metric, window):
    if metric == 'rms':
        return np.var(x, ddof=1)
    if metric == 'eff':
        return sigma_eff(x) ** 2
    return core_gauss(x, window)[0] ** 2


def binned_fit(x, lo, hi, nbins=40):
    """Binned chi2 Gaussian fit in [lo, hi] (cross-check of the core estimator)."""
    h, e = np.histogram(x, bins=nbins, range=(lo, hi))
    c = 0.5 * (e[1:] + e[:-1])
    if h.sum() < 20:
        return np.nan, np.nan
    f = lambda t, a, m, s: a * np.exp(-0.5 * ((t - m) / s) ** 2)
    try:
        p, cov = curve_fit(f, c, h, p0=[h.max(), np.average(c, weights=h), (hi - lo) / 4],
                           sigma=np.sqrt(np.maximum(h, 1)), absolute_sigma=True, maxfev=5000)
        return abs(p[2]), np.sqrt(cov[2, 2])
    except Exception:
        return np.nan, np.nan

# ----------------------------------------------------------------------------- corrections

def as_floats(s, idx):
    """Times relative to the DUT raw tL of the same event (int64 subtraction keeps ps precision)."""
    t0 = s['tL'][idx]
    return dict(L=np.zeros(len(idx)), R=(s['tR'][idx] - t0).astype(float),
                rL=(s['rtL'][idx] - t0).astype(float), rR=(s['rtR'][idx] - t0).astype(float),
                eL=s['eL'][idx].astype(float), eR=s['eR'][idx].astype(float),
                phL=s['phL'][idx].astype(float), phR=s['phR'][idx].astype(float),
                reL=s['reL'][idx].astype(float), reR=s['reR'][idx].astype(float),
                rphL=s['rphL'][idx].astype(float), rphR=s['rphR'][idx].astype(float))


def train(sets, degree, nbins, niter):
    """Fit all corrections. sets = {k: event dict from REF sample k}, each event with one REF."""
    C = lambda: ChannelCorrection(degree, nbins)
    zero = lambda e, ph: np.zeros(len(e))
    cL, cR = zero, zero
    ref = {k: [zero, zero] for k in sets}
    for _ in range(niter):
        # REF channels against the current corrected DUT average.
        for k, s in sets.items():
            T = 0.5 * (s['L'] - cL(s['eL'], s['phL']) + s['R'] - cR(s['eR'], s['phR']))
            ref[k] = [C().fit(s['reL'], s['rphL'], s['rL'] - T),
                      C().fit(s['reR'], s['rphR'], s['rR'] - T)]
        # DUT channels against the corrected REF average (per-sample offset removed).
        yL, yR, e_l, e_r, p_l, p_r = [], [], [], [], [], []
        for k, s in sets.items():
            Rk = 0.5 * (s['rL'] - ref[k][0](s['reL'], s['rphL']) + s['rR'] - ref[k][1](s['reR'], s['rphR']))
            a, b = s['L'] - Rk, s['R'] - Rk
            yL.append(a - np.median(a)); yR.append(b - np.median(b))
            e_l.append(s['eL']); e_r.append(s['eR']); p_l.append(s['phL']); p_r.append(s['phR'])
        cat = np.concatenate
        cL = C().fit(cat(e_l), cat(p_l), cat(yL))
        cR = C().fit(cat(e_r), cat(p_r), cat(yR))
    # Direct tDiff correction (the Method A scheme): pol3(eL/eR) + phase(mean phase), whatever the walk degree.
    allv = {key: np.concatenate([s[key] for s in sets.values()]) for key in ('L', 'R', 'eL', 'eR', 'phL', 'phR')}
    cQ = ChannelCorrection(TDIFF_DEGREE, nbins).fit(allv['eL'] / allv['eR'], 0.5 * (allv['phL'] + allv['phR']), allv['L'] - allv['R'])
    return dict(L=cL, R=cR, ref=ref, Q=cQ)


def evaluate(s1, s2, corr, k1, k2):
    """Corrected per-event quantities on triangle events (s1, s2: the same events from both samples)."""
    xL = s1['L'] - corr['L'](s1['eL'], s1['phL'])
    xR = s1['R'] - corr['R'](s1['eR'], s1['phR'])
    D = 0.5 * (xL + xR)
    out = {}
    for tag, s, k in (('1', s1, k1), ('2', s2, k2)):
        rl = s['rL'] - corr['ref'][k][0](s['reL'], s['rphL'])
        rr = s['rR'] - corr['ref'][k][1](s['reR'], s['rphR'])
        out['R' + tag] = 0.5 * (rl + rr)
        out['R%sL-R%sR' % (tag, tag)] = rl - rr
        out['R%sL-D' % tag] = rl - D
        out['R%sR-D' % tag] = rr - D
    q = (s1['L'] - s1['R']) - corr['Q'](s1['eL'] / s1['eR'], 0.5 * (s1['phL'] + s1['phR']))
    R1, R2 = out.pop('R1'), out.pop('R2')
    out.update({'D-R1': D - R1, 'D-R2': D - R2, 'R1-R2': R1 - R2,
                'L-R1': xL - R1, 'L-R2': xL - R2, 'Rch-R1': xR - R1, 'Rch-R2': xR - R2,
                'tDiff_matched': xL - xR, 'tDiff_direct': q})
    return out

# ----------------------------------------------------------------------------- estimators

def sroot(v):
    """Signed square root: negative -> NaN. It is never clamped and never a sentinel value."""
    return np.sqrt(v) if np.isfinite(v) and v >= 0 else np.nan


def derive(q, metric, window):
    V = {k: variance(v, metric, window) for k, v in q.items()}
    sD2 = 0.5 * (V['D-R1'] + V['D-R2'] - V['R1-R2'])
    sR1 = 0.5 * (V['D-R1'] + V['R1-R2'] - V['D-R2'])
    sR2 = 0.5 * (V['D-R2'] + V['R1-R2'] - V['D-R1'])
    sL2 = 0.5 * ((V['L-R1'] - sR1) + (V['L-R2'] - sR2))
    sRc2 = 0.5 * ((V['Rch-R1'] - sR1) + (V['Rch-R2'] - sR2))
    cov = 0.5 * (sL2 + sRc2 - V['tDiff_matched'])
    rho = cov / np.sqrt(sL2 * sRc2) if sL2 > 0 and sRc2 > 0 else np.nan
    Am2, Ad2 = V['tDiff_matched'] / 4, V['tDiff_direct'] / 4
    r = dict(var_D=sD2, var_R1=sR1, var_R2=sR2, var_L=sL2, var_Rch=sRc2, cov_LR=cov, rho_LR=rho,
             sigma_D=sroot(sD2), sigma_R1=sroot(sR1), sigma_R2=sroot(sR2),
             sigma_L=sroot(sL2), sigma_Rch=sroot(sRc2),
             A_direct=sroot(Ad2), A_matched=sroot(Am2))
    r['delta_direct'] = r['sigma_D'] - r['A_direct']       # Method B(triangle) - Method A
    r['delta_matched'] = r['sigma_D'] - r['A_matched']
    r['ratio_D_over_Amatched'] = r['sigma_D'] / r['A_matched']
    r['pred_ratio_rho'] = np.sqrt((1 + rho) / (1 - rho)) if np.isfinite(rho) and abs(rho) < 1 else np.nan
    num, den = sL2 + sRc2 + 2 * cov, sL2 + sRc2 - 2 * cov
    r['pred_ratio_general'] = np.sqrt(num / den) if num > 0 and den > 0 else np.nan
    # REF-bar channel-level decomposition (same algebra, with D as the third detector).
    for t, s2 in (('1', sR1), ('2', sR2)):
        a, b = V['R%sL-D' % t] - sD2, V['R%sR-D' % t] - sD2
        c = 0.5 * (a + b - V['R%sL-R%sR' % (t, t)])
        r['rho_REF' + t] = c / np.sqrt(a * b) if a > 0 and b > 0 else np.nan
        r['A_REF' + t] = sroot(V['R%sL-R%sR' % (t, t)] / 4)  # REF's own sigma(tL-tR)/2
    r['negative_variance_flags'] = [k for k in ('var_D', 'var_R1', 'var_R2', 'var_L', 'var_Rch')
                                    if not (np.isfinite(r[k]) and r[k] >= 0)]
    r['variances_ps2'] = V
    return r


SCALARS = ('sigma_D', 'sigma_R1', 'sigma_R2', 'sigma_L', 'sigma_Rch', 'cov_LR', 'rho_LR',
           'A_direct', 'A_matched', 'delta_direct', 'delta_matched', 'ratio_D_over_Amatched',
           'pred_ratio_rho', 'pred_ratio_general', 'rho_REF1', 'rho_REF2', 'A_REF1', 'A_REF2',
           'var_D', 'var_R1', 'var_R2')


def all_metrics(q, window):
    return {m: derive(q, m, window) for m in METRICS}


def summarize_boot(nominal, boots):
    """Central value from the nominal sample. Uncertainty = bootstrap SD.
    Also the 16/84 percentiles and the fraction of non-finite replicates."""
    out = {}
    for m in METRICS:
        out[m] = {}
        for k in SCALARS:
            v = np.array([b[m][k] for b in boots], float)
            fin = v[np.isfinite(v)]
            e = dict(value=nominal[m][k], err=np.std(fin, ddof=1) if len(fin) > 2 else np.nan,
                     p16=np.percentile(fin, 16) if len(fin) else np.nan,
                     p84=np.percentile(fin, 84) if len(fin) else np.nan,
                     nonfinite_fraction=1 - len(fin) / max(len(v), 1))
            if k.startswith('delta'):
                e['z'] = e['value'] / e['err'] if e['err'] > 0 else np.nan
                e['p_two_sided_boot'] = 2 * min(np.mean(fin <= 0), np.mean(fin >= 0)) if len(fin) else np.nan
            out[m][k] = e
    return out


def outliers(q):
    rows = {}
    for k, v in q.items():
        med, se = np.median(v), sigma_eff(v)
        rows[k] = dict(n=len(v), median=med, rms=np.std(v, ddof=1), sigma_eff=se,
                       n_gt_500ps=int(np.sum(np.abs(v - med) > 500)),
                       n_gt_5sigeff=int(np.sum(np.abs(v - med) > 5 * se)),
                       n_gt_1000ps=int(np.sum(np.abs(v - med) > 1000)))
    return rows

# ----------------------------------------------------------------------------- plots

def plot_residuals(q, window, path, logy=False):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    keys = ['D-R1', 'D-R2', 'R1-R2', 'L-R1', 'Rch-R1', 'tDiff_matched', 'tDiff_direct', 'R1L-R1R', 'R2L-R2R']
    fig, axs = plt.subplots(3, 3, figsize=(15, 12))
    for ax, k in zip(axs.flat, keys):
        v = q[k]
        s, mu, lo, hi, nin = core_gauss(v, window)
        se, med = sigma_eff(v), np.median(v)
        span = max(6 * se, 300)
        rng = (med - span, med + span)
        h, e, _ = ax.hist(v, bins=60, range=rng, histtype='stepfilled', color='#9ecae1', ec='#3182bd')
        bw = e[1] - e[0]
        t = np.linspace(*rng, 400)
        frac = norm.cdf(window) - norm.cdf(-window)
        ax.plot(t, nin / frac * bw * norm.pdf(t, mu, s), color='#d62728', lw=1.5)
        ax.axvspan(lo, hi, color='#d62728', alpha=0.07)
        bf, bfe = binned_fit(v, lo, hi)
        nout = int(np.sum((v < rng[0]) | (v > rng[1])))
        ax.set_title(k)
        ax.text(0.02, 0.97, f'N={len(v)} (outside plot: {nout})\nRMS={np.std(v, ddof=1):.1f}\n'
                f'σ_eff={se:.1f}\nσ_core(±{window:g}σ)={s:.1f}\nbinned fit={bf:.1f}±{bfe:.1f} ps',
                transform=ax.transAxes, va='top', fontsize=8.5, family='monospace')
        ax.set_xlabel('ps')
        if logy:
            ax.set_yscale('log')
    fig.suptitle('Triangle-event residuals. Red: Gaussian core, shaded = core window')
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


def plot_bootstrap(nominal, boots, path):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    keys = ['sigma_D', 'A_direct', 'A_matched', 'delta_direct', 'delta_matched', 'rho_LR',
            'sigma_R1', 'sigma_R2', 'rho_REF1', 'rho_REF2', 'sigma_L', 'sigma_Rch']
    colors = dict(rms='#7f7f7f', eff='#1f77b4', core='#d62728')
    fig, axs = plt.subplots(3, 4, figsize=(18, 11))
    for ax, k in zip(axs.flat, keys):
        for m in METRICS:
            v = np.array([b[m][k] for b in boots], float)
            v = v[np.isfinite(v)]
            if len(v) < 3:
                continue
            ax.hist(v, bins=40, histtype='step', color=colors[m], lw=1.4,
                    label=f'{m}: {nominal[m][k]:.3g}±{np.std(v, ddof=1):.2g}')
            ax.axvline(nominal[m][k], color=colors[m], ls='--', lw=0.8)
        if k.startswith('delta') or k.startswith('rho'):
            ax.axvline(0, color='k', lw=0.8)
        ax.set_title(k)
        ax.legend(fontsize=7.5)
    fig.suptitle(f'Bootstrap distributions ({len(boots)} replicates); dashed = nominal')
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


def _profile(ax, x, y, edges):
    """Trimmed mean (3 MAD, as in the fits) of y per x bin, with its error."""
    b = np.digitize(x, edges) - 1
    cen, m, err = [], [], []
    for i in range(len(edges) - 1):
        v = y[b == i]
        v = v[inlier(v)] if len(v) >= 20 else []
        if len(v) >= 20:
            cen.append(0.5 * (edges[i] + edges[i + 1])); m.append(v.mean()); err.append(v.std() / np.sqrt(len(v)))
    ax.errorbar(cen, m, err, fmt='o', ms=4, color='k', mfc='w', mec='k', mew=1, label='trimmed mean')


def fit_style(lw=2):
    """Red fit line with a white outline, readable on the dark end of viridis."""
    from matplotlib import patheffects as pe
    return dict(color='#d62728', lw=lw, path_effects=[pe.Stroke(linewidth=lw + 2, foreground='w'), pe.Normal()])


def _data_panel(ax, x, y, xr, yr=None):
    """2D histogram of the fit inputs (viridis, log z, with colorbar). Returns 16 profile bin edges along x."""
    from matplotlib.colors import LogNorm
    if yr is None:
        lo, hi = np.percentile(y, [1, 99])
        pad = 0.15 * (hi - lo)
        yr = (lo - pad, hi + pad)
    h = ax.hist2d(x, y, bins=(60, 60), range=(xr, yr), cmap='viridis', norm=LogNorm(), cmin=1)
    ax.figure.colorbar(h[3], ax=ax, pad=0.01, label='events')
    return np.linspace(*xr, 16)


def plot_corrections(sets, corr, path, k1, k2):
    """Fit inputs (2D histogram, last fit pass) with their trimmed-mean profile and the fitted correction.

    Top: walk, y = time residual with the phase correction removed, vs energy; red = polN.
    Bottom: phase, y = residual after the walk correction, vs t1fine; red = binned lookup.
    """
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(2, 7, figsize=(28, 8.5))
    items = [('DUT L', corr['L'], 'energy [ADC]'), ('DUT R', corr['R'], 'energy [ADC]'),
             (f'REF{k1} L', corr['ref'][k1][0], 'energy [ADC]'), (f'REF{k1} R', corr['ref'][k1][1], 'energy [ADC]'),
             (f'REF{k2} L', corr['ref'][k2][0], 'energy [ADC]'), (f'REF{k2} R', corr['ref'][k2][1], 'energy [ADC]'),
             ('tDiff (Method A)', corr['Q'], 'eL/eR')]
    for j, (title, c, xlab) in enumerate(items):
        e, yw, ph, r = c.data
        xr = (np.percentile(e, 0.2), np.percentile(e, 99.8))
        _profile(axs[0, j], e, yw, _data_panel(axs[0, j], e, yw, xr))
        x = np.linspace(*xr, 200)
        axs[0, j].plot(x, c.poly(np.clip(x, *c.erange)), label=f'pol{c.degree} fit', **fit_style())
        axs[0, j].set(title=f'{title}: time walk', xlabel=xlab, ylabel='residual [ps]')
        if c.nbins > 0:
            _data_panel(axs[1, j], ph, r, (c.edges[0], c.edges[-1]))
            _profile(axs[1, j], ph, r, c.edges)
            # lookup values are mean-subtracted; add back the mean so they sit on the data
            axs[1, j].stairs(c.values + np.mean(r[inlier(r)]), c.edges, label='phase lookup', **fit_style())
            axs[1, j].set(title=f'{title}: phase (empty bins: {c.empty_bins})', xlabel='t1fine', ylabel='residual after walk [ps]')
    axs[0, 0].legend(loc='upper right', fontsize=8); axs[1, 0].legend(loc='upper right', fontsize=8)
    fig.suptitle('Corrections re-derived on training events (disjoint from triangle events): fit inputs (viridis, log z), '
                 'trimmed-mean profile (black), fitted correction (red)')
    fig.tight_layout()
    fig.savefig(path, dpi=100)
    plt.close(fig)

# ----------------------------------------------------------------------------- driver

def coincidence_table(args, bar):
    refs = tri_io.available_refs(args.npz, args.run, bar, args.vov, args.threshold)
    keys = {r: set(tri_io.load_keys(args.npz, args.run, r, bar, args.vov, args.threshold).tolist()) for r in refs}
    counts = {r: len(keys[r]) for r in refs}
    overlap = {(a, b): len(keys[a] & keys[b]) for a, b in itertools.combinations(refs, 2)}
    print(f'\n=== run {args.run}  DUT bar {bar}  th {args.threshold}: coincidences per REF bar ===')
    missing = [r for r in range(16) if r not in refs]
    for r in refs:
        print(f'  REF{r:2d}: {counts[r]:7d}')
    if missing:
        print(f'  (no input file for REF bars {missing})')
    print('  events shared by REF pairs (triangle sample size):')
    for (a, b), n in sorted(overlap.items(), key=lambda x: -x[1])[:10]:
        print(f'    REF{a}&REF{b}: {n}')
    return refs, counts, overlap


def resolve_pairs(spec, counts):
    pairs = []
    for p in spec:
        if p == 'auto':
            top = sorted(counts, key=lambda r: -counts[r])[:2]
            pairs.append(tuple(sorted(top)))
            print(f'  auto choice (2 REF bars with most coincidences): REF{top[0]} + REF{top[1]}')
        else:
            a, b = (int(x) for x in p.split(','))
            pairs.append((a, b))
    return pairs


def hardware(S1, S2, k1, k2):
    chans = {'DUT': S1['dut_ch'].tolist(), f'REF{k1}': S1['ref_ch'].tolist(), f'REF{k2}': S2['ref_ch'].tolist()}
    asic = {k: sorted({c // 32 for c in v}) for k, v in chans.items()}
    flags = []
    if set(asic[f'REF{k1}']) & set(asic[f'REF{k2}']):
        flags.append(f'REF{k1} and REF{k2} share TOFHIR ASIC {asic[f"REF{k1}"]}: common-mode noise biases '
                     'sigma_R1, sigma_R2 low and sigma_D high')
    if set(asic['DUT']) & (set(asic[f'REF{k1}']) | set(asic[f'REF{k2}'])):
        flags.append('DUT shares an ASIC with a REF bar')
    flags.append(f'DUT L and R are on the same ASIC {asic["DUT"]}: ASIC common mode cancels in tL-tR')
    flags.append('All channels 0-255 are in one readout stream (likely a common board clock). '
                 'Fully common terms cancel in every difference and cannot be measured.')
    return dict(channels=chans, asic=asic, flags=flags)


def analyze_pair(args, bar, k1, k2, outdir):
    t_start = time.time()
    archive = None if args.no_archive else dict(flat=args.flat, production=args.production, cache=args.cache)
    S1 = tri_io.load_sample(args.npz, args.run, k1, bar, args.vov, args.threshold, archive)
    S2 = tri_io.load_sample(args.npz, args.run, k2, bar, args.vov, args.threshold, archive)
    # Same DUT hit in both samples = same reco event (chain entry, unique also in a merge of runs).
    _, i1, i2 = np.intersect1d(S1['entry'], S2['entry'], assume_unique=True, return_indices=True)
    if len(i1) < args.min_events:
        print(f'  REF{k1}+REF{k2}: only {len(i1)} triangle events (< {args.min_events}), skipped')
        return None
    if not (np.array_equal(S1['eL'][i1], S2['eL'][i2]) and np.array_equal(S1['phR'][i1], S2['phR'][i2])):
        raise RuntimeError('Matched triangle events differ in DUT energy/phase')
    tr1 = np.setdiff1d(np.arange(len(S1['tL'])), i1)
    tr2 = np.setdiff1d(np.arange(len(S2['tL'])), i2)
    print(f'  REF{k1}+REF{k2}: triangle events {len(i1)}; training {len(tr1)} (REF{k1}) + {len(tr2)} (REF{k2})')
    hw = hardware(S1, S2, k1, k2)

    T1, T2 = as_floats(S1, i1), as_floats(S2, i2)
    train_sets = {k1: as_floats(S1, tr1), k2: as_floats(S2, tr2)}
    sub = lambda d, idx: {k: v[idx] for k, v in d.items()}

    # Nominal: train on the disjoint events, evaluate on the triangle events.
    corr = train(train_sets, args.walk_degree, args.phase_bins, args.n_iter)
    q = evaluate(T1, T2, corr, k1, k2)
    keep = np.ones(len(i1), bool)
    if args.outlier_cut > 0:
        for k in ('D-R1', 'D-R2', 'R1-R2', 'tDiff_matched', 'tDiff_direct'):
            v = q[k]
            keep &= np.abs(v - np.median(v)) < args.outlier_cut * sigma_eff(v)
        print(f'    outlier cut {args.outlier_cut} sigma_eff removes {np.sum(~keep)} events')
        q = sub(q, keep)
    ol = outliers(q)
    nominal = all_metrics(q, args.core_window)

    # Bootstrap: triangle events (whole events, so all terms are resampled together),
    # plus, unless disabled, the training events with the corrections refitted.
    rng = np.random.default_rng(args.seed + 1000 * bar + 37 * k1 + k2)
    T1k, T2k = sub(T1, keep), sub(T2, keep)
    n = int(keep.sum())
    boots = []
    for b in range(args.bootstrap):
        if args.no_boot_train:
            cb = corr
        else:
            rs = {k: sub(s, rng.integers(0, len(s['L']), len(s['L']))) for k, s in train_sets.items()}
            cb = train(rs, args.walk_degree, args.phase_bins, args.n_iter)
        idx = rng.integers(0, n, n)
        boots.append(all_metrics(evaluate(sub(T1k, idx), sub(T2k, idx), cb, k1, k2), args.core_window))
    res = summarize_boot(nominal, boots)

    # Cross-check (a): two-fold split inside the triangle sample.
    perm = np.random.default_rng(args.seed).permutation(n)
    halves = [perm[: n // 2], perm[n // 2:]]
    parts = []
    for h in (0, 1):
        tr, te = halves[h], halves[1 - h]
        c2f = train({k1: sub(T1k, tr), k2: sub(T2k, tr)}, args.walk_degree, args.phase_bins, args.n_iter)
        parts.append(evaluate(sub(T1k, te), sub(T2k, te), c2f, k1, k2))
    q2f = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
    rng2 = np.random.default_rng(args.seed + 7)
    b2f = [all_metrics({k: v[ix] for k, v in q2f.items()}, args.core_window)
           for ix in (rng2.integers(0, n, n) for _ in range(args.bootstrap))]
    res2f = summarize_boot(all_metrics(q2f, args.core_window), b2f)

    # Cross-check (b): archived production corrections (in-sample, DUT corrections refitted
    # separately per REF sample), on the triangle events present in the archive of both samples.
    resa = mismatch_ps = invalid = None
    n_arch = 0
    if S1['has_arch'] and S2['has_arch']:
        ma = S1['in_arch'][i1][keep] & S2['in_arch'][i2][keep]
        j1, j2 = i1[keep][ma], i2[keep][ma]
        n_arch = len(j1)
        A1, A2 = S1['arch_full'][j1], S2['arch_full'][j2]
        t0 = S1['tL'][j1]
        R1a = 0.5 * ((S1['rtLc'][j1] - t0) + (S1['rtRc'][j1] - t0)).astype(float)
        R2a = 0.5 * ((S2['rtLc'][j2] - t0) + (S2['rtRc'][j2] - t0)).astype(float)
        qa = {'D-R1': A1[:, 2], 'D-R2': A2[:, 2], 'R1-R2': R1a - R2a,
              'L-R1': A1[:, 0], 'L-R2': A2[:, 0], 'Rch-R1': A1[:, 1], 'Rch-R2': A2[:, 1],
              'tDiff_matched': A1[:, 3], 'tDiff_direct': A1[:, 4],
              'R1L-R1R': (S1['rtLc'][j1] - S1['rtRc'][j1]).astype(float),
              'R2L-R2R': (S2['rtLc'][j2] - S2['rtRc'][j2]).astype(float),
              'R1L-D': (S1['rtLc'][j1] - t0).astype(float) - (R1a + A1[:, 2]),
              'R1R-D': (S1['rtRc'][j1] - t0).astype(float) - (R1a + A1[:, 2]),
              'R2L-D': (S2['rtLc'][j2] - t0).astype(float) - (R2a + A2[:, 2]),
              'R2R-D': (S2['rtRc'][j2] - t0).astype(float) - (R2a + A2[:, 2])}
        mismatch = (A1[:, 2] - A2[:, 2]) - (R2a - R1a)  # DUT correction (sample k1) - DUT correction (sample k2)
        mismatch_ps = dict(rms=np.std(mismatch), sigma_eff=sigma_eff(mismatch))
        rng3 = np.random.default_rng(args.seed + 11)
        ba = [all_metrics({k: v[ix] for k, v in qa.items()}, args.core_window)
              for ix in (rng3.integers(0, n_arch, n_arch) for _ in range(args.bootstrap))]
        resa = summarize_boot(all_metrics(qa, args.core_window), ba)
        a1, a2 = S1['in_arch'], S2['in_arch']
        invalid = dict(triangle=int(np.sum(S1['invalid_phase'][j1] | S2['invalid_phase'][j2])),
                       sample1=int(S1['invalid_phase'][a1].sum()), sample2=int(S2['invalid_phase'][a2].sum()))
        print(f'    archived cross-check on {n_arch} of {n} triangle events')
    else:
        print('    no archived corrections for this sample: cross-check (b) skipped')

    outdir.mkdir(parents=True, exist_ok=True)
    plot_residuals(q, args.core_window, outdir / 'residuals.png')
    plot_residuals(q, args.core_window, outdir / 'residuals_logy.png', logy=True)
    plot_bootstrap(nominal, boots, outdir / 'bootstrap.png')
    plot_corrections(train_sets, corr, outdir / 'corrections.png', k1, k2)
    np.savez_compressed(outdir / 'bootstrap_replicates.npz',
                        **{f'{m}__{k}': np.array([b[m][k] for b in boots], float) for m in METRICS for k in SCALARS})
    report = dict(run=args.run, threshold=args.threshold, vov=args.vov, dut_bar=bar, ref_pair=[k1, k2],
                  n_triangle=n, n_triangle_before_outlier_cut=len(i1), n_train={k1: len(tr1), k2: len(tr2)},
                  settings=dict(walk_degree=args.walk_degree, phase_bins=args.phase_bins, n_iter=args.n_iter,
                                bootstrap=args.bootstrap, retrain_in_bootstrap=not args.no_boot_train,
                                core_window_sigma=args.core_window, outlier_cut_sigeff=args.outlier_cut),
                  hardware=hw, invalid_phase_bin_events_archived=invalid, outliers=ol,
                  nominal=res, twofold_in_triangle=res2f, archived_in_sample=resa, n_triangle_archived=n_arch,
                  archived_dut_correction_mismatch_ps=mismatch_ps,
                  phase_empty_bins=dict(L=corr['L'].empty_bins, R=corr['R'].empty_bins, Q=corr['Q'].empty_bins),
                  runtime_s=time.time() - t_start)
    tri_io.write_json(outdir / 'results.json', report)
    write_markdown(report, outdir / 'summary.md')
    print(f'    done in {report["runtime_s"]:.0f} s -> {outdir}')
    return report


def fmt(e, digits=1):
    v, s = e['value'], e['err']
    if not np.isfinite(v):
        return 'NaN (negative variance)'
    return f'{v:.{digits}f} ± {s:.{digits}f}' if np.isfinite(s) else f'{v:.{digits}f}'


def write_markdown(r, path):
    k1, k2 = r['ref_pair']
    lines = [f"# Run {r['run']}, th {r['threshold']}, DUT bar {r['dut_bar']}, REF{k1}+REF{k2}", '',
             f"Triangle events: {r['n_triangle']}. Training (disjoint): {r['n_train']}. "
             f"Walk pol{r['settings']['walk_degree']} (Method A tDiff pol{TDIFF_DEGREE}), phase bins {r['settings']['phase_bins']}. "
             f"Bootstrap {r['settings']['bootstrap']} (retrain={r['settings']['retrain_in_bootstrap']}). "
             f"Core window ±{r['settings']['core_window_sigma']}σ.", '']
    rows = [('σ_D (triangle, no tL−tR)', 'sigma_D', 1), ('σ(tDiff)/2, direct corr. (Method A)', 'A_direct', 1),
            ('σ(tDiff)/2, matched corr.', 'A_matched', 1), (f'σ_R1 (REF{k1})', 'sigma_R1', 1),
            (f'σ_R2 (REF{k2})', 'sigma_R2', 1), ('σ_L (DUT)', 'sigma_L', 1), ('σ_R (DUT channel)', 'sigma_Rch', 1),
            ('cov(tL,tR) [ps²]', 'cov_LR', 0), ('ρ(tL,tR)', 'rho_LR', 3),
            ('σ_D − A_direct', 'delta_direct', 1), ('σ_D − A_matched', 'delta_matched', 1),
            ('σ_D / A_matched', 'ratio_D_over_Amatched', 3), ('√((1+ρ)/(1−ρ))', 'pred_ratio_rho', 3),
            (f'ρ REF{k1} channels', 'rho_REF1', 3), (f'ρ REF{k2} channels', 'rho_REF2', 3),
            (f'σ(tDiff)/2 REF{k1}', 'A_REF1', 1), (f'σ(tDiff)/2 REF{k2}', 'A_REF2', 1)]
    for title, block in (('Nominal (disjoint training)', 'nominal'),
                         ('Cross-check: two-fold inside triangle', 'twofold_in_triangle'),
                         ('Cross-check: archived in-sample corrections', 'archived_in_sample')):
        if r[block] is None:
            lines += [f'## {title}', '', 'Skipped: no archived production corrections for this run.', '']
            continue
        if block == 'archived_in_sample':
            title += f" ({r['n_triangle_archived']} triangle events present in the archive)"
        lines += [f'## {title}', '', '| quantity | RMS | σ_eff | Gaussian core |', '|---|---|---|---|']
        for name, key, d in rows:
            lines.append(f'| {name} | ' + ' | '.join(fmt(r[block][m][key], d) for m in METRICS) + ' |')
        z = ' | '.join(f"{r[block][m]['delta_direct']['z']:.2f} / {r[block][m]['delta_matched']['z']:.2f}" for m in METRICS)
        lines += [f'| significance z (direct / matched) | {z} |', '']
    lines += ['## Outliers (triangle events, relative to median)', '',
              '| quantity | N | RMS | σ_eff | >500 ps | >1000 ps | >5σ_eff |', '|---|---|---|---|---|---|---|']
    for k, o in r['outliers'].items():
        lines.append(f"| {k} | {o['n']} | {o['rms']:.1f} | {o['sigma_eff']:.1f} | {o['n_gt_500ps']} | {o['n_gt_1000ps']} | {o['n_gt_5sigeff']} |")
    lines += ['', f"Archived invalid-phase-bin events (legacy ~1.5 ns shift): {r['invalid_phase_bin_events_archived']}",
              f"Archived DUT correction mismatch between REF samples: {r['archived_dut_correction_mismatch_ps']}", '',
              '## Hardware flags', ''] + [f'- {f}' for f in r['hardware']['flags']]
    Path(path).write_text('\n'.join(lines) + '\n')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--run', default='4281', help="run, or merge label as written by preliminary_selection.py (e.g. 4281_4282)")
    p.add_argument('--threshold', type=int, default=10)
    p.add_argument('--vov', type=float, default=3.0)
    p.add_argument('--bars', type=int, nargs='+', default=[7], help='DUT bars, each analyzed separately')
    p.add_argument('--ref-pairs', nargs='+', default=['8,9'],
                   help="REF pairs 'a,b' or 'auto' (2 REF bars with most coincidences). Several allowed.")
    p.add_argument('--walk-degree', type=int, default=1, choices=[1, 2, 3], help='time-walk polynomial degree (not used for the Method A tDiff, always pol3)')
    p.add_argument('--phase-bins', type=int, default=10, help='phase-correction bins (0 = no phase correction)')
    p.add_argument('--n-iter', type=int, default=3, help='DUT<->REF correction iterations')
    p.add_argument('--bootstrap', type=int, default=500)
    p.add_argument('--no-boot-train', action='store_true', help='keep corrections fixed in the bootstrap')
    p.add_argument('--core-window', type=float, default=2.0, help='Gaussian core window in units of sigma')
    p.add_argument('--outlier-cut', type=float, default=0.,
                   help='if >0, drop triangle events beyond N*sigma_eff in any pair difference (default: off)')
    p.add_argument('--min-events', type=int, default=100)
    p.add_argument('--seed', type=int, default=20261125)
    p.add_argument('--npz', default=tri_io.NPZ, help='input: output folder of preliminary_selection.py')
    p.add_argument('--flat', default=tri_io.FLAT, help='archive for cross-check (b): original flat files')
    p.add_argument('--production', default=tri_io.PRODUCTION, help='archive for cross-check (b): refCharacterization.root')
    p.add_argument('--no-archive', action='store_true', help='skip cross-check (b) even if the archive exists')
    p.add_argument('--output', default=str(Path(__file__).resolve().parent / 'output'))
    p.add_argument('--cache', default=None, help='archive-join cache (default: <output>/cache)')
    args = p.parse_args()
    args.cache = args.cache or str(Path(args.output) / 'cache')

    rows = []
    for bar in args.bars:
        refs, counts, overlap = coincidence_table(args, bar)
        base = Path(args.output) / f'run{args.run}' / f'th{args.threshold:02d}' / f'bar{bar:02d}'
        base.mkdir(parents=True, exist_ok=True)
        with open(base / 'coincidence_counts.csv', 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['ref_a', 'ref_b', 'events'])
            for r in refs:
                w.writerow([r, '', counts[r]])
            for (a, b), nn in overlap.items():
                w.writerow([a, b, nn])
        for k1, k2 in resolve_pairs(args.ref_pairs, counts):
            if k1 not in refs or k2 not in refs or k1 == k2:
                print(f'  REF{k1}+REF{k2}: not available, skipped')
                continue
            tag = f'ref{k1:02d}_ref{k2:02d}_pol{args.walk_degree}'
            r = analyze_pair(args, bar, k1, k2, base / tag)
            if r is None:
                continue
            for m in METRICS:
                e = r['nominal'][m]
                rows.append(dict(run=args.run, th=args.threshold, bar=bar, refs=f'{k1}+{k2}', walk=f'pol{args.walk_degree}',
                                 metric=m, n=r['n_triangle'],
                                 **{f'{k}': e[k]['value'] for k in SCALARS},
                                 **{f'{k}_err': e[k]['err'] for k in SCALARS},
                                 z_direct=e['delta_direct']['z'], z_matched=e['delta_matched']['z']))
    if rows:
        out = Path(args.output) / f'run{args.run}' / f'th{args.threshold:02d}' / f'summary_pol{args.walk_degree}.csv'
        with open(out, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
        print(f'\nSummary table: {out}')


if __name__ == '__main__':
    main()
