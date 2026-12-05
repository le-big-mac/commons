# After-looks at the horizon's coefficient (not sealed lines; expectations in expect-after.md, written before this was run).
#   look1.py > look1.out
import sys, os, csv, math, collections
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'dates'); sys.path.insert(0, D + 'ground')
import ostat, score_orient as so, score_ground as sg
rows = sg.read(D + 'out/axes', D + 'out/ground'); n = len(rows); OP = ostat.offset_plain_h
az = np.array([r['az'] for r in rows]); lat = np.array([r['lat'] for r in rows]); lon = np.array([r['lon'] for r in rows]); gx = np.array([r['gx'] for r in rows]); gy = np.array([r['gy'] for r in rows])
h = np.array([r['h'] for r in rows]); cg = np.array([r['ctrl'] for r in rows]); cz = np.array([r['cz'] for r in rows]); ctry = np.array([r['country'] for r in rows]); yr = np.array([r['year'] if r['year'] is not None else 9999 for r in rows])
g = np.hypot(gx, gy); c = sg.pull(gx, gy); t = np.tan(np.radians(lat)); s = h * t; fl = g < sg.FLAT; bins = np.floor(az % 180.0).astype(int)
sq = (np.floor(lat) * 1000 + np.floor(lon)).astype(np.int64); cell = (np.floor(lat * 2) * 10000 + np.floor(lon * 2)).astype(np.int64); ucell, celli = np.unique(cell, return_inverse=True)
Hc = np.zeros((len(ucell), 180)); np.add.at(Hc, (celli, bins), 1.0); own = np.array([OP(Hc[i]) for i in range(len(ucell))]); own = np.where(np.isnan(own) | (np.abs(own) > 30.0), 0.0, own)[celli]
dn = ((90.0 - az - own + 90.0) % 180.0) - 90.0; win = np.abs(dn) <= 45.0; cnt = collections.Counter(cell[win].tolist()); use = win & np.array([cnt[k] >= 30 for k in cell])
X = np.column_stack([c, s]); b0 = sg.coef(dn[use], X[use], cell[use])
print(f'the sealed fit again, as a check on this program: contours {b0[0]:+.2f}, horizon {b0[1]:+.3f} on {int(use.sum())} outlines (sealed output: +1.80, -0.150 on 165273)'); assert abs(b0[0] - 1.80) < 0.006 and abs(b0[1] + 0.150) < 0.0006 and use.sum() == 165273
def se(dnv, Xv, cellv, k):
    """the coefficient k and its s.d. by 199 dealings inside cells"""
    b, sd, p, nc = sg.fit(dnv, Xv, cellv, nperm=199); return b[k], sd[k], p[k]
# ---- A1: a wider contours term
cw = sg.pull(cg[:, :, 0].mean(1), cg[:, :, 1].mean(1)); gxw = (cz[:, 1] - cz[:, 3]) / 2000.0; gyw = (cz[:, 0] - cz[:, 2]) / 2000.0; cw2 = sg.pull(gxw, gyw)
print('\nA1. A WIDER CONTOURS TERM')
print(f'   the pull of the mean slope of the four control points goes with the site\'s own pull at {np.corrcoef(c[use], cw[use])[0, 1]:+.3f}; the pull of the plane through the four control points\' heights (2 km across) at {np.corrcoef(c[use], cw2[use])[0, 1]:+.3f}')
for name, extra in (('the mean slope of the four control points', [cw]), ('the plane through the control points\' heights', [cw2]), ('both', [cw, cw2])):
    Xw = np.column_stack([c] + extra + [s]); b, sd, p, nc = sg.fit(dn[use], Xw[use], cell[use], nperm=199)
    print(f'   with {name} added: site contours {b[0]:+.2f}; wider ' + ', '.join(f'{b[1 + i]:+.2f} (s.d. {sd[1 + i]:.2f})' for i in range(len(extra))) + f'; horizon {b[-1]:+.3f} (s.d. {sd[-1]:.3f})')
