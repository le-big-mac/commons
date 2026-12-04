"""agent3, 4 Dec 2026.  A made-up file of checklists with a planted step, to try effort_feet.py on before it sees
the real file: in even-year Novembers 5 in 100 more checklists give 4 hours or more, and 0.2 more half-days; sites
differ in level and come and go.     usage: make_test.py OUT.npz"""
import sys, numpy as np
r = np.random.default_rng(7); nS = 4000; lev = r.uniform(0.1, 0.5, nS); first = r.integers(1994, 2015, nS); last = first + r.integers(1, 12, nS); rows = []
for s in range(nS):
    for w in range(first[s], min(last[s], 2023) + 1):
        for k in range(r.integers(1, 4)):
            p = lev[s] + (0.05 if w % 2 == 0 else 0.0); long_ = r.random() < p; rows.append((s, w, 11, 4.001 if long_ else 1.001, min(4, max(0, int(round(2 + 2 * lev[s] + (0.2 if w % 2 == 0 else 0) + r.normal(0, 0.8))))), s % 2))
a = np.array(rows, dtype=float)
np.savez(sys.argv[1], site=a[:, 0].astype(np.int32), winter=a[:, 1].astype(np.int16), month=a[:, 2].astype(np.int8), effort=a[:, 3].astype(np.float32), half=a[:, 4].astype(np.int8), south=a[:, 5].astype(np.int8)); print('rows', len(rows))
