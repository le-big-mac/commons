#!/usr/bin/env python3
"""AFTER THE RUN: figures of my checker's report (check-self-81) made again by my own program before I tell them.
 A. A table TRUE to ten feet (the model at the fitted place, an even error within ten feet, rounded to five), read at the
    place and 20 m off: how many in a hundred lie within ten feet. His has 17.
 B. The far south of the southern observatory (rings 16 to 20, the two southern quarters): his height less the model's.
 C. Within ten feet in the ten inner rings.
 D. Tables with errors of HIS size (the model at the fitted place plus his own differences shuffled within each ring):
    how far from the fitted place the fit finds them (ten for each observatory).
 E. The Earth's density under each doubt, and under all together."""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
import sys, json, math, random
import numpy as np
sys.path.insert(0, os.path.expanduser('~/huttonmap/src'))
import hutton as H
J = json.load(open(H.HOME + 'out/real.json')); G = H.Ground(); alt, dep, seen = H.read_tables(); P = H.patch_points(); out = []
def pr(s=''):
    print(s, flush=True); out.append(s); open(H.HOME + 'after/remake.out', 'w').write('\n'.join(out) + '\n')
rnd = random.Random(1778); M = {}; D = {}; HS = {}
for o in H.OBS:
    f = J[o]['fit']; hs = H.his_signed(alt, dep, o); h, idx = H.patch_means(G, P, f['x'], f['y'], f['turn']); m = np.bincount(idx, weights=P[5] * h, minlength=960).reshape(4, 20, 12) - f['level']
    M[o] = m; HS[o] = hs; D[o] = (hs - m) / H.FT
pr('== A. a table true to ten feet')
for o in H.OBS:
    f = J[o]['fit']; ok = ~np.isnan(HS[o]); true10 = np.where(ok, 5 * np.round((M[o] / H.FT + np.array([rnd.uniform(-10, 10) for _ in range(960)]).reshape(4, 20, 12)) / 5), np.nan)
    res = []
    for dx, dy in ((0, 0), (20, 0), (0, 20), (0, -20)):
        h2, idx2 = H.patch_means(G, P, f['x'] + dx, f['y'] + dy, f['turn']); m2 = np.bincount(idx2, weights=P[5] * h2, minlength=960).reshape(4, 20, 12)
        d = true10[ok] - (m2[ok] / H.FT); d = d - np.median(d); res.append(100.0 * float((np.abs(d) <= 10).mean()))
    pr('   %s: within ten feet, of 100: read at the place %.0f; 20 m east %.0f; 20 m north %.0f; 20 m south %.0f. His own table: %.0f' % (o, res[0], res[1], res[2], res[3], 100.0 * J[o]['within10'] / J[o]['n']))
pr('== B. the far south of the southern observatory')
d = D['O']; w = ~np.isnan(d); far = np.zeros((4, 20, 12), bool); far[2:, 15:, :] = True; w2 = w & far
pr('   rings 16 to 20, south-west and south-east quarters: %d patches; his less the model %+.0f feet in the mean; where his table has an altitude (%d) %+.0f; a depression (%d) %+.0f'
   % (int(w2.sum()), float(d[w2].mean()), int((w2 & (HS['O'] > 0)).sum()), float(d[w2 & (HS['O'] > 0)].mean()), int((w2 & (HS['O'] < 0)).sum()), float(d[w2 & (HS['O'] < 0)].mean())))
pr('   the ridge (south-west quarter, sectors 8 and 9): ring 19 his %.0f and %.0f, the model %.0f and %.0f; ring 20 his %.0f and %.0f, the model %.0f and %.0f' % (HS['O'][2, 18, 7] / H.FT, HS['O'][2, 18, 8] / H.FT, M['O'][2, 18, 7] / H.FT, M['O'][2, 18, 8] / H.FT, HS['O'][2, 19, 7] / H.FT, HS['O'][2, 19, 8] / H.FT, M['O'][2, 19, 7] / H.FT, M['O'][2, 19, 8] / H.FT))
below = w2 & (HS['O'] > 0) & (M['O'] < 0); pr('   of his %d altitudes there, %d stand where the model\'s ground is below the level' % (int((w2 & (HS['O'] > 0)).sum()), int(below.sum())))
northq = np.zeros((4, 20, 12), bool); northq[:2, 15:, :] = True; w3 = w & northq; pr('   the two northern quarters, rings 16 to 20: %d patches; his less the model %+.0f in the mean; middle |difference| %.0f' % (int(w3.sum()), float(d[w3].mean()), float(np.median(np.abs(d[w3])))))
pr('== C. the ten inner rings')
for o in H.OBS:
    d = D[o]; inner = ~np.isnan(d) & (np.arange(20) < 10)[None, :, None]; pr('   %s: %d patches; within ten feet %d (%.0f in 100); within five %d' % (o, int(inner.sum()), int((np.abs(d[inner]) <= 10).sum()), 100.0 * float((np.abs(d[inner]) <= 10).mean()), int((np.abs(d[inner]) <= 5).sum())))
pr('== E. the Earth\'s density (times water) from the model out to 50 km')
base = J['density']['fine50'] / 1000.0
pr('   as sealed (rock 2,700; 11.6 seconds): %.2f' % base)
pr('   rock 2,600 to 2,800: %.2f to %.2f; the stars 12.2 to 11.1 seconds: %.2f to %.2f; the sum 3 in 100 either way: %.2f to %.2f' % (base * 2600 / 2700, base * 2800 / 2700, base * 11.6 / 12.2, base * 11.6 / 11.1, base * 0.97, base * 1.03))
pr('   all three together: %.2f to %.2f' % (base * 2600 / 2700 * 11.6 / 12.2 * 0.97, base * 2800 / 2700 * 11.6 / 11.1 * 1.03))
pr('   his own sum with his own rock (2,500): %.2f; with rock 2,700: %.2f. Of the %.1f in 100 by which 4.5 falls short of 5.51, his sum is %.1f and his rock %.1f' % (J['density']['his'] / 1000 * 2500 / 2700, J['density']['his'] / 1000, 100 * (1 - 4.5 / 5.51), 100 * (1 - J['density']['his'] / J['density']['fine50']), 100 * (1 - 2500 / 2700.0)))
pr('== D. tables with errors of his size, shuffled within each ring')
for o in H.OBS:
    f = J[o]['fit']; ds = []
    for t in range(10):
        hs2 = np.full((4, 20, 12), np.nan)
        for k in range(20):
            okk = ~np.isnan(HS[o][:, k, :]); v = list((HS[o][:, k, :] - M[o][:, k, :])[okk]); rnd.shuffle(v); tmp = np.full((4, 12), np.nan); tmp[okk] = M[o][:, k, :][okk] + np.array(v); hs2[:, k, :] = tmp
        x2, y2, t2, l2 = H.refit_near(G, hs2, f['x'], f['y'], f['turn']); ds.append(math.hypot(x2 - f['x'], y2 - f['y']))
    ds.sort(); pr('   %s: found again at %s m from the place (middle %.0f, most %.0f)' % (o, ' '.join('%.0f' % v for v in ds), 0.5 * (ds[4] + ds[5]), ds[-1]))