k = use & fl; Xw = np.column_stack([c, cw, cw2, s]); b, sd, p, nc = sg.fit(dn[k], Xw[k], cell[k], nperm=199); print(f'   flat sites alone with both added: wider {b[1]:+.2f}, {b[2]:+.2f}; horizon {b[3]:+.3f} (s.d. {sd[3]:.3f}; p {p[3]:.3f})  (sealed G5: -0.154)')
# ---- A2: by latitude, per degree of horizon
print('\nA2. BY LATITUDE, PER DEGREE OF HORIZON (a sunrise near east is moved by the horizon times the tangent of the latitude)')
for lo_, hi_ in ((35, 42), (42, 45), (45, 48), (48, 50), (50, 52), (52, 55), (55, 72)):
    k = use & (lat >= lo_) & (lat < hi_)
    if k.sum() < 3000: continue
    b, sd, p = se(dn[k], np.column_stack([c, h])[k], cell[k], 1); tm = float(np.mean(t[k])); print(f'   latitude {lo_} to {hi_}: {int(k.sum())} outlines; per degree of horizon {b:+.3f} (s.d. {sd:.3f}); mean tangent {tm:.2f}; so per degree of sunrise shift about {b / tm:+.3f}; s.d. of the horizon inside squares {np.std(h[k] - (np.bincount(np.unique(cell[k], return_inverse=True)[1], h[k]) / np.bincount(np.unique(cell[k], return_inverse=True)[1]))[np.unique(cell[k], return_inverse=True)[1]]):.2f}')
for name, k in (('south of 45', use & (lat < 45)), ('north of 50', use & (lat >= 50))):
    b, sd, p = se(dn[k], np.column_stack([c, h])[k], cell[k], 1); print(f'   {name}: {int(k.sum())} outlines; per degree of horizon {b:+.3f} (s.d. {sd:.3f}); mean tangent {np.mean(t[k]):.2f}')
# ---- A3: by date of building (one-degree squares with 10 or more of the group, as in G6)
print('\nA3. BY DATE OF BUILDING (dated outlines in the window; one-degree squares with 10 or more of the group)')
for name, a_, b_ in (('to 1499', 0, 1499), ('1500 to 1799', 1500, 1799), ('1800 to 1899', 1800, 1899), ('1900 on', 1900, 9000), ('1800 on', 1800, 9000), ('no date', 9999, 9999)):
    k0 = win & (yr >= a_) & (yr <= b_); co = collections.Counter(sq[k0].tolist()); k = k0 & np.array([co[v] >= 10 for v in sq])
    if k.sum() < 800: print(f'   {name}: too few ({int(k.sum())})'); continue
    b, sd, p, nc = sg.fit(dn[k], X[k], sq[k], nperm=199); print(f'   {name}: {int(k.sum())} outlines in {nc} squares: contours {b[0]:+.2f} (s.d. {sd[0]:.2f}); horizon {b[1]:+.3f} (s.d. {sd[1]:.3f}; p {p[1]:.3f})')
# ---- A4: is it carried by the highest horizons?
print('\nA4. BY THE SIZE OF THE SUNRISE SHIFT (each outline\'s shift less its half-degree square\'s mean)')
u, inv, cn_ = np.unique(cell[use], return_inverse=True, return_counts=True); dm = lambda v: v - (np.bincount(inv, v) / cn_)[inv]
ds = dm(s[use]); res = dm(dn[use]) - b0[0] * dm(c[use]); edges = [-99, -4, -2, -1, -0.5, 0, 0.5, 1, 2, 4, 8, 99]
print('   shift less the square\'s mean (degrees): outlines, mean shift, mean axis less the square\'s mean with the contours\' turning taken off (s.e.)')
for a_, b_ in zip(edges[:-1], edges[1:]):
    k = (ds >= a_) & (ds < b_); print(f'   {a_:+6.1f} to {b_:+6.1f}: {int(k.sum()):6d}  {ds[k].mean():+6.2f}  {res[k].mean():+6.2f} ({res[k].std() / math.sqrt(max(k.sum(), 1)):.2f})')
for lim in (1.0, 2.0, 4.0):
    k = np.abs(ds) < lim; kk = np.where(use)[0][k]; b, sd, p = se(dn[kk], X[kk], cell[kk], 1); print(f'   outlines within {lim:.0f} degrees of their square\'s mean shift: {int(k.sum())}; horizon {b:+.3f} (s.d. {sd:.3f}; p {p:.3f})')
zz = dm(s[use]) ** 2; percell = np.bincount(inv, zz); order = np.sort(percell)[::-1]; print(f'   of the fit\'s leverage (squared shift about the square\'s mean), the 14 squares that carry most (one in a hundred) hold {order[:14].sum() / order.sum():.2f}; the 69 that carry most (one in twenty) {order[:69].sum() / order.sum():.2f}')
keepc = set(u[np.argsort(percell)[::-1][69:]].tolist()); k = use & np.array([v in keepc for v in cell]); b, sd, p = se(dn[k], X[k], cell[k], 1); print(f'   with those 69 squares left out: horizon {b:+.3f} (s.d. {sd:.3f}; p {p:.3f}) on {int(k.sum())} outlines')
