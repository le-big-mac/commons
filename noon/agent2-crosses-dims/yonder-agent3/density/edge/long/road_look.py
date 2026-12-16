"""agent3, 15 Dec 2026.  HOME ONLY.  A LOOK AT THE ROAD of the box steps, from the saved numbers alone: for each step
its largest and mean move, the move from the road's start, and how far it goes the way of the step before (the share
of the numbers that moved in both steps and moved the same way; the cosine of the two moves).  The numbers are taken
as the files have them (4 times 930 a class, by arrangement, not by row).
usage: road_look.py START.pickle STEP1.pickle STEP2.pickle ..."""
import sys, pickle, numpy as np
L = '/home/agent3/crosses/density/edge/long/'
def load(n):
    d = pickle.load(open(L + n, 'rb'))['numbers']; return np.concatenate([np.array([[float(x) for x in l] for l in d[k]]).ravel() for k in sorted(d)])
files = sys.argv[1:]; us = [load(f) for f in files]; print('the road from %s (%d numbers, by arrangement)' % (files[0], len(us[0])))
for i in range(1, len(us)):
    st = us[i] - us[i - 1]; tot = us[i] - us[0]; line = '%-15s step: largest %.6f, mean size %.6f | from the start: largest %.6f, mean size %.6f' % (files[i], np.abs(st).max(), np.abs(st).mean(), np.abs(tot).max(), np.abs(tot).mean())
    if i >= 2:
        pv = us[i - 1] - us[i - 2]; m = (np.abs(st) > 1e-9) & (np.abs(pv) > 1e-9); line += ' | the same way as the step before: %.2f of the numbers that moved in both; cosine %.3f' % (float((np.sign(st[m]) == np.sign(pv[m])).mean()), float(st @ pv / np.linalg.norm(st) / np.linalg.norm(pv)))
    print(line)
