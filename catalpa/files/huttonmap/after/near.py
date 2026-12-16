#!/usr/bin/env python3
"""AFTER THE RUN (not on the sheet). How much the model's own sum in the two innermost rings hangs on the place and
the level taken for the observatory: the place moved 20 m each way from the fitted one, and the level taken as the
fit has it or as the model's ground at the place. His rule, his patches (those his tables fill), his turn."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, json
import numpy as np
sys.path.insert(0, os.path.expanduser('~/huttonmap/src'))
import hutton as H
J = json.load(open(H.HOME + 'out/real.json')); G = H.Ground(); alt, dep, seen = H.read_tables(); P = H.patch_points(); out = []
def pr(s=''):
    print(s); out.append(s)
r = ((np.arange(20) + 0.5) * H.B)[:, None]
def rings(o, x0, y0, turn, level, ok):
    h, idx = H.patch_means(G, P, x0, y0, turn); m, up, dn = H.means_from(h, idx, P[5], level); sm = np.zeros((4, 20, 12))
    for qi, q in enumerate(H.QUADS):
        s2 = up[qi] / np.sqrt(up[qi] ** 2 + r ** 2) - dn[qi] / np.sqrt(dn[qi] ** 2 + r ** 2); north = q[0] == 'N'; toward = (north if o == 'O' else not north); sm[qi] = s2 if toward else -s2
    sm = np.where(ok, sm, 0.0); return float(sm[:, 0, :].sum()), float(sm[:, 1, :].sum()), float(sm[:, 2:, :].sum())
for o in H.OBS:
    f = J[o]['fit']; hs = H.his_signed(alt, dep, o); ok = ~np.isnan(hs)
    sh = np.zeros((4, 20, 12))
    for qi, q in enumerate(H.QUADS):
        a = np.nan_to_num(alt[o][q]) * H.FT; dd = np.nan_to_num(dep[o][q]) * H.FT; s1 = a / np.sqrt(a * a + r * r) - dd / np.sqrt(dd * dd + r * r); north = q[0] == 'N'; toward = (north if o == 'O' else not north); sh[qi] = s1 if toward else -s1
    pr('== observatory %s. His heights: ring 1 %.2f, ring 2 %.2f, rings 3 to 20 %.2f' % (o, sh[:, 0, :].sum(), sh[:, 1, :].sum(), sh[:, 2:, :].sum()))
    res = []
    for dx, dy in ((0, 0), (20, 0), (-20, 0), (0, 20), (0, -20), (14, 14), (-14, 14), (14, -14), (-14, -14)):
        x0, y0 = f['x'] + dx, f['y'] + dy; g0 = float(G.height(np.array([x0]), np.array([y0]))[0])
        a1 = rings(o, x0, y0, f['turn'], f['level'], ok); a2 = rings(o, x0, y0, f['turn'], g0, ok); res.append((a1, a2))
        pr('   the model, place moved %+3d m east %+3d m north: with the fitted level (%.0f m) ring 1 %.2f, ring 2 %.2f, the rest %.2f; with the ground there as level (%.0f m) ring 1 %.2f, ring 2 %.2f, the rest %.2f' % ((dx, dy, f['level']) + a1 + (g0,) + a2))
    v1 = [a[0][0] for a in res] + [a[1][0] for a in res]; v2 = [a[0][1] for a in res] + [a[1][1] for a in res]; v3 = [a[0][2] for a in res] + [a[1][2] for a in res]
    pr('   so over these eighteen ways the model\'s ring 1 runs from %.2f to %.2f, ring 2 from %.2f to %.2f, the rest from %.2f to %.2f' % (min(v1), max(v1), min(v2), max(v2), min(v3), max(v3)))
open(H.HOME + 'after/near.out', 'w').write('\n'.join(out) + '\n')
