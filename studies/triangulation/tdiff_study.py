#!/usr/bin/env python3
"""Why sigma(tDiff)/2 (Method A) exceeds sigma_D of the triangle for the high REF bars of G62 (DUT bar 11).

Tests: (1) populations per run (does merging runs make the bands?), (2) width of the DUT region seen by each REF bar
(tL - tR raw), (3) high-energy events (eL/eR loses the position), (4) calib_vs_mcp fit redone with eL, eR < --emax.
Reads the npz and the calib_dut_mcp outputs of the label; writes plots to <out>/img and the page body to
<out>/tdiff_study_body.html, picked up by make_group_report.py as a tab. Nothing in the results directory is changed.

    python3 tdiff_study.py --label G62_Vov3.00 --bar 11
"""
import argparse
import csv
from pathlib import Path

import mcp_triangulation as mt   # first: it limits the BLAS threads before numpy starts them
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

import calib_vs_mcp as cv
from make_report import fig, table
from triangulation import _data_panel, _profile

WWW = Path('/eos/home-c/cquarant/www')
SERIES = ('#257de0', '#f47230', '#00b894')


def load(a, ref, mcp):
    ev, _, _ = mt.load_events(a.npz, a.label, ref, a.bar, a.vov, a.threshold, mcp, 1e3 * a.t192_window)
    return mt.take(ev, cv.drop_outliers(ev, a))


def residuals(a, ev, ref):
    """t - M of L and R and xL - xR with the saved calib_dut_mcp 'all' corrections of the pair."""
    c, _ = mt.load_calib(mt.vsmcp_path(a.out_res, a.label, a.threshold, 'dut', a.bar, ref))
    run = ev['run']
    xL = ev['L'] - c['all.L'](ev['eL'], ev['qT1L'], run)
    xR = ev['R'] - c['all.R'](ev['eR'], ev['qT1R'], run)
    M = ev['M'] - c['all.M'](ev['amp'], ev['delta'])
    cen = lambda y: y - np.median(y)
    return cen(xL - M), cen(xR - M), cen(xL - xR)


def refit(a, ev):
    """calib_vs_mcp fit + k-fold residuals of the pair: sigma_eff of M - (L+R)/2 and Method A before / after the residual corr."""
    fold = ev['entry'] % a.folds
    cs = {'all': cv.fit(ev, a), **{f'fold{f}': cv.fit(mt.take(ev, fold != f), a) for f in range(a.folds)}}
    res = cv.kfold_residuals(ev, cs, a)
    flat = {f'{k}.{ch}': c for k, d in cs.items() for ch, c in d.items()}
    for k, c in cs.items():
        flat[f'{k}.Q'] = cv.fit_q(ev if k == 'all' else mt.take(ev, fold != int(k[4:])), c, a)
    b, q = cv.tdiff_kfold(ev, flat, a)
    return mt.sigma_eff(res['M-X']), mt.sigma_eff(b) / 2, mt.sigma_eff(q) / 2


