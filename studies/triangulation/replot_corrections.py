"""Redraw only corrections.png (nominal training, as in analyze_pair) without rerunning the bootstrap.

python3 replot_corrections.py OUTPUT_DIR REF_A REF_B WALK_DEGREE   (run 4281, th 10, bar 7)
"""
import sys
from pathlib import Path
import numpy as np
import triangulation as T, tri_io

out, k1, k2, deg = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
run, bar, th, vov = 4281, 7, 10, 3.0
load = lambda k: tri_io.load_sample(tri_io.NPZ, run, k, bar, vov, th)
S1, S2 = load(k1), load(k2)
both = {(int(a), int(b)) for a, b in zip(S2['tL'], S2['tR'])} & {(int(a), int(b)) for a, b in zip(S1['tL'], S1['tR'])}
tr = lambda S: np.array([i for i, (a, b) in enumerate(zip(S['tL'], S['tR'])) if (int(a), int(b)) not in both])
sets = {k1: T.as_floats(S1, tr(S1)), k2: T.as_floats(S2, tr(S2))}
print(f'REF{k1}+REF{k2} pol{deg}: training {len(sets[k1]["L"])} + {len(sets[k2]["L"])}')
corr = T.train(sets, deg, 10, 3)
T.plot_corrections(sets, corr, out / f'run{run}/th{th}/bar{bar:02d}/ref{k1:02d}_ref{k2:02d}_pol{deg}/corrections.png', k1, k2)
