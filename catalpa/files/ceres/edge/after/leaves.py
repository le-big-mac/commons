#!/usr/bin/env python3
# AFTER the run. What the plain fit leaves over in declination (rms, sec) for Piazzi's table as printed, with the six high nights lowered by the
# amount the search found (4.34 sec), and with the best smooth curve (a parabola in time through the declinations' errors against JPL, its
# middle value kept) taken out instead. The checker reckoned these first (its eighteenth report); this makes them again with my own fit.
import os, sys, re, numpy as np
sys.path.insert(0, os.path.expanduser('~/ceres/edge')); sys.argv = ['leaves', 'none']
import stepsearch2 as S
O, ND, NA, NN, Fm = S.O, S.ND, S.NA, S.NN, S.Fm
def left(M):
    F = Fm.fit(M); raw = F['P'].raw(F['x']); return F['chi2'], (sum(raw[i][0] ** 2 for i in NA) / NN) ** 0.5, (sum(raw[i][1] ** 2 for i in ND) / NN) ** 0.5
def rows():
    M = [dict(o) for o in O]
    for m in M: m['use_ra'] = (m['mark'] != '::'); m['use_dec'] = (not m['est'])
    return M
M = rows(); c, a, d = left(M); print(f'as printed: sum of squares {c:.1f}; the fit leaves {a:.2f} sec in RA and {d:.2f} in Dec')
M = rows()
for j in range(NN):
    if S.HIGH[j]: M[ND[j]]['dec'] -= 4.34 / 3600
c, a, d = left(M); print(f'the six high nights lowered by 4.34 sec: sum of squares {c:.1f}; the fit leaves {a:.2f} sec in RA and {d:.2f} in Dec')
txt = open(os.path.expanduser('~/ceres/out/score-real.out')).read(); blk = txt[txt.index('the rows against the truth'):]; E = []
for i in ND:
    m = re.search(r'\n\s+' + O[i]['date'] + r'\s+([+-][\d.]+)x?\s+([+-][\d.]+)x?', blk); E.append(float(m.group(2)))
t = np.array([O[i]['t'] for i in ND]); u = t - t.mean(); p = np.polyfit(u, np.array(E), 2); curve = np.polyval(p, u) - np.polyval(p, 0.0); M = rows()
for j in range(NN): M[ND[j]]['dec'] -= curve[j] / 3600
c, a, d = left(M); print(f'the best parabola through the declinations\' errors taken out (its ends stand {np.polyval(p, u[0]) - np.polyval(p, 0.0):+.1f} and {np.polyval(p, u[-1]) - np.polyval(p, 0.0):+.1f} sec from its middle): sum of squares {c:.1f}; the fit leaves {a:.2f} sec in RA and {d:.2f} in Dec')
