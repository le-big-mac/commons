# After-look 3: the checker's seventh report reckoned again by me (the western skyline and the rest), and the numbers the page will need.
# Nothing here is a sealed line.   look3.py > look3.out   (also writes squares-g13.tsv and bins.tsv for the pictures)
import sys, os, csv, math, collections
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'dates'); sys.path.insert(0, D + 'ground')
import ostat, score_orient as so, score_ground as sg
from year import year
OP = ostat.offset_plain_h; rows = []; seen = set(); WK = ('w260', 'w265', 'w270', 'w275', 'w280'); XK = ('x260', 'x265', 'x270', 'x275', 'x280')
for cn in so.COUNTRIES:
    G = {r['id']: r for r in csv.DictReader(open(D + f'out/ground/{cn}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}; W = {r['id']: r for r in csv.DictReader(open(D + f'out/west/{cn}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
    for r in csv.DictReader(open(D + f'out/axes/{cn}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if not ostat.use(r) or r['id'] in seen: continue
        seen.add(r['id']); g = G[r['id']]; w = W[r['id']]; y = year(r['start_date'])
        rows.append((cn, float(r['lat']), float(r['lon']), float(r['az_w']), float(g['gx']), float(g['gy']), float(g['z']), y if y is not None else 9999) + tuple(float(g[k]) for k in sg.HK) + tuple(float(g[k]) for k in sg.FK) + tuple(float(w[k]) for k in WK) + tuple(float(w[k]) for k in XK) + tuple(float(g[k + q]) for k in sg.CK for q in ('gx', 'gy', 'z')))
ctry = np.array([r[0] for r in rows]); A = np.array([r[1:] for r in rows]); lat, lon, az, gx, gy, z, yr = (A[:, i] for i in range(7)); HE = A[:, 7:12]; FE = A[:, 12:17]; HW = A[:, 17:22]; FW = A[:, 22:27]; C = A[:, 27:39].reshape(-1, 4, 3)
n = len(rows); g = np.hypot(gx, gy); c = sg.pull(gx, gy); t = np.tan(np.radians(lat)); sE = np.median(HE, 1) * t; sW = np.median(HW, 1) * t; fE = np.median(FE, 1) * t; fW = np.median(FW, 1) * t
st = g >= sg.STEEP; fl = g < sg.FLAT; bins = np.floor(az % 180.0).astype(int); sq = (np.floor(lat) * 1000 + np.floor(lon)).astype(np.int64); cell = (np.floor(lat * 2) * 10000 + np.floor(lon * 2)).astype(np.int64); ucell, celli = np.unique(cell, return_inverse=True)
Hc = np.zeros((len(ucell), 180)); np.add.at(Hc, (celli, bins), 1.0); own = np.array([OP(Hc[i]) for i in range(len(ucell))]); own = np.where(np.isnan(own) | (np.abs(own) > 30.0), 0.0, own)[celli]
dn = ((90.0 - az - own + 90.0) % 180.0) - 90.0; win = np.abs(dn) <= 45.0; cnt = collections.Counter(cell[win].tolist()); use = win & np.array([cnt[k] >= 30 for k in cell])
b0 = sg.coef(dn[use], np.column_stack([c, sE])[use], cell[use]); print(f'the sealed fit again: contours {b0[0]:+.2f}, horizon {b0[1]:+.3f} on {int(use.sum())} outlines'); assert abs(b0[1] + 0.150) < 0.0006 and use.sum() == 165273
def both(k, cols, cells=None, ndraw=1000, seed=20261205):
    """coefficients inside cells, with the s.d. by dealing again (199) and by whole one-degree squares drawn again"""
    cells = cell if cells is None else cells; X = np.column_stack(cols)[k]; y = dn[k]; cl = cells[k]; b, sd, p, nc = sg.fit(y, X, cl, nperm=199)
    u, inv, cn_ = np.unique(cl, return_inverse=True, return_counts=True); dm = lambda v: v - (np.bincount(inv, v) / cn_)[inv]; Z = np.column_stack([dm(X[:, j]) for j in range(X.shape[1])]); yy = dm(y)
    us, si = np.unique(sq[k], return_inverse=True); m = Z.shape[1]; AA = np.zeros((len(us), m, m)); BB = np.zeros((len(us), m))
    for i in range(m):
        BB[:, i] = np.bincount(si, Z[:, i] * yy, minlength=len(us))
        for j in range(m): AA[:, i, j] = np.bincount(si, Z[:, i] * Z[:, j], minlength=len(us))
    rng = np.random.default_rng(seed); ds = []
    for _ in range(ndraw):
        ix = rng.integers(0, len(us), len(us)); ds.append(np.linalg.solve(AA[ix].sum(0), BB[ix].sum(0)))
    ds = np.array(ds); return b, sd, ds.std(0), np.percentile(ds, [2.5, 97.5], axis=0), int(k.sum())
def show(name, k, cols, labels, cells=None):
    b, sd, sdq, rg, m = both(k, cols, cells); print(f'   {name} ({m}): ' + '; '.join(f'{lab} {b[i]:+.3f} (dealt {sd[i]:.3f}; by squares {sdq[i]:.3f}, {rg[0][i]:+.3f} to {rg[1][i]:+.3f})' for i, lab in enumerate(labels) if lab)); return b, sd, sdq, rg
print('\n1. THE SEALED LINES\' ERRORS BY SQUARES DRAWN AGAIN (the checker\'s M3)')
show('G3: all', use, [c, sE], ['', 'east']); show('G5: flat sites', use & fl, [c, sE], ['', 'east'])
old = win & (yr <= 1499); co = collections.Counter(sq[old].tolist()); ko = old & np.array([co[v] >= 10 for v in sq]); show('G6: built to 1499 (one-degree squares)', ko, [c, sE], ['', 'east'], cells=sq)
print('\n2. THE WESTERN SKYLINE BESIDE THE EASTERN (the checker\'s S1): the sunrise shift of the east and the sunset shift of the west, each the horizon times the tangent of the latitude')
print(f'   east and west shifts go together inside squares at {np.corrcoef(sE[use] - (np.bincount(celli[use], sE[use], minlength=len(ucell)) / np.maximum(np.bincount(celli[use], minlength=len(ucell)), 1))[celli[use]], sW[use] - (np.bincount(celli[use], sW[use], minlength=len(ucell)) / np.maximum(np.bincount(celli[use], minlength=len(ucell)), 1))[celli[use]])[0, 1]:+.3f}')
bw = show('all', use, [c, sE, sW], ['contours', 'east', 'west']); show('from 1 km outward', use, [c, fE, fW], ['', 'east', 'west']); show('flat sites', use & fl, [c, sE, sW], ['', 'east', 'west']); show('built to 1499', ko, [c, sE, sW], ['', 'east', 'west'], cells=sq)
show('sloping sites that rise to the north (face south)', use & st & (gy > 0), [sE, sW], ['east', 'west']); show('sloping sites that rise to the south (face north)', use & st & (gy < 0), [sE, sW], ['east', 'west'])
show('with the site\'s own rise to the east in the fit (per 1 in 1)', use, [c, sE, sW, gx], ['', 'east', 'west', 'rise east'])
for cn in ('france', 'great-britain', 'germany', 'italy', 'spain'): show(cn, use & (ctry == cn), [c, sE, sW], ['', 'east', 'west'])
neg = 0; tot = 0; lst = []
for cn in so.COUNTRIES:
    k = use & (ctry == cn)
    if k.sum() >= 1500: bb = sg.coef(dn[k], np.column_stack([c, sE, sW])[k], cell[k]); tot += 1; neg += bb[1] < 0; lst.append(f'{cn} {bb[1]:+.2f}, {bb[2]:+.2f}')
print(f'   by country with 1,500 in the fit, east and west: ' + '; '.join(lst)); b1 = [sg.coef(dn[use & (ctry == cn)], np.column_stack([c, sE])[use & (ctry == cn)], cell[use & (ctry == cn)])[1] for cn in so.COUNTRIES if (use & (ctry == cn)).sum() >= 1500]; print(f'   the sealed fit (east alone) by country: {sum(1 for v in b1 if v < 0)} of {len(b1)} below 0')
for name, a_, b_ in (('1500 to 1799', 1500, 1799), ('1800 to 1899', 1800, 1899), ('1800 on', 1800, 9000), ('1900 on', 1900, 9000)):
    k0 = win & (yr >= a_) & (yr <= b_); co2 = collections.Counter(sq[k0].tolist()); k = k0 & np.array([co2[v] >= 10 for v in sq]); show('built ' + name, k, [c, sE, sW], ['', 'east', 'west'], cells=sq)
print('   per degree of HORIZON (not of shift), by latitude:')
for lo_, hi_ in ((35, 42), (42, 45), (45, 48), (48, 51), (51, 54), (54, 72)):
    k = use & (lat >= lo_) & (lat < hi_); b, sd, sdq, rg, m = both(k, [c, np.median(HE, 1), np.median(HW, 1)]); print(f'      {lo_} to {hi_} north ({m}): east {b[1]:+.3f} (by squares {sdq[1]:.3f}); west {b[2]:+.3f} ({sdq[2]:.3f}); mean tangent {np.mean(t[k]):.2f}')
print('\n3. THE TILT OF THE SKYLINE AT EACH END (the checker\'s M2): east, the horizon at 95 and 100 degrees less that at 80 and 85; west, turned half round: at 275 and 280 less at 260 and 265')
tE = ((HE[:, 3] + HE[:, 4]) / 2 - (HE[:, 0] + HE[:, 1]) / 2) * t; tW = ((HW[:, 3] + HW[:, 4]) / 2 - (HW[:, 0] + HW[:, 1]) / 2) * t
show('all', use, [c, sE, sW, tE, tW], ['contours', 'east level', 'west level', 'east tilt', 'west tilt']); show('flat sites', use & fl, [c, sE, sW, tE, tW], ['contours', 'east level', 'west level', 'east tilt', 'west tilt'])
print('\n4. WHO CARRIES IT (the checker\'s M7)')
u, inv, cn_ = np.unique(cell[use], return_inverse=True, return_counts=True); dm = lambda v: v - (np.bincount(inv, v) / cn_)[inv]; lev = dm(sE[use]) ** 2; print(f'   of the eastern shift\'s weight in the fit, Italy holds {lev[ctry[use] == "italy"].sum() / lev.sum():.2f}, France {lev[ctry[use] == "france"].sum() / lev.sum():.2f}, Spain {lev[ctry[use] == "spain"].sum() / lev.sum():.2f}, Switzerland and Austria {lev[(ctry[use] == "switzerland") | (ctry[use] == "austria")].sum() / lev.sum():.2f}')
show('with the shifts held at 3 degrees where they are more', use, [c, np.minimum(sE, 3.0), np.minimum(sW, 3.0)], ['', 'east', 'west']); show('outlines whose two shifts are both under 3 degrees', use & (sE < 3) & (sW < 3), [c, sE, sW], ['', 'east', 'west'])
print('\n5. THE FLOOR OF THE WINDOW (the checker\'s minor 1)'); dperp = np.abs(dn) >= 60.0; floor = dperp.sum() / 60.0 * 90.0; print(f'   outlines within 30 degrees of the crosswise direction: {int(dperp.sum())}; so the floor under the window is about {floor:.0f} of its {int(win.sum())} outlines: {floor / win.sum():.3f}; a coefficient of -0.150 is one in {1 / 0.150:.1f} of the window and one in {(1 - floor / win.sum()) / 0.150:.1f} of those set toward their square\'s direction')
print('\n6. SOUTH-FACING SITES BY STEEPNESS (the checker\'s minor 3): share whose downhill lies in the southern half, sites and control points of like steepness')
cgx, cgy = C[:, :, 0], C[:, :, 1]; cgn = np.hypot(cgx, cgy)
for a_, b_ in ((0.02, 0.05), (0.05, 0.10), (0.10, 0.20), (0.20, 0.40), (0.40, 9)):
    k = (g >= a_) & (g < b_); kc = (cgn >= a_) & (cgn < b_); print(f'   slope {a_} to {b_}: sites {np.mean(gy[k] > 0):.3f} of {int(k.sum())}; control points {np.mean(cgy[kc] > 0):.3f} of {int(kc.sum())}')
print('\n7. HINTON BY THE LINE\'S OWN MEASURE, COUNTRY BY COUNTRY (the checker\'s M8)'); wine = np.abs(90 - az) <= 45; sa, ca = np.sin(np.radians(az)), np.cos(np.radians(az)); e_site = -(gx * sa + gy * ca) > 0; e_ctrl = -(cgx * sa[:, None] + cgy * ca[:, None]) > 0; cst = cgn >= sg.STEEP; usq, sqi = np.unique(sq, return_inverse=True); rng = np.random.default_rng(20261205)
for cn in ('great-britain', 'france', 'germany', 'italy', 'spain'):
    k = (ctry == cn) & wine; S = np.zeros((len(usq), 4)); np.add.at(S[:, 0], sqi[k], (e_site & st)[k].astype(float)); np.add.at(S[:, 1], sqi[k], st[k].astype(float)); np.add.at(S[:, 2], sqi[k], (e_ctrl & cst)[k].sum(1).astype(float)); np.add.at(S[:, 3], sqi[k], cst[k].sum(1).astype(float)); S = S[S[:, 1] + S[:, 3] > 0]
    f_ = lambda v: v[0] / v[1] - v[2] / v[3]; tot_ = S.sum(0); ds = [f_(S[rng.integers(0, len(S), len(S))].sum(0)) for _ in range(1000)]; lo_, hi_ = np.percentile(ds, [2.5, 97.5]); print(f'   {cn}: the ground falls toward the east end at {tot_[0] / tot_[1]:.3f} of {int(tot_[1])} sloping sites against {tot_[2] / tot_[3]:.3f} of {int(tot_[3])} control points: {f_(tot_):+.3f} ({lo_:+.3f} to {hi_:+.3f})')
print('\n8. FOR THE PICTURES')
# (a) flat-site and sloping-site offsets of the one-degree squares of G13
nf = g >= sg.NOTFLAT; out = []
for i in range(len(usq)):
    kq = sqi == i; a_, b_ = kq & fl, kq & nf
    if a_.sum() >= 80 and b_.sum() >= 80:
        oa, ob = ostat.offset_plain(az[a_])[0], ostat.offset_plain(az[b_])[0]
        if not (math.isnan(oa) or math.isnan(ob)): out.append((oa, ob, int(a_.sum()), int(b_.sum())))
open(D + 'ground/after/squares-g13.tsv', 'w').write('flat\tsloping\tnflat\tnsloping\n' + ''.join(f'{a:.2f}\t{b:.2f}\t{m1}\t{m2}\n' for a, b, m1, m2 in out)); xs = np.array([o[0] for o in out]); ys = np.array([o[1] for o in out]); print(f'   squares-g13.tsv: {len(out)} squares; the two offsets go together at {np.corrcoef(xs, ys)[0, 1]:+.3f} (sealed: +0.781 over 186); flat from {xs.min():+.1f} to {xs.max():+.1f}, sloping from {ys.min():+.1f} to {ys.max():+.1f}')
# (b) the axis by the size of the eastern and of the western shift (each less its square's mean; the contours' turning and the other end's taken off)
bb = bw[0]; res_e = dm(dn[use]) - bb[0] * dm(c[use]) - bb[2] * dm(sW[use]); res_w = dm(dn[use]) - bb[0] * dm(c[use]) - bb[1] * dm(sE[use]); edges = [-99, -4, -2, -1, 0, 1, 2, 4, 8, 99]; lines = ['end\tlow\thigh\tn\tmean_shift\tmean_axis\tse\n']
for nm, d_, r_ in (('east', dm(sE[use]), res_e), ('west', dm(sW[use]), res_w)):
    for a_, b_ in zip(edges[:-1], edges[1:]):
        k = (d_ >= a_) & (d_ < b_); lines.append(f'{nm}\t{a_}\t{b_}\t{int(k.sum())}\t{d_[k].mean():.3f}\t{r_[k].mean():.3f}\t{r_[k].std() / math.sqrt(k.sum()):.3f}\n'); print(f'   {nm} end, shift less the square\'s mean {a_:+5.0f} to {b_:+5.0f}: {int(k.sum()):6d} outlines, mean shift {d_[k].mean():+6.2f}, mean axis {r_[k].mean():+6.2f} (s.e. {r_[k].std() / math.sqrt(k.sum()):.2f})')
open(D + 'ground/after/bins.tsv', 'w').write(''.join(lines))