def main():
    p = mt.parser(__doc__)
    p.add_argument('--bar', type=int, default=11)
    p.add_argument('--focus', type=int, nargs='+', default=[7, 9, 11], help='REF bars of the detailed plots and of the refit')
    p.add_argument('--emax', type=float, default=560, help='energy cut of the saturation test [ADC]')
    p.add_argument('--report', default=str(WWW / 'studies_triangulation_mcp'))
    a = p.parse_args()
    a.out_res = a.out
    a.side, a.walk_degree, a.phase_bins, a.min_bin, a.mcp_walk, a.mcp_phase_bins, a.n_iter, a.folds = 'dut', 1, 12, 30, 'quad', 5, 3, 5
    out = Path(a.report)
    img = out / 'img'
    img.mkdir(parents=True, exist_ok=True)
    tag = f'tdiff_{a.label.split("_")[0]}_bar{a.bar}'
    mcp = mt.load_mcp(a.npz, a.label, a.mcp_name)
    rows = {r['ref']: r for r in csv.DictReader(open(Path(a.out) / a.label / f'th{a.threshold:02d}' / 'triangulation/summary.csv'))
            if r['bar'] == str(a.bar) and r['block'] == 'nominal' and r['metric'] == 'eff'}
    refs = sorted(int(r) for r in rows)
    ev = {f: load(a, f, mcp) for f in refs}
    dt = {f: ev[f]['L'] - ev[f]['R'] for f in refs}
    dt = {f: d - np.median(dt[a.focus[0]]) for f, d in dt.items()}   # 0 = centre of the first focus REF
    stat = {}
    for f in refs:
        p16, p84 = np.percentile(dt[f], [16, 84])
        stat[f] = dict(width=(p84 - p16) / 2, sat=np.mean((ev[f]['eL'] > a.emax) | (ev[f]['eR'] > a.emax)))
        print(f'REF{f}: position half-width {stat[f]["width"]:.0f} ps, saturated fraction {stat[f]["sat"]:.2f}', flush=True)

    # 1. sigma_D vs Method A per REF, against the position width
    fig1, ax = plt.subplots(1, 2, figsize=(14, 5))
    sd = [float(rows[str(f)]['sigma_D']) for f in refs]
    aa = [float(rows[str(f)]['A_direct']) for f in refs]
    ax[0].errorbar(refs, sd, [float(rows[str(f)]['sigma_D_err']) for f in refs], fmt='o-', color=SERIES[0], label='σ_D triangle')
    ax[0].errorbar(refs, aa, [float(rows[str(f)]['A_direct_err']) for f in refs], fmt='^:', mfc='none', color=SERIES[0], label='σ(tL − tR)/2, Method A')
    ax[0].set(xlabel='REF bar', ylabel='σ_eff [ps]', title=f'{a.label} DUT bar {a.bar}: triangle vs Method A')
    ax[0].legend()
    w = [stat[f]['width'] for f in refs]
    ax[1].plot(w, np.array(aa) - np.array(sd), 'o', color=SERIES[1])
    for f, x, y in zip(refs, w, np.array(aa) - np.array(sd)):
        ax[1].annotate(f'REF{f}', (x, y), textcoords='offset points', xytext=(5, 4), fontsize=9)
    ax[1].axhline(0, color='k', lw=0.6)
    ax[1].set(xlabel='half-width (16–84 %) of DUT tL − tR raw [ps]', ylabel='Method A − σ_D [ps]',
              title='Method A excess vs width of the DUT region seen by the REF')
    fig1.tight_layout(); fig1.savefig(img / f'{tag}_summary.png', dpi=80); plt.close(fig1)

    # 2. per run, on the last focus REF
    fr = a.focus[-1]
    e = ev[fr]
    rl, rr, xd = residuals(a, e, fr)
    runs = np.unique(e['run'])
    fig2, ax = plt.subplots(len(runs), 3, figsize=(17, 4.2 * len(runs)), squeeze=False)
    for i, u in enumerate(runs):
        m = e['run'] == u
        for j, (x, y, xl, yl, xr) in enumerate(((e['eR'], rr, 'eR [ADC]', 'tR − M_corr, all corrections [ps]', (250, 700)),
                                                 (e['eL'], rl, 'eL [ADC]', 'tL − M_corr, all corrections [ps]', (200, 700)),
                                                 (e['eL'] / e['eR'], xd, 'eL / eR', 'xL − xR [ps]', (0.6, 1.05)))):
            _data_panel(ax[i, j], x[m], y[m], xr, (-500, 500))
            ax[i, j].set(xlabel=xl, ylabel=yl, title=f'run {u} ({m.sum()} events)')
    fig2.suptitle(f'{a.label} DUT bar {a.bar} REF{fr}: each run alone (calib_dut_mcp corrections of the label)', y=0.998)
    fig2.tight_layout(); fig2.savefig(img / f'{tag}_ref{fr:02d}_runs.png', dpi=70); plt.close(fig2)

    # 3. position: tL - tR raw per REF, and vs eL/eR
    fig3, ax = plt.subplots(1, 1 + len(a.focus), figsize=(6 * (1 + len(a.focus)), 5))
    for f, col in zip(a.focus, SERIES):
        ax[0].hist(dt[f], bins=np.arange(-600, 601, 25), histtype='step', density=True, lw=1.8, color=col,
                   label=f'REF{f}: half-width {stat[f]["width"]:.0f} ps')
    ax[0].set(xlabel='DUT tL − tR raw [ps] (0: centre of REF%d)' % a.focus[0], ylabel='normalised', title='Position along the DUT bar')
    ax[0].legend()
    for k, f in enumerate(a.focus, 1):
        _data_panel(ax[k], ev[f]['eL'] / ev[f]['eR'], dt[f], (0.6, 1.05), (-600, 600))
        ax[k].set(xlabel='eL / eR', ylabel='DUT tL − tR raw [ps]', title=f'REF{f}: tL − tR vs eL/eR')
    fig3.tight_layout(); fig3.savefig(img / f'{tag}_position.png', dpi=75); plt.close(fig3)

    # 4. saturation
    fig4, ax = plt.subplots(1, 3, figsize=(19, 5))
    for f, col in zip(a.focus, SERIES):
        ax[0].hist(ev[f]['eR'], bins=np.arange(200, 720, 8), histtype='step', density=True, color=col, lw=1.5,
                   label=f'REF{f} eR: {100 * stat[f]["sat"]:.0f} % with eL or eR > {a.emax:.0f}')
    ax[0].axvline(a.emax, color='k', ls='--', lw=1)
    ax[0].set(xlabel='eR [ADC, corrected]', ylabel='normalised', title='Energy spectrum: hard upper edge at ~665 ADC', yscale='log')
    ax[0].legend(fontsize=8)
    hi = e['eR'] > 550
    q = e['eL'] / e['eR']
    ax[1].scatter(q[~hi], dt[fr][~hi], s=2, alpha=0.4, color=SERIES[0], label='eR < 550')
    ax[1].scatter(q[hi], dt[fr][hi], s=2, alpha=0.4, color=SERIES[1], label='eR > 550')
    ax[1].set(xlim=(0.6, 1.05), ylim=(-600, 600), xlabel='eL / eR', ylabel='DUT tL − tR raw [ps]',
              title=f'REF{fr}: high-energy events stay at the main position, ratio squeezed to 1')
    ax[1].legend(markerscale=5)
    for y, x, col, lab in ((rl, e['eL'], SERIES[0], 'L'), (rr, e['eR'], SERIES[1], 'R')):
        edges = np.arange(220, 680, 30)
        c = 0.5 * (edges[1:] + edges[:-1])
        med = [np.median(y[(x >= lo) & (x < hi_) & (np.abs(y) < 500)]) if ((x >= lo) & (x < hi_)).sum() > 20 else np.nan
               for lo, hi_ in zip(edges[:-1], edges[1:])]
        ax[2].plot(c, med, 'o-', color=col, label=f'channel {lab}')
    ax[2].axhline(0, color='k', lw=0.6)
    ax[2].set(xlabel='energy [ADC, corrected]', ylabel='median t − M_corr after all corrections [ps]',
              title=f'REF{fr}: walk residual vs energy (pol1 walk)')
    ax[2].legend()
    fig4.tight_layout(); fig4.savefig(img / f'{tag}_saturation.png', dpi=75); plt.close(fig4)

    # 5. refit with the energy cut
    ref_rows = []
    for f in a.focus:
        cut = (ev[f]['eL'] < a.emax) & (ev[f]['eR'] < a.emax)
        r0, r1 = refit(a, ev[f]), refit(a, mt.take(ev[f], cut))
        print(f'REF{f}: {r0} -> {r1}', flush=True)
        ref_rows.append([f'REF{f}', len(cut), int(cut.sum()), f'{r0[0]:.1f}', f'{r1[0]:.1f}', f'{r0[1]:.1f} → {r0[2]:.1f}',
                         f'{r1[1]:.1f} → {r1[2]:.1f}', rows[str(f)]['sigma_D'][:4]])
    stat_rows = [[f'REF{f}', rows[str(f)]['n'], f'{float(rows[str(f)]["sigma_D"]):.1f}', f'{float(rows[str(f)]["A_direct"]):.1f}',
                  f'{float(rows[str(f)]["delta_direct"]):+.1f}', f'{stat[f]["width"]:.0f}', f'{100 * stat[f]["sat"]:.0f} %'] for f in refs]
    body = f'''
<p>Question: in {a.label} σ(t<sub>L</sub> − t<sub>R</sub>)/2 (Method A) is below σ<sub>D</sub> of the triangle for the REF bars
with many MCP events, as expected (the L–R covariance cancels in tDiff), but above it for REF 10–12. The x<sub>L</sub> − x<sub>R</sub>
vs e<sub>L</sub>/e<sub>R</sub> plots of calib_dut_mcp show two branches at high e<sub>L</sub>/e<sub>R</sub>. Is it the merging of
runs {", ".join(str(u) for u in runs)}, or wrong corrections? Tests on DUT bar {a.bar} with <code>tdiff_study.py</code>; the results directory is not modified.</p>
<h2>Conclusions</h2>
<ul>
<li><b>Not the merging of runs.</b> The two bands of t<sub>R</sub> − M vs e<sub>R</sub> and the branch of x<sub>L</sub> − x<sub>R</sub>
vs e<sub>L</sub>/e<sub>R</sub> are in every run alone (plot 2), with about the same share in each run. The per-run phase tables already
absorb the run offsets.</li>
<li><b>Main cause: the DUT region seen by the REF.</b> tDiff contains the position along the bar; the Method A correction uses
e<sub>L</sub>/e<sub>R</sub> as a proxy of the position, which is smeared by the energy fluctuations. The residual position spread
stays in σ(tDiff)/2, while it cancels in (t<sub>L</sub> + t<sub>R</sub>)/2. REF 7 sees a narrow region of DUT bar {a.bar}, REF 11
a main peak plus a broad shoulder over the region of REF 7–9 (plot 3). On the side of REF 7–12 the Method A excess over σ<sub>D</sub> grows with this width
(plot 1); REF 4 does not follow (wide region, no excess), so the width alone is not the whole story: what matters is how well
e<sub>L</sub>/e<sub>R</sub> follows the position in that region. So "σ(tDiff)/2 ≤ σ<sub>D</sub>" holds only if the position term is fully corrected.</li>
<li><b>Second cause: high-energy events.</b> The spectra end with a hard edge at ~665 ADC (saturation or preselection window, not checked). Above e<sub>R</sub> ≈ 550 the ratio
e<sub>L</sub>/e<sub>R</sub> is pushed towards 1 while the position (tL − tR) stays the one of the main peak: this is the upper
branch at high e<sub>L</sub>/e<sub>R</sub>, where pol3(e<sub>L</sub>/e<sub>R</sub>) is wrong by ~300 ps (plot 4, centre). The pol1
walk also leaves −50 to −70 ps at the highest energies (plot 4, right). Their fraction grows with the REF bar.</li>
<li><b>Cutting e<sub>L</sub>, e<sub>R</sub> &lt; {a.emax:.0f}</b> (table 2): no change for REF 7, Method A of REF 11 improves
but stays far above REF 7: the position width dominates.</li>
</ul>
<p>Open: why REF 11 sees events in the region of REF 7–9 (geometry, random coincidences, cross-talk) is not checked yet.
Possible fixes to test: cut on the saturation, walk of higher degree or vs both energies, a better position proxy for Method A
(e.g. the REF tL − tR), or Method A restricted to the main peak of each REF. Also open: whether the upper edge of the spectra is saturation or the upper limit of the preselection energy window (the lower edge at ~310 ADC is the preselection cut).</p>
<h2>1. Triangle vs Method A per REF bar</h2>
{table(['REF', 'N', 'σ<sub>D</sub> [ps]', 'Method A [ps]', 'Method A − σ<sub>D</sub> [ps]', 'position half-width [ps]', f'e<sub>L</sub> or e<sub>R</sub> &gt; {a.emax:.0f}'], stat_rows)}
{fig(f'img/{tag}_summary.png', 'Left: σ<sub>D</sub> of the triangle and Method A per REF bar (σ<sub>eff</sub>, nominal, from triangulation/summary.csv). Right: Method A − σ<sub>D</sub> vs the half-width (16–84 %) of the raw DUT tL − tR distribution of the pair.')}
<h2>2. Each run alone</h2>
{fig(f'img/{tag}_ref{fr:02d}_runs.png', f'DUT bar {a.bar} REF{fr}, events of each run with the calib_dut_mcp corrections of the label. Left: t<sub>R</sub> − M vs e<sub>R</sub> (two bands at low e<sub>R</sub>); centre: t<sub>L</sub> − M vs e<sub>L</sub>; right: x<sub>L</sub> − x<sub>R</sub> vs e<sub>L</sub>/e<sub>R</sub> (branch at high ratio). The same structures in every run.')}
<h2>3. Position along the DUT bar</h2>
{fig(f'img/{tag}_position.png', 'Left: raw DUT tL − tR (position) of the events of each REF bar. Right: tL − tR vs e<sub>L</sub>/e<sub>R</sub>, the relation the Method A correction relies on.')}
<h2>4. High-energy events</h2>
{fig(f'img/{tag}_saturation.png', f'Left: e<sub>R</sub> spectra, dashed: the {a.emax:.0f} ADC cut. Centre: REF{fr}, tL − tR vs e<sub>L</sub>/e<sub>R</sub>, events with e<sub>R</sub> &gt; 550 in orange. Right: REF{fr}, median of t − M after all the corrections vs the energy of the channel.')}
<h2>5. calib_vs_mcp fit redone with e<sub>L</sub>, e<sub>R</sub> &lt; {a.emax:.0f}</h2>
<p>Same fit as <code>calib_vs_mcp.py --side dut</code> (5-fold), on all the MCP events of the pair and on the ones below the cut.
Method A: σ<sub>eff</sub>(x<sub>L</sub> − x<sub>R</sub>)/2 with L, R corrected → also with the residual correction vs e<sub>L</sub>/e<sub>R</sub>.</p>
{table(['REF', 'events', 'below the cut', 'M − (L+R)/2 all [ps]', 'M − (L+R)/2 cut [ps]', 'Method A all [ps]', 'Method A cut [ps]', 'σ<sub>D</sub> triangle (all) [ps]'], ref_rows)}
'''
    (out / 'tdiff_study_body.html').write_text(body)
    print(f'-> {out / "tdiff_study_body.html"}, plots {img}/{tag}_*.png')


if __name__ == '__main__':
    main()
