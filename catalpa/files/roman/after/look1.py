# After the scoring: the figures of the checker's seventeenth report that the page uses, counted again by me.  Not sealed; no expectation written (I had read the report).
import sys, os, csv, math, collections
import numpy as np
RM = os.path.expanduser('~/roman/'); D = os.path.expanduser('~/orient/'); sys.path.insert(0, RM + 'sheet'); sys.path.insert(0, D + 'src'); import score_roman as S, ostat
F = S.fields('italy'); G = S.groups(F); B = S.beside(F); X = S.extended(F)
rows = []; seen = set()
for r in csv.DictReader(open(D + 'out/axes/italy.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
    if r['id'] in seen or not ostat.use(r): continue
    seen.add(r['id']); rows.append((float(r['lat']), float(r['lon']), float(r['az_w']), float(r['area'])))
lat = np.array([r[0] for r in rows]); lon = np.array([r[1] for r in rows]); az = np.array([r[2] for r in rows]); area = np.array([r[3] for r in rows]); key = [S.corner_key(a, b) for a, b in zip(lat, lon)]
rom = np.array([k in F and F[k]['flag'] is not None and abs(F[k]['tn']) >= S.OFF for k in key]); idx = np.flatnonzero(rom); tn = np.array([F[key[i]]['tn'] for i in idx]); dg, dc = S.dg_dc(az[idx], tn); kk = [key[i] for i in idx]; gg = [G[k] for k in kk]
print(f'{len(idx)} usable outlines in the Roman fields of the lines; mean distance from the grid {dg.mean():.2f}, from the compass {dc.mean():.2f}')
def rng(stat, units, seed, nd=2000):
    u = sorted(set(units)); by = collections.defaultdict(list)
    for i, q in enumerate(units): by[q].append(i)
    r = np.random.default_rng(seed); ds = []
    for _ in range(nd):
        ii = [i for j in r.integers(0, len(u), len(u)) for i in by[u[j]]]; v = stat(np.array(ii, int))
        if v is not None: ds.append(v)
    return np.percentile(ds, [2.5, 97.5])
# A: by neighbours within 1 km (any usable outline of Italy)
mlat = 111132.0; nb = np.zeros(len(idx), int)
for j, i in enumerate(idx):
    m = (np.abs(lat - lat[i]) < 0.01) & (np.abs(lon - lon[i]) < 0.015); d = np.hypot((lat[m] - lat[i]) * mlat, (lon[m] - lon[i]) * mlat * math.cos(math.radians(lat[i]))); nb[j] = int((d <= 1000.0).sum()) - 1
print('A. by other usable outlines within 1 km: outlines | from the grid | from the compass | within 5 degrees of the grid')
for nm, m in (('none', nb == 0), ('1 to 4', (nb >= 1) & (nb <= 4)), ('5 or more', nb >= 5)): print(f'   {nm}: {int(m.sum())} | {dg[m].mean():.2f} | {dc[m].mean():.2f} | {(dg[m] <= 5).mean():.3f}')
big = area[idx] >= 700.0; print(f'   outlines with a floor of 700 square metres or more: {int(big.sum())} | {dg[big].mean():.2f} | {dc[big].mean():.2f}')
# F: field by field, and without the three fullest fields
cnt = collections.Counter(kk); wins = sum(1 for k in cnt if dg[[i for i, q in enumerate(kk) if q == k]].mean() < dc[[i for i, q in enumerate(kk) if q == k]].mean()); top3 = [k for k, v in cnt.most_common(3)]
m = np.array([q not in top3 for q in kk]); r = rng(lambda ii: float(dg[m][ii].mean() - dc[m][ii].mean()), [q for q in kk if q not in top3], 11)
print(f'F. the grid is the nearer (means) in {wins} of {len(cnt)} fields; without the three fields that hold most ({sum(cnt[k] for k in top3)} outlines): {dg[m].mean():.2f} and {dc[m].mean():.2f}; grid less compass {dg[m].mean() - dc[m].mean():+.2f} ({r[0]:+.2f} to {r[1]:+.2f}, fields drawn again)')
# B: the lean toward true east, by the width of the window
e_raw = (az[idx] - (tn + 90.0) + 90.0) % 180.0 - 90.0; ee = -np.sign(tn) * e_raw
print('B. outlines within so many degrees of the arm nearest east: how far off it toward true east (range by fields drawn again; by grids drawn again)')
for w in (3.0, 6.0, 8.0, 10.0, 15.0):
    m = np.abs(e_raw) <= w; st = lambda ii: float(ee[m][ii].mean()) if len(ii) >= 5 else None; a = rng(st, [q for q, t in zip(kk, m) if t], 12); b = rng(st, [q for q, t in zip(gg, m) if t], 13)
    print(f'   {w:.0f}: {int(m.sum())} outlines, {ee[m].mean():+.2f} ({a[0]:+.2f} to {a[1]:+.2f}; {b[0]:+.2f} to {b[1]:+.2f})')
m = (np.abs(e_raw) > 6) & (np.abs(e_raw) <= 15); print(f'   between 6 and 15 degrees off the arm nearest east: {int(m.sum())} outlines, {int((ee[m] > 0).sum())} on its east side, {int((ee[m] < 0).sum())} on the other')
d5 = S.fold45(az[idx] - tn); m = np.abs(d5) <= 5; sg = -np.sign(tn) * d5; print(f'   the {int(m.sum())} outlines within 5 degrees of an arm stand {sg[m].mean():+.2f} degrees off it toward the compass point on average, spread (s.d.) {sg[m].std():.2f}')
# C: a ladder of made-up bearings
print('C. each grid\'s churches against a ladder of made-up bearings (every quarter degree from 0 to 44.75): where the mean distance is least (range: the churches drawn again 1,000 times)')
lad = np.arange(0, 45, 0.25); gtn = {g: float(np.mean([F[q]['tn'] for q in G if G[q] == g])) for g in set(G.values())}
for g in sorted(set(gg)):
    ii = np.array([i for i, q in enumerate(gg) if q == g]); a = az[idx][ii]; M = np.abs(S.fold45(a[None, :] - lad[:, None])); best = lad[M.mean(1).argmin()]; r_ = np.random.default_rng(14 + g); bs = [lad[M[:, r_.integers(0, len(ii), len(ii))].mean(1).argmin()] for _ in range(1000)]; lo, hi = np.percentile(bs, [2.5, 97.5])
    print(f'   grid {g} (found bearing {gtn[g]:+.1f}; {len(ii)} outlines): least at {best:.2f} ({lo:.2f} to {hi:.2f})')
# D: Roman fields less the 110 others, by the cross of the whole field's roads
tr = np.array([F[key[i]]['tn_rho'] for i in idx]); m3 = np.abs(tr) >= S.OFF; g3, c3 = S.dg_dc(az[idx][m3], tr[m3]); k3 = [q for q, t in zip(kk, m3) if t]
oth = np.array([k in F and F[k]['flag'] is None and k not in B and F[k]['R'] >= S.RMIN and abs(F[k]['tn_rho']) >= S.OFF for k in key]); io = np.flatnonzero(oth); go, co = S.dg_dc(az[io], np.array([F[key[i]]['tn_rho'] for i in io])); ko = [key[i] for i in io]
ra = rng(lambda ii: float(g3[ii].mean() - c3[ii].mean()), k3, 15); rb = rng(lambda ii: float(go[ii].mean() - co[ii].mean()), ko, 16); r_ = np.random.default_rng(17); u3 = sorted(set(k3)); uo = sorted(set(ko)); b3 = collections.defaultdict(list); bo = collections.defaultdict(list)
for i, q in enumerate(k3): b3[q].append(i)
for i, q in enumerate(ko): bo[q].append(i)
ds = []
for _ in range(2000):
    ii = [i for j in r_.integers(0, len(u3), len(u3)) for i in b3[u3[j]]]; jj = [i for j in r_.integers(0, len(uo), len(uo)) for i in bo[uo[j]]]; ds.append(float(g3[ii].mean() - c3[ii].mean()) - float(go[jj].mean() - co[jj].mean()))
lo, hi = np.percentile(ds, [2.5, 97.5])
print(f'D. grid less compass by the cross of the whole field\'s roads: Roman fields {g3.mean() - c3.mean():+.2f} ({ra[0]:+.2f} to {ra[1]:+.2f}); the {len(uo)} other fields {go.mean() - co.mean():+.2f} ({rb[0]:+.2f} to {rb[1]:+.2f}); Roman less others {(g3.mean() - c3.mean()) - (go.mean() - co.mean()):+.2f} ({lo:+.2f} to {hi:+.2f}, fields drawn again in each)')
# E: which arm, like with like
d5 = S.fold45(az[idx] - tn); near = np.abs(d5) <= 5; east = np.abs((az[idx][near] - (tn[near] + 90.0) + 90.0) % 180.0 - 90.0) <= 45.0; r = rng(lambda ii: float(east[ii].mean()), [q for q, t in zip(kk, near) if t], 18)
els = np.array([not (k in F and F[k]['flag']) and k not in X for k in key]); dce = np.abs(S.fold45(az[els])); nc = dce <= 5; ec = np.abs(az[els][nc] - 90.0) <= 45.0
no = np.abs(S.fold45(az[io] - np.array([F[key[i]]['tn_rho'] for i in io]))) <= 5; to = np.array([F[key[i]]['tn_rho'] for i in io]); eo = np.abs((az[io][no] - (to[no] + 90.0) + 90.0) % 180.0 - 90.0) <= 45.0
print(f'E. of the outlines within 5 degrees of an arm of their grid, along the arm nearest east: {int(east.sum())} of {int(near.sum())} = {east.mean():.3f} ({r[0]:.3f} to {r[1]:.3f}); of Italy\'s outlines elsewhere within 5 degrees of a compass point, along east-west: {int(ec.sum())} of {int(nc.sum())} = {ec.mean():.3f}; in the other gridded fields, of those within 5 degrees of an arm of their cross, along the arm nearest east: {eo.mean():.3f}')
r = rng(lambda ii: float((dc[ii] <= 5).mean()), kk, 19); print(f'G. within 5 degrees of a compass point: {int((dc <= 5).sum())} of {len(dc)} = {(dc <= 5).mean():.3f} ({r[0]:.3f} to {r[1]:.3f}, fields drawn again); by chance 0.111')
