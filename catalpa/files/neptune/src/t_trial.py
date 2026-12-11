# t_trial.py: is a step of 32 days enough for the trial orbits? The pull on Uranus of six trial planets, the nearest
# the families allow among them, with steps of 32 and of 4 days, at the dates of the watch (shift 0) and moved by 100 years.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mach
from mach import *
set_truth_planted(30, 0, 0, 100, 1e-9)       # the real Sun*, Jupiter, Saturn and Uranus; no fifth body
G = np.array([[28.5, 0.20, np.radians(v), np.radians(l)] for v, l in ((0, 0), (90, 200), (250, 100))] + [[36.15, 0.1, 1.0, 2.0], [30.07, 0.0, 0.0, 4.0], [60.0, 0.2, 3.0, 5.0]])
for shift in (0.0, 100.0):
    s = make_setting(shift, 'adams')
    out = {}
    for h in (32.0, 4.0):
        mach.HTRIAL = h
        P, pred = pulls(s.gm4, s.st4, s.t0, s.times, s.tpred, G, procs=1)
        out[h] = (P * AS, np.degrees(pred))
    mach.HTRIAL = 32.0
    d = np.abs(out[32.0][0] - out[4.0][0]).max(1); big = np.abs(out[4.0][0]).max(1); dp = np.abs(out[32.0][1] - out[4.0][1])
    print(f'shift {shift:g}: pull per Neptune mass, step 32 days less step 4 days, the largest over the dates (arcsec): ' + ' '.join(f'{x:.6f}' for x in d) + ' | the pulls themselves up to: ' + ' '.join(f'{x:.0f}' for x in big) + ' | predicted place differs by (deg): ' + ' '.join(f'{x:.7f}' for x in dp))
