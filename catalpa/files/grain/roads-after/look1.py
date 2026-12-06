# After-looks at the roads sheet (expectations C1 to C5 in expect-after.md, written before this was run).   look1.py > look1.out
import sys, os, csv, math, collections, glob
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'roads')
import ostat, score_orient as so, score_roads as sr, roads as rd
# ---- C1: which shifts do as well as the true pairing in Q1
sq = sr.read(); keys = sorted(sq); ix = {k: i for i, k in enumerate(keys)}; o = np.array([sq[k]['o'] for k in keys]); H = np.array([sq[k]['roads'] for k in keys]); h = H[:, (1, 3)][:, :, 1:].sum((1, 2)); R, rho, tot = sr.grain(h); ok = tot >= 200000.0
a0 = float(np.mean((R * np.cos(np.radians(4 * (rho - o))))[ok])); rows = []
for dy, dx in sr.SHIFTS:
    pr = [(i, ix[(k[0] + dy, k[1] + dx)]) for i, k in enumerate(keys) if ok[i] and (k[0] + dy, k[1] + dx) in ix]
    if len(pr) >= 40: i_, j_ = np.array(pr).T; rows.append((float(np.mean(R[i_] * np.cos(np.radians(4 * (rho[i_] - o[j_]))))), dy, dx, len(pr)))
rows.sort(reverse=True); print(f'C1. THE ALIGNMENT OF Q1: {a0:+.4f} with their own churches (sealed: +0.0563); the six shifts that give most:'); assert abs(a0 - 0.0563) < 0.00006
for v, dy, dx, m in rows[:6]: print(f'   churches {abs(dy)} degrees {"north" if dy > 0 else "south"} and {abs(dx)} degrees {"east" if dx > 0 else "west"}: {v:+.4f} over {m} pairs')
big = [(v, dy, dx, m) for v, dy, dx, m in rows if m >= 150]; print(f'   among the {len(big)} shifts that keep 150 pairs or more, {sum(1 for v, _, _, _ in big if v >= a0)} give as much (the largest {max(v for v, _, _, _ in big):+.4f})')
for ring in (3, 4, 5, 6): v = [x[0] for x in rows if max(abs(x[1]), abs(x[2])) == ring]; print(f'   shifts whose longer side is {ring} degrees: {len(v)}; mean {np.mean(v):+.4f}; {sum(1 for x in v if x >= a0)} give as much')
# equal weights: every square's cross counted alike (cos alone)
e0 = float(np.mean(np.cos(np.radians(4 * (rho - o)))[ok])); es = []
for dy, dx in sr.SHIFTS:
    pr = [(i, ix[(k[0] + dy, k[1] + dx)]) for i, k in enumerate(keys) if ok[i] and (k[0] + dy, k[1] + dx) in ix]
    if len(pr) >= 40: i_, j_ = np.array(pr).T; es.append(float(np.mean(np.cos(np.radians(4 * (rho[i_] - o[j_]))))))
print(f'   with every square counted alike (no weight by strength): {e0:+.4f} against {np.mean(es):+.4f} elsewhere; {sum(1 for x in es if x >= e0)} of {len(es)} shifts give as much')
# ---- C2 to C5: church by church, with the roads of its own field
F = collections.defaultdict(lambda: np.zeros((4, 3, 180)))
for f in sorted(glob.glob(D + 'out/roads/*.npz')):
    if 'dev-lux' in f: continue
    z = np.load(f)
    for key, hh in zip(z['keys'].tolist(), z['H']): F[key] += hh
rows = []; seen = set()
for cn in so.COUNTRIES:
    G = {r['id']: r for r in csv.DictReader(open(D + f'out/ground/{cn}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
    for r in csv.DictReader(open(D + f'out/axes/{cn}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r['id'] in seen or not ostat.use(r): continue
        seen.add(r['id']); la, lo = float(r['lat']), float(r['lon']); key = int(math.floor(la * 10)) * 100000 + int(math.floor(lo * 10))
        if key not in F: continue
        hh = F[key][:, 1:].sum((0, 1)); Rf, rf, tf = sr.grain(hh); g = G[r['id']]; rows.append((float(r['az_w']), float(Rf), float(rf), float(tf), math.hypot(float(g['gx']), float(g['gy'])), float(sr.twofold(hh))))
A = np.array(rows); az, Rf, rf, tf, slp, R2 = (A[:, i] for i in range(6)); k = tf >= 20000.0; print(f'\nC2 to C5. CHURCH BY CHURCH: {len(az)} usable outlines with roads in their field; {int(k.sum())} in fields with 20 km of road or more beyond the first ring')
cc = ((az + 45.0) % 90.0) - 45.0; rr = ((az - 90.0 + rf + 45.0) % 90.0) - 45.0          # how far the axis stands from the nearer arm of the compass cross, and of the roads' cross (clockwise)
def tell(name, m):
    print(f'   {name}: {int(m.sum())} churches; mean distance from the compass cross {np.abs(cc[m]).mean():.2f} degrees, from their field\'s road cross {np.abs(rr[m]).mean():.2f} (22.5 for a church lying anyhow); nearer to the roads\' cross: {np.mean(np.abs(rr[m]) < np.abs(cc[m])):.3f}; within 5 degrees of the compass cross {np.mean(np.abs(cc[m]) <= 5):.3f}, of the roads\' {np.mean(np.abs(rr[m]) <= 5):.3f}')
tell('all', k)
for a_, b_ in ((0, 0.05), (0.05, 0.10), (0.10, 0.20), (0.20, 9)): tell(f'fields whose roads\' cross has strength {a_} to {b_}', k & (Rf >= a_) & (Rf < b_))
tell('strength 0.15 or more (C3)', k & (Rf >= 0.15)); tell('strength 0.15 or more, and the roads\' cross 10 degrees or more off the compass', k & (Rf >= 0.15) & (np.abs(rf) >= 10)); tell('the same, and the cross stronger than one direction', k & (Rf >= 0.15) & (np.abs(rf) >= 10) & (Rf > R2))
print('   the slope of a church\'s turning on its field\'s road turning (both folded to the nearer arm; east of north counted the same way):'); tc = -cc          # counter-clockwise, as rho is
def sl(m): x, y = rf[m], tc[m]; return np.cov(x, y, bias=True)[0, 1] / x.var(), int(m.sum())
for name, m in (('all', k), ('strength under 0.05', k & (Rf < 0.05)), ('0.05 to 0.10', k & (Rf >= 0.05) & (Rf < 0.10)), ('0.10 to 0.20', k & (Rf >= 0.10) & (Rf < 0.20)), ('0.20 or more', k & (Rf >= 0.20)), ('churches on level sites (under 2 in 100)', k & (slp < 0.02)), ('on slopes of 5 in 100 or more', k & (slp >= 0.05)), ('roads\' cross within 30 degrees of the compass, strength 0.10 or more', k & (Rf >= 0.10) & (np.abs(rf) <= 30))):
    b, n_ = sl(m); print(f'      {name}: {b:+.3f} ({n_} churches)')
