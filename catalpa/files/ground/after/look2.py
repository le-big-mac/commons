# After-look 2: the tilt of the eastern skyline beside its level (expectations A5, A6 in expect-after.md, written before this was run).
#   look2.py > look2.out
import sys, os, csv, math, collections
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'dates'); sys.path.insert(0, D + 'ground')
import ostat, score_orient as so, score_ground as sg
rows = []; seen = set(); OP = ostat.offset_plain_h
for cn in so.COUNTRIES:
    G = {r['id']: r for r in csv.DictReader(open(D + f'out/ground/{cn}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
    for r in csv.DictReader(open(D + f'out/axes/{cn}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if not ostat.use(r) or r['id'] in seen: continue
        seen.add(r['id']); g = G[r['id']]; rows.append((cn, float(r['lat']), float(r['lon']), float(r['az_w']), float(g['gx']), float(g['gy'])) + tuple(float(g[k]) for k in sg.HK))
ctry = np.array([r[0] for r in rows]); A = np.array([r[1:] for r in rows]); lat, lon, az, gx, gy = A[:, 0], A[:, 1], A[:, 2], A[:, 3], A[:, 4]; H = A[:, 5:10]
g = np.hypot(gx, gy); c = sg.pull(gx, gy); t = np.tan(np.radians(lat)); h = np.median(H, 1); s = h * t; tilt = ((H[:, 3] + H[:, 4]) / 2 - (H[:, 0] + H[:, 1]) / 2) * t; fl = g < sg.FLAT; bins = np.floor(az % 180.0).astype(int)
cell = (np.floor(lat * 2) * 10000 + np.floor(lon * 2)).astype(np.int64); ucell, celli = np.unique(cell, return_inverse=True)
Hc = np.zeros((len(ucell), 180)); np.add.at(Hc, (celli, bins), 1.0); own = np.array([OP(Hc[i]) for i in range(len(ucell))]); own = np.where(np.isnan(own) | (np.abs(own) > 30.0), 0.0, own)[celli]
dn = ((90.0 - az - own + 90.0) % 180.0) - 90.0; win = np.abs(dn) <= 45.0; cnt = collections.Counter(cell[win].tolist()); use = win & np.array([cnt[k] >= 30 for k in cell])
b0 = sg.coef(dn[use], np.column_stack([c, s])[use], cell[use]); print(f'the sealed fit again: contours {b0[0]:+.2f}, horizon {b0[1]:+.3f} on {int(use.sum())}'); assert abs(b0[1] + 0.150) < 0.0006 and use.sum() == 165273
u, inv, cn_ = np.unique(cell[use], return_inverse=True, return_counts=True); dm = lambda v: v - (np.bincount(inv, v) / cn_)[inv]
print(f'the skyline\'s tilt (south-east side less north-east side, times the tangent of the latitude): s.d. inside squares {dm(tilt[use]).std():.2f} degrees (the level\'s: {dm(s[use]).std():.2f}); tilt and level go together at {np.corrcoef(dm(tilt[use]), dm(s[use]))[0, 1]:+.3f}; tilt and the site\'s pull at {np.corrcoef(dm(tilt[use]), dm(c[use]))[0, 1]:+.3f}; tilt above 0 (north-east lower) at {np.mean(tilt[use] > 0):.3f} of outlines')
for name, k in (('all', use), ('flat sites alone', use & fl)):
    b, sd, p, nc = sg.fit(dn[k], np.column_stack([c, s, tilt])[k], cell[k], nperm=199); print(f'{name} ({int(k.sum())}): contours {b[0]:+.2f} (s.d. {sd[0]:.2f}); level {b[1]:+.3f} (s.d. {sd[1]:.3f}; p {p[1]:.3f}); tilt {b[2]:+.3f} (s.d. {sd[2]:.3f}; p {p[2]:.3f})')
b, sd, p, nc = sg.fit(dn[use], np.column_stack([c, tilt])[use], cell[use], nperm=199); print(f'tilt without the level: {b[1]:+.3f} (s.d. {sd[1]:.3f})')
# the Sun's side: the horizon at 80 and 85 degrees (where a spring or summer Sun rises) against the horizon at 95 and 100 (autumn and winter)
hn = (H[:, 0] + H[:, 1]) / 2 * t; hs = (H[:, 3] + H[:, 4]) / 2 * t; b, sd, p, nc = sg.fit(dn[use], np.column_stack([c, hn, hs])[use], cell[use], nperm=199)
print(f'the two sides apart: the horizon at 80 and 85 degrees {b[1]:+.3f} (s.d. {sd[1]:.3f}); at 95 and 100 degrees {b[2]:+.3f} (s.d. {sd[2]:.3f})')
for cn in ('france', 'great-britain', 'germany', 'italy', 'spain'):
    k = use & (ctry == cn); b, sd, p, nc = sg.fit(dn[k], np.column_stack([c, s, tilt])[k], cell[k], nperm=199); print(f'   {cn} ({int(k.sum())}): level {b[1]:+.3f} (s.d. {sd[1]:.3f}); tilt {b[2]:+.3f} (s.d. {sd[2]:.3f})')
