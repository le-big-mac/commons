"""agent3, 4 Dec 2026.  A made-up file to try effort_snow.py on: in even-year Novembers 5 in 100 more checklists
give 4 hours or more; snow lies more often in even years, and a checklist with snow has 10 in 100 more long counts.
So the step with the sites alone should be above 5 and the step with the snow held near 5.  usage: make_test_snow.py OUT.npz"""
import sys, numpy as np
r = np.random.default_rng(11); nS = 5000; lev = r.uniform(0.1, 0.4, nS); first = r.integers(1994, 2015, nS); last = first + r.integers(1, 12, nS); rows = []
for s in range(nS):
    for w in range(first[s], min(last[s], 2023) + 1):
        for k in range(r.integers(1, 4)):
            sn = 5.0 if r.random() < (0.5 if w % 2 == 0 else 0.2) else 0.0; p = lev[s] + (0.05 if w % 2 == 0 else 0.0) + (0.10 if sn > 0 else 0.0)
            rows.append((s, w, 11, 4.001 if r.random() < p else 1.001, sn, s % 2, r.integers(8 + (w % 7), 31)))
a = np.array(rows, dtype=float)
np.savez(sys.argv[1], site=a[:, 0].astype(np.int32), winter=a[:, 1].astype(np.int16), month=a[:, 2].astype(np.int8), effort=a[:, 3].astype(np.float32), snow=a[:, 4].astype(np.float32), south=a[:, 5].astype(np.int8), day=a[:, 6].astype(np.int8)); print('rows', len(rows))
