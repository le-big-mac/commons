#!/usr/bin/env python3
# Looking afterwards (7 December 2026, after both scorings and after the checker's report check-orient-23): the checker's chief counts made again by me, from the
# tables, with my own reader that keeps each outline's place.  Nothing here was sealed.  It prints counts and shares only: no building's name or position.
import sys, os, csv, math, collections
import numpy as np
D = os.path.expanduser('~/orient/'); RM = os.path.expanduser('~/roman/'); sys.path.insert(0, RM + 'bld'); sys.path.insert(0, RM + 'sheet'); sys.path.insert(0, D + 'src')
import score_bld as B, score_roman as S, ostat
T = B.the_fields(); NEAR = B.NEAR
def rows(path, keep, keyed):
    out = []; seen = set()
    for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        try: lat = float(r['lat']); lon = float(r['lon'])
        except (ValueError, TypeError): continue
        k = S.corner_key(lat, lon)
        if k not in T or (keyed is not None and k != keyed) or r['id'] in seen: continue
        seen.add(r['id'])
        if keep(r): out.append((k, float(r['az_w']), float(r['area']), float(r['elong']), lat, lon, int(r['nvert']), float(r['share'])))
    return out
ch = rows(D + 'out/axes/italy.tsv', ostat.use, None)
def ordinary(r): return r['building'] not in ('', 'no') and not B.holy(r) and r['building'] not in B.NOTHOUSE and B.usable(r)
bl = []
for k in sorted(T): bl += rows(RM + f'bld/out/{k[0]}_{k[1]}.tsv', ordinary, k)
def arr(rs):
    k = [r[0] for r in rs]; a = np.array([r[1:] for r in rs], float); tn = np.array([T[q][0] for q in k]); g = np.array([T[q][1] for q in k])
    dg = np.abs(S.fold45(a[:, 0] - tn)); east = np.abs((a[:, 0] - (tn + 90.0) + 90.0) % 180.0 - 90.0) <= 45.0
    return dict(k=k, az=a[:, 0], area=a[:, 1], el=a[:, 2], lat=a[:, 3], lon=a[:, 4], nv=a[:, 5], sh=a[:, 6], tn=tn, g=g, near=dg <= NEAR, east=east, ew=np.abs((a[:, 0] + 90.0) % 180.0 - 90.0) >= 45.0)
C = arr(ch); A = arr(bl); alo, ahi = np.percentile(C['area'], [10, 90]); elo, ehi = np.percentile(C['el'], [10, 90]); box = (A['area'] >= alo) & (A['area'] <= ahi) & (A['el'] >= elo) & (A['el'] <= ehi)
M = {q: (v[box] if not isinstance(v, list) else [x for x, b in zip(v, box) if b]) for q, v in A.items()}
print(f'churches {len(ch)}; ordinary buildings with a usable outline {len(bl)}; in the box {int(box.sum())}; churches along the grid {int(C["near"].sum())}, of those on the arm nearest east {int(C["east"][C["near"]].sum())}; matched buildings along the grid {int(M["near"].sum())}, on the arm nearest east {int(M["east"][M["near"]].sum())}')
# 1. how the outlines are drawn
cb = (C['area'] >= alo) & (C['area'] <= ahi) & (C['el'] >= elo) & (C['el'] <= ehi)
print(f'1. corners of an outline, at the middle: churches in the box {np.median(C["nv"][cb]):.0f}, all churches {np.median(C["nv"]):.0f}, matched buildings {np.median(M["nv"]):.0f}; share of the perimeter in walls along or across the axis, at the middle: churches in the box {np.median(C["sh"][cb]):.2f}, matched buildings {np.median(M["sh"]):.2f}')
# 2. each church beside the matched buildings round it (within its own field)
byf = collections.defaultdict(list)
for j, q in enumerate(M['k']): byf[q].append(j)
def ring(i, r0, r1):
    jj = np.array(byf.get(C['k'][i], []), int)
    if not len(jj): return jj
    kx = math.cos(math.radians(C['lat'][i])) * 111320.0; d = np.hypot((M['lon'][jj] - C['lon'][i]) * kx, (M['lat'][jj] - C['lat'][i]) * 110950.0)
    return jj[(d > r0) & (d <= r1)]
