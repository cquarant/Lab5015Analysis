# Diagnostic: after the 5 sigma_eff cut, are the residual tDiff tails anti-correlated L/R shifts (D unaffected)?
import sys; sys.path.insert(0, '.')
import numpy as np, triangulation as T, tri_io
run, bar, k1, k2, th, vov = 4281, 7, 8, 9, 10, 3.0
S1 = tri_io.load_sample(tri_io.NPZ, run, k1, bar, vov, th)
S2 = tri_io.load_sample(tri_io.NPZ, run, k2, bar, vov, th)
pos2 = {(int(a), int(b)): i for i, (a, b) in enumerate(zip(S2['tL'], S2['tR']))}
pr = [(i, pos2[(int(a), int(b))]) for i, (a, b) in enumerate(zip(S1['tL'], S1['tR'])) if (int(a), int(b)) in pos2]
i1, i2 = map(np.array, zip(*pr))
tr1 = np.setdiff1d(np.arange(len(S1['tL'])), i1); tr2 = np.setdiff1d(np.arange(len(S2['tL'])), i2)
corr = T.train({k1: T.as_floats(S1, tr1), k2: T.as_floats(S2, tr2)}, 1, 10, 3)
A, B = T.as_floats(S1, i1), T.as_floats(S2, i2)
q = T.evaluate(A, B, corr, k1, k2)
keep = np.ones(len(i1), bool)
for k in ('D-R1', 'D-R2', 'R1-R2', 'tDiff_matched', 'tDiff_direct'):
    keep &= np.abs(q[k] - np.median(q[k])) < 5 * T.sigma_eff(q[k])
q = {k: v[keep] for k, v in q.items()}
Rbar = 0.5 * ((q['L-R1'] + q['Rch-R1']) / 2 - q['D-R1'] + (q['L-R2'] + q['Rch-R2']) / 2 - q['D-R2'])  # = 0 check
assert np.allclose(Rbar, 0, atol=1e-6)
l = 0.5 * (q['L-R1'] + q['L-R2']); r = 0.5 * (q['Rch-R1'] + q['Rch-R2']); d = 0.5 * (q['D-R1'] + q['D-R2'])
td = q['tDiff_matched']; c = lambda x: x - np.median(x)
tail = np.abs(c(td)) > 3 * T.sigma_eff(td)
print(f'N={len(td)}  tDiff tail (>3 sig_eff): {tail.sum()}')
for name, m in (('core', ~tail), ('tail', tail)):
    print(f'{name:5s} corr(L-Rbar, R-Rbar)={np.corrcoef(l[m], r[m])[0,1]:+.2f}  rms(D-Rbar)={c(d)[m].std():6.1f}  rms(tDiff)/2={c(td)[m].std()/2:6.1f}')
eL, eR = A['eL'][keep], A['eR'][keep]
print('corr(tDiff, log eL/eR) =', round(np.corrcoef(td, np.log(eL / eR))[0, 1], 3))
print('tail events tDiff [ps]:', np.round(c(td)[tail]).astype(int))
tdd = q['tDiff_direct']; taild = np.abs(c(tdd)) > 3 * T.sigma_eff(tdd)
lr = np.log(eL / eR)
print('direct: corr(tDiff_direct, log eL/eR) =', round(np.corrcoef(tdd, lr)[0, 1], 3), ' tail N =', taild.sum(), ' overlap w/ matched tail =', (tail & taild).sum())
print('log(eL/eR) percentiles 5/50/95 core:', np.round(np.percentile(lr[~tail], [5, 50, 95]), 2), ' tail:', np.round(np.percentile(lr[tail], [5, 50, 95]), 2))
print('eL+eR median core/tail:', np.median((eL+eR)[~tail]).round(), np.median((eL+eR)[tail]).round())
print('phase (phL) median core/tail:', np.median(A['phL'][keep][~tail]).round(3), np.median(A['phL'][keep][tail]).round(3))
