# Were the churches built before 1500 already turned as today's roads are?  The scoring of old/expectations-old.md.
#   score_old.py sealed    reads ~/orient/out/axes/COUNTRY.tsv (outlines and years) and ~/orient/out/roads/COUNTRY.npz (the roads' reductions of the fifth sheet)
#   score_old.py dry [N]   the same lines on made-up churches: old and later churches both lie along the roads; only the later ones do; neither does
# For every usable outline within 45 degrees of east: d, how far it points north of east.  For its one-degree square: rho, the turning of the cross of the lanes and tracks
# beyond the first ring about the churches (the roads of the fifth sheet's Q1), and R, that cross's strength.  b is the slope of d on rho over the churches of a group
# (each church weighted by its square's R): how many degrees a church is turned for each degree of its square's roads.
import sys, os, csv, math, collections, io, re
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'roads'); sys.path.insert(0, D + 'dates')
import ostat, score_orient as so, score_roads as sr, roads as rd
from year import year
def read():
    roadsq = collections.defaultdict(lambda: np.zeros((4, 3, 180)))
    for c in so.COUNTRIES:
        z = np.load(D + f'out/roads/{c}.npz')
        for key, h in zip(z['keys'].tolist(), z['H']): roadsq[rd.square_of(key)] += h
    G = {}
    for k, H in roadsq.items():
        R, rho, tot = sr.grain(H[(1, 3), 1:].sum((0, 1)))
        if tot >= 200000.0: G[k] = (float(R), float(rho))
    rows = []; seen = set(); makeup = collections.defaultdict(lambda: [0, 0, 0, 0])          # by date group, over ALL usable outlines: how many, within 45 and within 10 degrees of east, within 30 of north-south
    for c in so.COUNTRIES:
        for r in csv.DictReader(open(D + f'out/axes/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['id'] in seen or not ostat.use(r): continue
            seen.add(r['id']); az = float(r['az_w']); k = (int(math.floor(float(r['lat']))), int(math.floor(float(r['lon'])))); y = year(r['start_date']); y = y if y is not None else 9999
            mk = makeup['built to 1499' if y <= 1499 else 'built 1500 to 1799' if y <= 1799 else 'built 1800 or later' if y < 9999 else 'no date']; mk[0] += 1; mk[1] += abs(90.0 - az) <= 45.0; mk[2] += abs(90.0 - az) <= 10.0; mk[3] += (az < 30.0) or (az >= 150.0)
            if abs(90.0 - az) <= 45.0 and k in G: rows.append(dict(country=c, sq=k, d=90.0 - az, year=y, R=G[k][0], rho=G[k][1], plain=bool(re.fullmatch(r'\d{3,4}', (r['start_date'] or '').strip()))))
    return rows, G, dict(makeup)
SHIFTS = sr.SHIFTS
def score(rows, G, makeup=None, out=sys.stdout, ndraw=1000):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'
    d = np.array([r['d'] for r in rows]); rho = np.array([r['rho'] for r in rows]); w = np.array([r['R'] for r in rows]); yr = np.array([r['year'] for r in rows]); ctry = np.array([r['country'] for r in rows]); sq = [r['sq'] for r in rows]
    blk = np.array([(k[0] // 3) * 1000 + k[1] // 3 for k in sq])
    f = lambda w_, x, y: (np.sum(w_ * x * y) - np.sum(w_ * x) * np.sum(w_ * y) / np.sum(w_)) / (np.sum(w_ * x * x) - np.sum(w_ * x) ** 2 / np.sum(w_))
    def slope(m, seed=20261206):
        """the slope over the churches marked by m, its range by blocks of three degrees drawn again, and at how many shifts the churches' own squares' roads beat a partner's (like with like)"""
        b = f(w[m], rho[m], d[m]); ub, bi = np.unique(blk[m], return_inverse=True); S = np.zeros((len(ub), 5))
        for j, v in enumerate((w[m], w[m] * rho[m], w[m] * d[m], w[m] * rho[m] * rho[m], w[m] * rho[m] * d[m])): S[:, j] = np.bincount(bi, v, minlength=len(ub))
        g = lambda v: (v[4] - v[1] * v[2] / v[0]) / (v[3] - v[1] * v[1] / v[0]) if v[0] > 0 and v[3] - v[1] * v[1] / v[0] > 0 else float('nan'); rng = np.random.default_rng(seed); ds = [g(S[rng.integers(0, len(ub), len(ub))].sum(0)) for _ in range(ndraw)]; lo, hi = np.nanpercentile(ds, [2.5, 97.5])
        idx = np.where(m)[0]; wins = n_sh = 0; part = []; agg = collections.defaultdict(lambda: [0.0, 0.0])          # per square: how many churches of the group, and the sum of their d
        for i in idx: a_ = agg[sq[i]]; a_[0] += 1.0; a_[1] += d[i]
        def bsq(pairs):          # the slope from squares: (weight, rho, n, sum of d); a church's weight and rho are its square's, or the partner square's
            W, X, N, Y = (np.array(v) for v in zip(*pairs)); sw = (W * N).sum(); return ((W * X * Y).sum() - (W * X * N).sum() * (W * Y).sum() / sw) / ((W * X * X * N).sum() - (W * X * N).sum() ** 2 / sw)
        for dy, dx in SHIFTS:
            ks = [k for k in agg if (k[0] + dy, k[1] + dx) in G]
            if sum(agg[k][0] for k in ks) >= 300 and len(ks) >= 15:
                bp = bsq([(G[(k[0] + dy, k[1] + dx)][0], G[(k[0] + dy, k[1] + dx)][1], agg[k][0], agg[k][1]) for k in ks]); part.append(bp); n_sh += 1; wins += bsq([(G[k][0], G[k][1], agg[k][0], agg[k][1]) for k in ks]) > bp
        return float(b), float(lo), float(hi), int(wins), int(n_sh), int(m.sum()), len({sq[i] for i in idx}), float(np.std(part)) if part else float('nan')          # the last: the spread of the slopes on partner squares' roads
    P(f'usable outlines within 45 degrees of east, in one-degree squares with 200 km of lanes and tracks beyond the first ring: {len(d)}; dated to 1499 or before: {int((yr <= 1499).sum())}; dated 1800 or later: {int(((yr >= 1800) & (yr < 9999)).sum())}; no date: {int((yr == 9999).sum())}')
    P('\nTHE SLOPE OF A CHURCH\'S DIRECTION ON THE TURNING OF ITS SQUARE\'S ROADS (range by blocks of three degrees drawn again; "wins": shifts of 3 to 6 degrees at which the church\'s own square\'s roads give a larger slope than the partner square\'s, like with like)')
    res = {}; near = np.abs(rho) <= 30.0; plain = np.array([r.get('plain', True) for r in rows])
    if makeup:
        for name in ('built to 1499', 'built 1500 to 1799', 'built 1800 or later', 'no date'): mk = makeup[name]; P(f'   the makeup of the usable outlines {name} ({mk[0]}), by direction alone: within 45 degrees of east {mk[1] / mk[0]:.3f}; within 10 degrees of east {mk[2] / mk[0]:.3f}; within 30 degrees of north-south {mk[3] / mk[0]:.3f}')
        P('      (a group\'s slope is watered down by its churches that lie anyhow, which average due east inside the window: the later groups have more of them)')
    for name, m in (('all', np.ones(len(d), bool)), ('built to 1499', yr <= 1499), ('built 1500 to 1799', (yr >= 1500) & (yr <= 1799)), ('built 1800 or later', (yr >= 1800) & (yr < 9999)), ('no date', yr == 9999), ('built to 1499, France', (yr <= 1499) & (ctry == 'france')), ('built to 1499, outside France', (yr <= 1499) & (ctry != 'france')), ('built to 1299', yr <= 1299),
                    ('all, squares whose roads\' cross stands within 30 degrees of the compass', near), ('built to 1499, such squares', (yr <= 1499) & near), ('built 1800 or later, such squares', (yr >= 1800) & (yr < 9999) & near), ('built to 1499, the year given as one plain number', (yr <= 1499) & plain)):
        if m.sum() < 400: P(f'   {name}: too few ({int(m.sum())})'); continue
        res[name] = slope(m); b, lo, hi, wins, n_sh, n_, nsq, spr = res[name]; P(f'   {name}: slope {b:+.3f} ({lo:+.3f} to {hi:+.3f}); wins at {wins} of {n_sh} shifts; the slopes on partner squares\' roads spread {spr:.3f}; {n_} churches in {nsq} squares')
    a = res.get('built to 1499'); al = res['all']
    P(f'O1: {V(a[0] > 0 and a[1] > 0 and a[4] >= 20 and a[3] >= 0.95 * a[4])}  (built to 1499: slope {a[0]:+.3f}, low end {a[1]:+.3f}, wins at {a[3]} of {a[4]} shifts; the line asks for slope and low end above 0 and 19 shifts in 20 won; fed if 20 shifts)' if a and a[4] >= 20 else 'O1: NOT FED')
    P(f'O2: {V(a[0] > 0 and a[0] >= 0.5 * al[0])}  (the old ones\' slope {a[0]:+.3f} against {al[0]:+.3f} for all; the line asks for more than 0 and half as much or more)' if a else 'O2: NOT FED')
    n = res.get('built 1800 or later')
    if a and n:
        mo, mn = yr <= 1499, (yr >= 1800) & (yr < 9999); ub, bi = np.unique(blk, return_inverse=True); rng = np.random.default_rng(20261206); idxb = [np.where(bi == j)[0] for j in range(len(ub))]; ds = []
        for _ in range(min(ndraw, 400)):
            pick = np.concatenate([idxb[j] for j in rng.integers(0, len(ub), len(ub))]); po, pn = pick[mo[pick]], pick[mn[pick]]
            if len(po) > 200 and len(pn) > 200: ds.append(f(w[pn], rho[pn], d[pn]) - f(w[po], rho[po], d[po]))
        lo, hi = np.nanpercentile(ds, [2.5, 97.5]); P(f'O3: {V(n[0] - a[0] > 0 and lo > 0 and n[0] - a[0] >= 2 * a[7])}  (churches built 1800 or later less those built to 1499: {n[0] - a[0]:+.3f} ({lo:+.3f} to {hi:+.3f}); twice the spread of the old ones\' partner slopes is {2 * a[7]:.3f}; the line asks for a difference above 0, its low end above 0, and at least twice that spread: a larger part of the later churches\' directions goes with the roads)')
    else: P('O3: NOT FED')
    fr = res.get('built to 1499, France'); P(f'O4: {V(fr[0] > 0 and fr[1] > 0 and fr[3] >= 0.95 * fr[4])}  (built to 1499, France alone: slope {fr[0]:+.3f}, low end {fr[1]:+.3f}, wins at {fr[3]} of {fr[4]} shifts; the line asks for slope and low end above 0 and 19 shifts in 20 won; fed if 20 shifts)' if fr and fr[4] >= 20 else 'O4: NOT FED')
    nr = res.get('built to 1499, such squares'); P(f'   for rule 1 (no line): the old ones in squares whose cross stands within 30 degrees of the compass: slope {nr[0]:+.3f}, wins at {nr[3]} of {nr[4]} shifts; agrees: {"yes" if nr[0] > 0 and nr[4] >= 20 and nr[3] >= 0.95 * nr[4] else "no"}' if nr else '   for rule 1 (no line): too few old churches in such squares')
    if a: P(f'   for rule 2 (no line): the old ones\' slope plus twice the spread of their partner slopes: {a[0] + 2 * a[7]:+.3f}; half the slope of all churches: {0.5 * al[0]:+.3f}')
KINDS = ('both', 'lateronly', 'neither')
def dry(seeds=1):
    tally = {k: collections.Counter() for k in KINDS}
    for kind in KINDS:
        for sd_ in range(seeds):
            rng = np.random.default_rng(900 + sd_); G = {}; rows = []; region = {}
            for la in range(40, 58):
                for lo in range(-6, 20):
                    rk = (la // 4, lo // 4)
                    if rk not in region: region[rk] = rng.normal(0.0, 10.0)
                    rho = float(np.clip(region[rk] + rng.normal(0, 8.0), -44, 44)); G[(la, lo)] = (float(np.clip(rng.normal(0.07, 0.04), 0.01, 0.3)), rho)
                    for j in range(120):
                        y = 1300 if j < 12 else 1850 if j < 30 else 9999; follows = (kind == 'both') or (kind == 'lateronly' and y != 1300)
                        dd = (rho if follows and rng.random() < 0.3 else 3.0) + rng.normal(0, 12) if rng.random() < 0.7 else rng.uniform(-45, 45)
                        if abs(dd) <= 45: rows.append(dict(country='france' if lo < 6 else 'germany', sq=(la, lo), d=float(dd), year=y, R=G[(la, lo)][0], rho=rho))
            buf = io.StringIO(); score(rows, G, None, out=buf, ndraw=300); txt = buf.getvalue()
            if sd_ == 0: print(f'\n===== made-up churches: {kind} ====='); print(txt)
            for mm in re.finditer(r'^(O\d+): (HELD|FAILED|NOT FED)', txt, re.M): tally[kind][mm.group(1), mm.group(2)] += 1
    print(f'\n===== how often each line HELD, of {seeds} made-up worlds of each kind (in brackets: not fed) ====='); print('line   ' + ''.join(f'{k:>14s}' for k in KINDS))
    for ln in [f'O{i}' for i in range(1, 5)]: print(f'{ln:6s} ' + ''.join(f'{tally[k][ln, "HELD"]:>9d} ({tally[k][ln, "NOT FED"]:>2d})' for k in KINDS))
if __name__ == '__main__':
    if sys.argv[1:] == ['sealed']: score(*read())
    elif sys.argv[1:2] == ['dry']: dry(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    else: print('usage: score_old.py sealed | dry [SEEDS]')
