#!/usr/bin/env python3
"""AFTER THE RUN (not on the sheet). Where his heights part from the ground, and where his sum falls short.
At the fitted places of the sealed run (out/real.json): for each observatory, ring by ring and quarter by quarter,
his height less the model's (feet) over the patches his tables fill, and what his heights and the model's give
for the sum of sines there by his rule (signed as his gathering signs them)."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, json, math
import numpy as np
sys.path.insert(0, os.path.expanduser('~/huttonmap/src'))
import hutton as H
J = json.load(open(H.HOME + 'out/real.json')); G = H.Ground(); alt, dep, seen = H.read_tables(); P = H.patch_points(); out = []; R = {}
def pr(s=''):
    print(s); out.append(s)
r = ((np.arange(20) + 0.5) * H.B)[:, None]
for o in H.OBS:
    f = J[o]['fit']; hs = H.his_signed(alt, dep, o); h, idx = H.patch_means(G, P, f['x'], f['y'], f['turn']); m, up, dn = H.means_from(h, idx, P[5], f['level'])
    ok = ~np.isnan(hs); d = (hs - m) / H.FT
    sh = np.zeros((4, 20, 12)); sm = np.zeros((4, 20, 12))
    for qi, q in enumerate(H.QUADS):
        a = np.nan_to_num(alt[o][q]) * H.FT; dd = np.nan_to_num(dep[o][q]) * H.FT
        s1 = a / np.sqrt(a * a + r * r) - dd / np.sqrt(dd * dd + r * r); s2 = up[qi] / np.sqrt(up[qi] ** 2 + r ** 2) - dn[qi] / np.sqrt(dn[qi] ** 2 + r ** 2)
        north = q[0] == 'N'; toward = (north if o == 'O' else not north); sh[qi] = s1 if toward else -s1; sm[qi] = s2 if toward else -s2
    pr('== observatory %s: his height less the model\'s, and the sum of sines by his rule, in the patches his tables fill' % o)
    pr('ring  patches  middle |diff|  mean (his - model)   sum by his heights   by the model   short by')
    rows = []
    for k in range(20):
        w = ok[:, k, :]
        if w.sum():
            dk = d[:, k, :][w]; a_, b_ = float(sh[:, k, :][w].sum()), float(sm[:, k, :][w].sum())
            pr('%3d   %5d   %9.0f   %+12.0f   %16.3f   %12.3f   %+8.3f' % (k + 1, int(w.sum()), float(np.median(np.abs(dk))), float(dk.mean()), a_, b_, b_ - a_)); rows.append((k + 1, int(w.sum()), float(np.median(np.abs(dk))), float(dk.mean()), a_, b_))
    pr('by quarter:')
    for qi, q in enumerate(H.QUADS):
        w = ok[qi]; dq = d[qi][w]; a_, b_ = float(sh[qi][w].sum()), float(sm[qi][w].sum())
        pr('  %s   %4d patches   middle |diff| %4.0f   mean %+5.0f   his %8.3f   the model %8.3f   short by %+7.3f   (blank patches there: %d, holding %+.3f by the model)' % (q, int(w.sum()), float(np.median(np.abs(dq))), float(dq.mean()), a_, b_, b_ - a_, int((~w).sum()), float(sm[qi][~w].sum())))
    inner = ok & (np.arange(20) < 10)[None, :, None]; outer = ok & (np.arange(20) >= 10)[None, :, None]
    pr('rings 1 to 10: his %.3f, the model %.3f (short by %+.3f); rings 11 to 20: his %.3f, the model %.3f (short by %+.3f)' % (sh[inner].sum(), sm[inner].sum(), sm[inner].sum() - sh[inner].sum(), sh[outer].sum(), sm[outer].sum(), sm[outer].sum() - sh[outer].sum()))
    # how the large differences are signed in the outer rings: depressions too shallow?
    w = outer & (hs < 0); pr('in rings 11 to 20, where his table has a depression (%d patches): his depth %.0f feet in the mean, the model\'s %.0f' % (int(w.sum()), float(-hs[w].mean() / H.FT), float(-m[w].mean() / H.FT)))
    w = outer & (hs > 0); pr('in rings 11 to 20, where his table has an altitude (%d patches): his height %.0f feet in the mean, the model\'s %.0f' % (int(w.sum()), float(hs[w].mean() / H.FT), float(m[w].mean() / H.FT)))
    R[o] = dict(rows=rows, d=[[None if np.isnan(v) else float(v) for v in d[qi].ravel()] for qi in range(4)])
    pr('')
json.dump(R, open(H.HOME + 'after/where.json', 'w')); open(H.HOME + 'after/where.out', 'w').write('\n'.join(out) + '\n')
