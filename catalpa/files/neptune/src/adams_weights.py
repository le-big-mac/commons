# 12 December 2026 (this line added then): on Adams's own figures this is the first-published reckoning of 11 December, with each
# figure at the middle of its printed year; it is superseded by adams_dates.py and adams_dates_more.py and kept for the record.
# adams_weights.py (AFTERWARDS; the checker's M4 of its read of the draft page, made again by my own program):
# Adams's own 29 printed figures through the sealed estimator with the early sightings weighed differently
# (the assumed error on an early sighting changed; 1.5 seconds kept on a three-year figure), and with them left out.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mach
from mach import *
from adams_watch import EARLY_V, MODERN_V
mach.FAMILIES['lv36e'] = (36.15, 36.15, 0.40); mach.FAMILIES['ad37e'] = (37.25, 37.25, 0.40)
set_truth_real()
G = np.vstack([std_grid(), grid([36.15, 37.25], [0.25, 0.30, 0.35, 0.40], 12, 120)])
FAMS = ['lv36', 'ad37', 'lv36e', 'ad37e', 'truec', 'truee']
print('error on an early sighting (arcsec) | off on Adams\'s figures: ' + '  '.join(f'{f:>6s}' for f in FAMS) + ' | off on the faultless watch: lv36   ad37')
for sa in (1.5, 3.5, 7.0, 14.0, 28.0, 70.0, None):
    if sa is None:
        S = make_setting(0.0, 'modern'); y = np.array(list(MODERN_V.values()))
    else:
        mach.SIG_A = sa; S = make_setting(0.0, 'adams'); y = np.array(list(EARLY_V.values()) + list(MODERN_V.values()))
    S.load(G); prepare(S); v = S.proj(S.w * y)
    row = [angdiff(search(S, v, f, 12)['pred'], S.true_pred) for f in FAMS]
    r0 = [angdiff(search(S, S.yt, f, 12)['pred'], S.true_pred) for f in ('lv36', 'ad37')]
    print(f'{"left out" if sa is None else f"{sa:8.1f}":>8s}                            |                         ' + '  '.join(f'{x:+6.2f}' for x in row) + f' |                              {r0[0]:+6.2f} {r0[1]:+6.2f}')
mach.SIG_A = 7.0
