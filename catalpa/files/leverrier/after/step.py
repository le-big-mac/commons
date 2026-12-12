# step.py (AFTERWARDS; on no sheet): Le Verrier says of Bouvard's Tables (no. 62 to 64, II) that the secular motion of
# the mean longitude in one table is 10.7 seconds a century larger than the yearly motion of another, so that by the
# way places before 1800 are reckoned "les lieux calcules dans le XVIIIe siecle seraient tous trop faibles de 10",7"
# and Flamsteed's of 1690 would be compared 21.5 seconds wrong. Adams took his early figures from Bouvard's own
# equations of condition. If the computed places of the eighteenth century are too small by 10.7 seconds, observed
# less computed is too LARGE by 10.7 there.
#   step.py made    a faultless watch at Adams's dates with +10.7 (and half, and twice, and the other sign) laid on the
#                   eight early figures: how far do the answers move?       (to be run FIRST)
#   step.py real    Adams's own figures with 10.7 seconds taken from the eight early ones
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/leverrier/src')); sys.path.insert(0, os.path.expanduser('~/neptune/src'))
from machg import *
from adams_dates import T0, UNIT, T_EARLY
from adams_watch import EARLY_V, MODERN_V
from multiprocessing import Pool
S = None
def one(args):
    fam, v = args; r = search(S, v, fam, 12); return fam, angdiff(r['pred'], S.true_pred), r['chi2']
if __name__ == '__main__':
    mode = sys.argv[1]; set_truth_real(); clear_earth()
    yrs = np.array([T0 + UNIT * T_EARLY[l][0] for l in EARLY_V] + [T0 + UNIT * k for k in range(-10, 11)]); S = setting_g(yrs, np.r_[np.full(8, 7.0), np.full(21, 1.5)])
    S.load(std_grid()); prepare(S); FAMS = ['lv36', 'ad37', 'truee', 'truec']
    early = np.r_[np.ones(8), np.zeros(21)]; y = np.array(list(EARLY_V.values()) + list(MODERN_V.values()))
    if mode == 'made': jobs = [(f'a faultless watch with {st:+.1f} seconds laid on the eight early figures', S.yt + S.proj(S.w * early * st)) for st in (0.0, 5.35, 10.7, 21.4, -10.7)]
    else: jobs = [(f'Adams\'s figures with {st:+.1f} seconds laid on the eight early ones', S.proj(S.w * (y + early * st))) for st in (0.0, -5.35, -10.7, -21.4, +10.7)]
    print(('MADE-UP figures' if mode == 'made' else 'ADAMS\'S OWN FIGURES at his dates') + ' (29; early 7 seconds, three-year 1.5); off for ' + ', '.join(FAMS) + '; chi-square at lv36, truec')
    with Pool(8) as pool:
        for lab, v in jobs:
            R = {r[0]: r for r in pool.map(one, [(f, v) for f in FAMS])}
            print(f'  {lab:72s}' + ' '.join(f'{R[f][1]:+7.2f}' for f in FAMS) + f'    {R["lv36"][2]:6.1f} {R["truec"][2]:6.1f}')
