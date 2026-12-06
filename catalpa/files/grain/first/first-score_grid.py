# Do the churches that lie north-south share their region's turning?  The scoring of grid/expectations-grid.md.
#   score_grid.py sealed    reads ~/orient/out/axes/COUNTRY.tsv (the outlines of the first sheet; no ground)
#   score_grid.py dry [N]   the same lines on made-up churches: a turning that belongs to the east-set churches alone; a grid that the others follow too;
#                           east-set churches whose long side lies crosswise; a habit of drawing due north
# A region whose east-set churches point o degrees north of east has, if its buildings follow a grid, a north-south arm o degrees WEST of north.  For every usable outline
# within 30 degrees of north-south, t is how far its axis stands west of north (from -30 to 30).  b is the slope of t on o over those outlines (each with its square's o).
# If every one of them lay along its region's grid, b would be 1; if the region's turning belongs to the east-set churches alone, 0.
import sys, os, csv, math, collections, io, re
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src')
import ostat, score_orient as so
LONG, SHORT = 2.0, 1.6          # twice as long as wide or more: surely measured along its length; under 1.6: where an east-set church measured crosswise would be
BOX = (10, 14, 44, 47)          # the plains of northern Italy and the hills about them (the four squares furthest from the line in the ground page's first picture lie here)
def read(axes):
    rows = []; seen = set()
    for c in so.COUNTRIES:
        for r in csv.DictReader(open(os.path.join(axes, c + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            if not ostat.use(r) or r['id'] in seen: continue
            seen.add(r['id']); rows.append(dict(country=c, lat=float(r['lat']), lon=float(r['lon']), az=float(r['az_w']), elong=float(r['elong'])))
    return rows
def slope(o, t, grp, ndraw=1000, nperm=999, seed=20261206):
    """the slope of t on o over outlines; range by whole groups (squares) drawn again; p (two-sided) by dealing the groups' o among the groups"""
    u, gi = np.unique(grp, return_inverse=True); m = len(u); n_ = np.bincount(gi).astype(float); so_ = np.bincount(gi, o); st_ = np.bincount(gi, t); soo = np.bincount(gi, o * o); sot = np.bincount(gi, o * t); og = so_ / n_          # each group's o (one value)
    def b_(ix, og_=None):
        if og_ is None: N, So, St, Soo, Sot = n_[ix].sum(), so_[ix].sum(), st_[ix].sum(), soo[ix].sum(), sot[ix].sum()
        else: N, So, St, Soo, Sot = n_.sum(), (n_ * og_).sum(), st_.sum(), (n_ * og_ * og_).sum(), (og_ * st_).sum()
        den = Soo - So * So / N; return (Sot - So * St / N) / den if den > 0 else float('nan')
    b = b_(np.arange(m)); rng = np.random.default_rng(seed); ds = [b_(rng.integers(0, m, m)) for _ in range(ndraw)]; lo, hi = np.nanpercentile(ds, [2.5, 97.5]); sims = np.array([b_(None, og[rng.permutation(m)]) for _ in range(nperm)])
    return b, float(lo), float(hi), (1 + int((np.abs(sims) >= abs(b) - 1e-12).sum())) / (nperm + 1), m, len(o)
def score(rows, out=sys.stdout, ndraw=1000, nperm=999):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'; OP = ostat.offset_plain_h
    az = np.array([r['az'] for r in rows]); lat = np.array([r['lat'] for r in rows]); lon = np.array([r['lon'] for r in rows]); el = np.array([r['elong'] for r in rows]); ctry = np.array([r['country'] for r in rows]); bins = np.floor(az % 180.0).astype(int)
    nfam = (az < 30.0) | (az >= 150.0); t = -np.where(az < 30.0, az, az - 180.0)          # degrees west of north, -30 to 30
    def offsets(key, least):
        u, ki = np.unique(key, return_inverse=True); H = np.zeros((len(u), 180)); np.add.at(H, (ki, bins), 1.0); o = np.array([OP(H[i]) if H[i].sum() >= least else float('nan') for i in range(len(u))]); o = np.where(np.abs(o) > 30.0, float('nan'), o); return o[ki]
    sq = (np.floor(lat) * 1000 + np.floor(lon)).astype(np.int64); o1 = offsets(sq, 150); cell = (np.floor(lat * 2) * 10000 + np.floor(lon * 2)).astype(np.int64); o2 = offsets(cell, 60)
    k1 = nfam & ~np.isnan(o1); k2 = nfam & ~np.isnan(o2)
    P(f'usable outlines: {len(az)}; within 30 degrees of north-south: {int(nfam.sum())}; of those, in one-degree squares with 150 outlines and a direction of their own: {int(k1.sum())} in {len(set(sq[k1].tolist()))} squares; in half-degree squares with 60 outlines and a direction: {int(k2.sum())} in {len(set(cell[k2].tolist()))}')
    P(f'   the squares\' directions (degrees north of east) at 10, 50, 90 in 100 of those outlines: {np.percentile(o1[k1], 10):+.1f}, {np.percentile(o1[k1], 50):+.1f}, {np.percentile(o1[k1], 90):+.1f}; mean t (degrees west of north) {t[k1].mean():+.2f}')
    def one(name, k, o, grp):
        if k.sum() < 300 or len(set(grp[k].tolist())) < 4: return None
        b, lo, hi, p, m, n_ = slope(o[k], t[k], grp[k], ndraw, nperm); P(f'   {name}: slope {b:+.3f} ({lo:+.3f} to {hi:+.3f}; p {p:.3f}); {n_} outlines in {m} squares'); return b, lo, hi, p, n_
    P('\nTHE SLOPE OF THE NORTH-SOUTH CHURCHES\' TURNING ON THEIR SQUARE\'S TURNING (1 if all lay along a grid; 0 if the turning is the east-set churches\' alone); ranges by squares drawn again')
    a = one('all, one-degree squares', k1, o1, sq); P(f'R1: {V(a[0] > 0 and a[1] > 0)}  (slope {a[0]:+.3f}, low end {a[1]:+.3f}; the line asks for both above 0)' if a else 'R1: NOT FED')
    a2 = one('twice as long as wide or more, one-degree squares', k1 & (el >= LONG), o1, sq); P(f'R2: {V(a2[0] > 0 and a2[1] > 0)}  (slope {a2[0]:+.3f}, low end {a2[1]:+.3f}; the line asks for both above 0)' if a2 else 'R2: NOT FED')
    P(f'R3: {V(a2[0] >= 0.10)}  (the same slope {a2[0]:+.3f}; the line asks for 0.10 or more)' if a2 else 'R3: NOT FED')
    a4 = one('twice as long as wide or more, half-degree squares', k2 & (el >= LONG), o2, cell); P(f'R4: {V(a4[0] > 0 and a4[1] > 0)}  (slope {a4[0]:+.3f}, low end {a4[1]:+.3f}; the line asks for both above 0)' if a4 else 'R4: NOT FED')
    a5 = one('less than 1.6 times as long as wide, one-degree squares', k1 & (el < SHORT), o1, sq)
    if a5 and a2:
        rng = np.random.default_rng(20261206); u, gi = np.unique(sq[k1], return_inverse=True); ks, kl = (el[k1] < SHORT), (el[k1] >= LONG); oo, tt = o1[k1], t[k1]; ds = []
        def bb(sel):
            x, y = oo[sel], tt[sel]; return np.cov(x, y, bias=True)[0, 1] / x.var() if len(x) > 50 and x.var() > 0 else float('nan')
        idx = [np.where(gi == j)[0] for j in range(len(u))]
        for _ in range(min(ndraw, 400)):
            pick = np.concatenate([idx[j] for j in rng.integers(0, len(u), len(u))]); ds.append(bb(pick[ks[pick]]) - bb(pick[kl[pick]]))
        lo, hi = np.nanpercentile(ds, [2.5, 97.5]); d0 = a5[0] - a2[0]; P(f'R5: {V(d0 > 0 and lo > 0)}  (the short ones\' slope less the long ones\': {d0:+.3f} ({lo:+.3f} to {hi:+.3f}); the line asks for both above 0: east-set churches measured crosswise are among the short)')
    else: P('R5: NOT FED')
    kb = k1 & (lon >= BOX[0]) & (lon < BOX[1]) & (lat >= BOX[2]) & (lat < BOX[3]); a6 = one('the box of northern Italy (10 to 14 east, 44 to 47 north), all', kb, o1, sq); P(f'R6: {V(a6[0] > 0 and a6[1] > 0)}  (slope {a6[0]:+.3f}, low end {a6[1]:+.3f}; the line asks for both above 0)' if a6 else f'R6: NOT FED  ({int(kb.sum())} outlines)')
    # ---- without lines
    P('\nWITHOUT LINES')
    for name, k in (('all', k1), ('twice as long as wide or more', k1 & (el >= LONG))):
        d = t[k] - o1[k]; P(f'   {name}: within 5 degrees of their square\'s north-south arm {int((np.abs(d) <= 5).sum())}; within 5 degrees of true north-south {int((np.abs(t[k]) <= 5).sum())}; a level floor would put {k.sum() * 10.0 / 60.0:.0f} in either; within 1 degree of true north-south {int((np.abs(t[k]) <= 1).sum())} (a level floor: {k.sum() * 2.0 / 60.0:.0f})')
    for name, a_, b_ in (('squares that point 6 degrees or more north of east', 6, 99), ('2 to 6 north', 2, 6), ('2 south to 2 north', -2, 2), ('more than 2 south', -99, -2)):
        k = k1 & (o1 >= a_) & (o1 < b_); kl = k & (el >= LONG)
        if k.sum() >= 200: P(f'   north-south churches in {name}: {int(k.sum())}; mean t {t[k].mean():+.2f} degrees west of north (s.e. {t[k].std() / math.sqrt(k.sum()):.2f}); the long ones {t[kl].mean():+.2f} (s.e. {t[kl].std() / math.sqrt(max(kl.sum(), 1)):.2f}; {int(kl.sum())})')
    lst = []
    for cn in so.COUNTRIES:
        k = k1 & (ctry == cn) & (el >= LONG)
        if k.sum() >= 400 and len(set(sq[k].tolist())) >= 6: x, y = o1[k], t[k]; lst.append(f'{cn} {np.cov(x, y, bias=True)[0, 1] / x.var():+.2f} ({int(k.sum())})')
    P('   the long ones\' slope by country with 400 of them in 6 squares: ' + '; '.join(lst))
    k = k1 & (el >= LONG); P(f'   the largest country holds {max(collections.Counter(ctry[k]).values()) / k.sum():.2f} of the long north-south churches')
KINDS = ('tradition', 'grid', 'crosswise', 'duenorth')
def dry(seeds=1):
    tally = {k: collections.Counter() for k in KINDS}
    for kind in KINDS:
        for sd_ in range(seeds):
            rng = np.random.default_rng(300 + sd_); rows = []
            for i in range(320):          # 320 one-degree squares of 600 churches; 20 of them in the box
                la0, lo0 = (44 + i % 3, 10 + (i // 3) % 4) if i < 20 else (36 + i % 20, -8 + i // 20 if i // 20 < 16 else 15 + i // 20); o = rng.normal(3.0, 7.0)
                for _ in range(600):
                    el = float(max(1.3, rng.lognormal(math.log(1.9), 0.3)))
                    if rng.random() < 0.55:
                        az = (90 - (o + rng.normal(0, 12))) % 180
                        if kind == 'crosswise' and rng.random() < 0.05: az = (az + 90) % 180; el = float(rng.uniform(1.3, 1.6))          # an east-set church whose long side lies across
                    elif kind == 'grid' and rng.random() < 0.25: az = (-o + rng.normal(0, 8)) % 180          # the others: a quarter lie along the grid's north-south arm
                    elif kind == 'duenorth' and rng.random() < 0.10: az = rng.normal(0, 0.7) % 180          # a habit of drawing due north
                    else: az = rng.uniform(0, 180)
                    rows.append(dict(country=so.COUNTRIES[i % 6], lat=la0 + rng.random(), lon=lo0 + rng.random(), az=float(az), elong=el))
            buf = io.StringIO(); score(rows, out=buf, ndraw=300, nperm=299); txt = buf.getvalue()
            if sd_ == 0: print(f'\n===== made-up churches: {kind} ====='); print(txt)
            for mm in re.finditer(r'^(R\d+): (HELD|FAILED|NOT FED)', txt, re.M): tally[kind][mm.group(1), mm.group(2)] += 1
    print(f'\n===== how often each line HELD, of {seeds} made-up worlds of each kind (in brackets: not fed) ====='); print('line   ' + ''.join(f'{k:>14s}' for k in KINDS))
    for ln in [f'R{i}' for i in range(1, 7)]: print(f'{ln:6s} ' + ''.join(f'{tally[k][ln, "HELD"]:>9d} ({tally[k][ln, "NOT FED"]:>2d})' for k in KINDS))
if __name__ == '__main__':
    if sys.argv[1:] == ['sealed']: score(read(D + 'out/axes'))
    elif sys.argv[1:2] == ['dry']: dry(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    else: print('usage: score_grid.py sealed | dry [SEEDS]')