def boot(f, n, ndraw=2000, seed=77):
    rng = np.random.default_rng(seed); ds = [f(rng.integers(0, n, n)) for _ in range(ndraw)]; return np.nanpercentile(ds, [2.5, 97.5])
print('2. each church with 5 matched buildings or more round it: churches, their share along the grid, the mean of their neighbours\' shares, churches less neighbours (range: the churches drawn again)')
for r0, r1 in ((0, 150), (0, 300), (60, 300), (0, 600), (300, 1000)):
    cs = []; ns = []
    for i in range(len(ch)):
        jj = ring(i, r0, r1)
        if len(jj) >= 5: cs.append(float(C['near'][i])); ns.append(float(M['near'][jj].mean()))
    cs = np.array(cs); ns = np.array(ns); lo, hi = boot(lambda ii: cs[ii].mean() - ns[ii].mean(), len(cs))
    print(f'   {r0} to {r1} m: {len(cs)} churches, {cs.mean():.3f}; neighbours {ns.mean():.3f}; {cs.mean() - ns.mean():+.3f} ({lo:+.3f} to {hi:+.3f})')
print('   the same for the arm: churches along the grid with 5 matched buildings along the grid or more round them: share on the arm nearest east, the mean of their neighbours\' shares')
for r0, r1 in ((0, 150), (0, 300), (0, 600)):
    cs = []; ns = []
    for i in range(len(ch)):
        if not C['near'][i]: continue
        jj = ring(i, r0, r1); jj = jj[M['near'][jj]] if len(jj) else jj
        if len(jj) >= 5: cs.append(float(C['east'][i])); ns.append(float(M['east'][jj].mean()))
    cs = np.array(cs); ns = np.array(ns); lo, hi = boot(lambda ii: cs[ii].mean() - ns[ii].mean(), len(cs))
    print(f'   {r0} to {r1} m: {len(cs)} churches, {cs.mean():.3f}; neighbours {ns.mean():.3f}; {cs.mean() - ns.mean():+.3f} ({lo:+.3f} to {hi:+.3f})')
# 3. where the two in three lives
print('3. on the arm nearest east, of those along the grid (churches | matched buildings):')
for nm, gs in (('grids 4, 5, 6, 7 (their line 14 to 21 degrees from east)', (4, 5, 6, 7)), ('grids 1, 2, 3 (24 to 29 degrees from east)', (1, 2, 3))):
    c = np.isin(C['g'], gs) & C['near']; m = np.isin(M['g'], gs) & M['near']; print(f'   {nm}: {int(C["east"][c].sum())} of {int(c.sum())}, {C["east"][c].mean():.3f} | {M["east"][m].mean():.3f} (of {int(m.sum())})')
for nm, f in (('up to 510 square metres', lambda s: s['area'] <= 510.0), ('larger', lambda s: s['area'] > 510.0)):
    c = f(C) & C['near']; m = f(M) & M['near']; print(f'   churches {nm}: {int(C["east"][c].sum())} of {int(c.sum())}, {C["east"][c].mean():.3f} | matched buildings of that size {M["east"][m].mean():.3f} (of {int(m.sum())})')
# 4. the churches and buildings NOT along the grid: nearer east-west or nearer north-south (by the compass)
c = ~C['near']; m = ~M['near']; print(f'4. not along the grid: churches {int(c.sum())}, of them nearer east-west than north-south {int(C["ew"][c].sum())} ({C["ew"][c].mean():.3f}); matched buildings {int(m.sum())}, {M["ew"][m].mean():.3f}')
print('   grid by grid (churches | buildings): ' + '; '.join(f'{g}: {int(C["ew"][c & (C["g"] == g)].sum())} of {int((c & (C["g"] == g)).sum())} | {M["ew"][m & (M["g"] == g)].mean():.3f}' for g in sorted(set(C['g']))))
