#!/usr/bin/env python3
"""Step 3: MCP time calibration of one label: walk(amplitude) + lookup vs clock phase delta.

Fitted on M - (D+R)/2 of the MCP events, D and R corrected with the calib_dutref.py calibrations of the same label.
There is one MCP: all the DUT bars and REF bars are pooled, after removing the median of each sample (its fixed delay).
Saved: 'all' (fit of every event, for the OTHER labels) and k fold fits, the fold f fit made without the events with
entry % k == f (for the SAME label: no event is corrected with a calibration it contributed to; an event is in one
fold only, whatever the samples it is in).
Output: <out>/<label>/thTT/calib_mcp/mcp.json + .png

    python3 calib_mcp.py --label G72_Vov3.00 --vov 3 --threshold 20
"""
import numpy as np

import mcp_triangulation as mt


def main():
    p = mt.parser(__doc__)
    p.add_argument('--mcp-walk', default='quad', choices=['quad', 'pol0', 'pol1', 'pol2', 'pol3'],
                   help="'quad' = t0 + sqrt((a/A)^2 + (b/sqrt(A))^2 + c^2); 'polN' as for the bars")
    p.add_argument('--mcp-phase-bins', type=int, default=5, help='lookup vs clock phase (0 = none)')
    p.add_argument('--folds', type=int, default=2)
    p.add_argument('--min-events', type=int, default=100)
    a = p.parse_args()
    mcp = mt.load_mcp(a.npz, a.label, a.mcp_name)
    S = []
    for bar in a.bars:
        for ref in mt.ref_list(a, bar):
            f = mt.dutref_path(a, bar, ref)
            if not f.is_file():
                continue
            dr, meta = mt.load_calib(f)
            ev, _, info = mt.load_events(a.npz, a.label, ref, bar, a.vov, a.threshold, mcp, 1e3 * a.t192_window)
            mt.check_chain(meta, info, f)
            if len(ev['L']) < a.min_events:
                continue
            y = mt.evaluate_mcp_residual(ev, dr)
            S.append((ev['amp'], ev['delta'], y - np.median(y), ev['entry']))
    if not S:
        raise SystemExit(f'[ERROR] {a.label}: no sample with {a.min_events} MCP events and a DUT-REF calibration')
    amp, delta, y, entry = map(np.concatenate, zip(*S))
    fit = lambda m: mt.mcp_channel(a.mcp_walk, a.mcp_phase_bins).fit(amp[m], delta[m], y[m])
    fold = entry % a.folds
    cs = {'all': fit(np.ones(len(y), bool)), **{f'fold{f}': fit(fold != f) for f in range(a.folds)}}
    cor = y.copy()
    for f in range(a.folds):
        cor[fold == f] -= cs[f'fold{f}'](amp[fold == f], delta[fold == f])
    out = mt.mcpcal_path(a.out, a.label, a.threshold)
    out.parent.mkdir(parents=True, exist_ok=True)
    mt.save_calib(out, cs, label=a.label, vov=a.vov, threshold=a.threshold, folds=a.folds, n_samples=len(S),
                  n_entries=len(y), n_events=len(np.unique(entry)), sigma_eff_before=mt.sigma_eff(y), sigma_eff_after=mt.sigma_eff(cor))
    mt.plot_mcp_calib(cs, amp, delta, y, cor, out.with_suffix('.png'),
                      f'{a.label}: {len(S)} samples, {len(np.unique(entry))} MCP events')
    print(f'{a.label}: {len(S)} samples, {len(np.unique(entry))} MCP events ({len(y)} entries); M-(D+R)/2 sigma_eff '
          f'{mt.sigma_eff(y):.1f} -> {mt.sigma_eff(cor):.1f} ps (k-fold); walk {mt.walk_params(cs["all"])} -> {out}')


if __name__ == '__main__':
    main()
