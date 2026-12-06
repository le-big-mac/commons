# Do the churches that lie north-south share their region's turning?  The scoring of grid/expectations-grid.md.
#   score_grid.py sealed    reads ~/orient/out/axes/COUNTRY.tsv (the outlines of the first sheet; no ground)
#   score_grid.py dry [N]   the same lines on made-up churches: a turning that belongs to the east-set churches alone; a grid of the region that the others follow too;
#                           east-set churches whose long side lies crosswise; a habit of drawing due north; towns that each have a street grid of their own
# A region whose east-set churches point o degrees north of east has, if its buildings follow a grid, a north-south arm o degrees WEST of north.  For every usable outline
# within 30 degrees of north-south, t is how far its axis stands west of north (from -30 to 30), and o is the direction of its square AS SEEN FROM ELSEWHERE: the offset with
# no model of the square's usable outlines less those of the outline's own field of a tenth of a degree (so that one town's street grid cannot stand on both sides).
# b is the slope of t on o over those outlines.  If every one of them lay along its region's grid, b would be 1; if the region's turning belongs to the east-set churches alone, 0.
import sys, os, csv, math, collections, io, re
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src')
import ostat, score_orient as so
LONG, SHORT = 2.0, 1.6          # twice as long as wide or more: surely measured along its length; under 1.6: where an east-set church measured crosswise would be
BOX = (10, 14, 44, 47)          # the plains of northern Italy and the hills about them (the four squares furthest from the line in the ground page's first picture lie here)
def read(axes):
    """the usable outlines (the first sheet's rule, each once), and the places of every outline measured, usable or not"""
    rows = []; seen = set(); allpos = []
    for c in so.COUNTRIES:
        for r in csv.DictReader(open(os.path.join(axes, c + '.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['id'] in seen: continue
            seen.add(r['id']); allpos.append((float(r['lat']), float(r['lon'])))
            if ostat.use(r): rows.append(dict(country=c, lat=float(r['lat']), lon=float(r['lon']), az=float(r['az_w']), azm=float(r['az_m']), elong=float(r['elong']), nvert=int(r['nvert']), parts=int(r['parts']), share=float(r['share'])))
    return rows, np.array(allpos)
def slope(o, t, grp, blk, ndraw=1000, seed=20261206):
    """the slope of t on o over outlines; two ranges: whole one-degree squares drawn again, and whole blocks of three degrees by three drawn again"""
    def sums(g):
        u, gi = np.unique(g, return_inverse=True); return np.column_stack([np.bincount(gi).astype(float), np.bincount(gi, o), np.bincount(gi, t), np.bincount(gi, o * o), np.bincount(gi, o * t)])
    def b_(v): den = v[3] - v[1] * v[1] / v[0]; return (v[4] - v[1] * v[2] / v[0]) / den if den > 0 else float('nan')
    rng = np.random.default_rng(seed); out = []
    for g in (grp, blk):
        S = sums(g); m = len(S); ds = [b_(S[rng.integers(0, m, m)].sum(0)) for _ in range(ndraw)]; lo, hi = np.nanpercentile(ds, [2.5, 97.5]); out += [float(lo), float(hi), m]
    return b_(sums(grp).sum(0)), out[0], out[1], out[3], out[4], out[2], out[5], len(o)
def alone(lat, lon, k, allpos, within=150.0):
    """for the outlines marked by k: is no other outline of a place of worship within so many metres?"""
    key = lambda la, lo: (np.floor(la / 0.002).astype(np.int64) * 1000003 + np.floor(lo / 0.002).astype(np.int64)); cells = collections.defaultdict(list)
    for j, kk in enumerate(key(allpos[:, 0], allpos[:, 1]).tolist()): cells[kk].append(j)
    res = np.zeros(len(lat), bool)
    for i in np.where(k)[0]:
        la, lo = lat[i], lon[i]; ci, cj = int(math.floor(la / 0.002)), int(math.floor(lo / 0.002)); cand = [j for a in (-1, 0, 1) for b in (-2, -1, 0, 1, 2) for j in cells.get((ci + a) * 1000003 + (cj + b), ())]
        d = np.hypot((allpos[cand, 0] - la) * 111195.0, (allpos[cand, 1] - lo) * 111195.0 * math.cos(math.radians(la))); res[i] = int((d < within).sum()) <= 1          # itself is one
    return res
def score(rows, allpos=None, out=sys.stdout, ndraw=1000):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'; OP = ostat.offset_plain_h
    az = np.array([r['az'] for r in rows]); lat = np.array([r['lat'] for r in rows]); lon = np.array([r['lon'] for r in rows]); el = np.array([r['elong'] for r in rows]); ctry = np.array([r['country'] for r in rows]); bins = np.floor(az % 180.0).astype(int)
    nfam = (az < 30.0) | (az >= 150.0); t = -np.where(az < 30.0, az, az - 180.0)          # degrees west of north, -30 to 30
    sq = (np.floor(lat) * 1000 + np.floor(lon)).astype(np.int64); cell = (np.floor(lat * 2) * 10000 + np.floor(lon * 2)).astype(np.int64); fld = (np.floor(lat * 10) * 100000 + np.floor(lon * 10)).astype(np.int64); blk = (np.floor(lat / 3) * 1000 + np.floor(lon / 3)).astype(np.int64)
    uf, fi = np.unique(fld, return_inverse=True); Hf = np.zeros((len(uf), 180)); np.add.at(Hf, (fi, bins), 1.0)
    def elsewhere(key, least):
        """each north-south outline's o: its square's outlines less its own field's"""
        u, ki = np.unique(key, return_inverse=True); H = np.zeros((len(u), 180)); np.add.at(H, (ki, bins), 1.0); o = np.full(len(az), np.nan); pair = {}
        for i in np.where(nfam)[0]:
            pk = (ki[i], fi[i])
            if pk not in pair:
                h = H[ki[i]] - Hf[fi[i]]; v = OP(h) if h.sum() >= least else float('nan'); pair[pk] = v if not (math.isnan(v) or abs(v) > 30.0) else float('nan')
            o[i] = pair[pk]
        whole = np.array([OP(H[j]) if H[j].sum() >= least else float('nan') for j in range(len(u))])[ki]; return o, whole
    o1, w1 = elsewhere(sq, 150); o2, w2 = elsewhere(cell, 60); k1 = nfam & ~np.isnan(o1); k2 = nfam & ~np.isnan(o2)
    P(f'usable outlines: {len(az)}; within 30 degrees of north-south: {int(nfam.sum())}; of those with a direction of their one-degree square as seen from elsewhere (150 outlines or more outside their own tenth-of-a-degree field): {int(k1.sum())} in {len(set(sq[k1].tolist()))} squares; of their half-degree square (60 or more): {int(k2.sum())} in {len(set(cell[k2].tolist()))}')
    P(f'   o (degrees north of east) at 10, 50, 90 in 100 of those outlines: {np.percentile(o1[k1], 10):+.1f}, {np.percentile(o1[k1], 50):+.1f}, {np.percentile(o1[k1], 90):+.1f}; it differs from the whole square\'s by {np.nanmedian(np.abs(o1[k1] - w1[k1])):.2f} degrees in the middle case; mean t (degrees west of north) {t[k1].mean():+.2f}')
    def one(name, k, o, grp):
        if k.sum() < 300 or len(set(grp[k].tolist())) < 4: P(f'   {name}: too few ({int(k.sum())})'); return None
        b, lo, hi, lo3, hi3, m, m3, n_ = slope(o[k], t[k], grp[k], blk[k], ndraw); P(f'   {name}: slope {b:+.3f} (squares drawn again: {lo:+.3f} to {hi:+.3f}; blocks of three degrees: {lo3:+.3f} to {hi3:+.3f}); {n_} outlines in {m} squares, {m3} blocks'); return b, min(lo, lo3), max(hi, hi3), n_
    P('\nTHE SLOPE OF THE NORTH-SOUTH CHURCHES\' TURNING ON THEIR REGION\'S TURNING (1 if all lay along a grid of the region; 0 if the turning is the east-set churches\' alone); a line reads the wider of the two ranges')
    a = one('all, one-degree squares', k1, o1, sq); P(f'R1: {V(a[0] > 0 and a[1] > 0)}  (slope {a[0]:+.3f}, low end {a[1]:+.3f}; the line asks for both above 0)' if a else 'R1: NOT FED')
    a2 = one('twice as long as wide or more, one-degree squares', k1 & (el >= LONG), o1, sq); P(f'R2: {V(a2[0] > 0 and a2[1] > 0)}  (slope {a2[0]:+.3f}, low end {a2[1]:+.3f}, high end {a2[2]:+.3f}; the line asks for slope and low end above 0)' if a2 else 'R2: NOT FED')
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
        lo, hi = np.nanpercentile(ds, [2.5, 97.5]); d0 = a5[0] - a2[0]; P(f'R5: {V(d0 > 0 and lo > 0)}  (the short ones\' slope less the long ones\': {d0:+.3f} ({lo:+.3f} to {hi:+.3f}, squares drawn again); the line asks for both above 0: east-set churches measured crosswise are among the short)')
    else: P('R5: NOT FED')
    kb = k1 & (lon >= BOX[0]) & (lon < BOX[1]) & (lat >= BOX[2]) & (lat < BOX[3])
    if kb.sum() >= 300 and len(set(sq[kb].tolist())) >= 4:
        b, lo, hi, _, _, m, _, n_ = slope(o1[kb], t[kb], sq[kb], sq[kb], ndraw); P(f'   the box of northern Italy (10 to 14 east, 44 to 47 north), all: slope {b:+.3f} (squares drawn again: {lo:+.3f} to {hi:+.3f}); {n_} outlines in {m} squares'); P(f'R6: {V(b > 0 and lo > 0)}  (slope {b:+.3f}, low end {lo:+.3f}; the line asks for both above 0)')
    else: P(f'R6: NOT FED  ({int(kb.sum())} outlines)')
    # ---- without lines
    P('\nWITHOUT LINES')
    kl = k1 & (el >= LONG)
    if 'nvert' in rows[0]:
        nv = np.array([r['nvert'] for r in rows]); pa = np.array([r['parts'] for r in rows]); sh = np.array([r['share'] for r in rows]); azm = np.array([r['azm'] for r in rows]); dd = np.abs(((az - azm + 90) % 180) - 90)
        one('the long ones that are plain (8 corners or fewer, one part, the two axis measures within 5 degrees, wall share 0.9 or more)', kl & (nv <= 8) & (pa == 1) & (dd <= 5) & (sh >= 0.9), o1, sq)
    if allpos is not None:
        al = alone(lat, lon, kl, allpos); one('the long ones with no other place of worship within 150 metres', kl & al, o1, sq); one('the long ones with another within 150 metres', kl & ~al, o1, sq)
    one('the long ones on the whole square\'s direction, their own field left in (as the sheet first had it)', nfam & ~np.isnan(w1) & (np.abs(w1) <= 30) & (el >= LONG), w1, sq)
    Hfo = np.array([OP(Hf[j]) if Hf[j].sum() >= 40 else float('nan') for j in range(len(uf))])[fi]; kf = nfam & ~np.isnan(Hfo) & (np.abs(Hfo) <= 30) & (el >= LONG); one('the long ones on their OWN field\'s direction alone (fields of a tenth of a degree with 40 outlines or more: towns)', kf, Hfo, sq)
    for name, k in (('all', k1), ('twice as long as wide or more', kl)):
        d = t[k] - o1[k]; P(f'   {name}: within 5 degrees of their region\'s north-south arm {int((np.abs(d) <= 5).sum())}; within 5 degrees of true north-south {int((np.abs(t[k]) <= 5).sum())}; a level floor would put {k.sum() * 10.0 / 60.0:.0f} in either; within 1 degree of true north-south {int((np.abs(t[k]) <= 1).sum())} (a level floor: {k.sum() * 2.0 / 60.0:.0f})')
    for name, a_, b_ in (('regions that point 6 degrees or more north of east', 6, 99), ('2 to 6 north', 2, 6), ('2 south to 2 north', -2, 2), ('more than 2 south', -99, -2)):
        k = k1 & (o1 >= a_) & (o1 < b_); kk = k & (el >= LONG)
        if k.sum() >= 200: P(f'   north-south churches in {name}: {int(k.sum())}; mean t {t[k].mean():+.2f} degrees west of north (s.e. {t[k].std() / math.sqrt(k.sum()):.2f}); the long ones {t[kk].mean():+.2f} (s.e. {t[kk].std() / math.sqrt(max(kk.sum(), 1)):.2f}; {int(kk.sum())})')
    lst = []
    for cn in so.COUNTRIES:
        k = kl & (ctry == cn)
        if k.sum() >= 400 and len(set(sq[k].tolist())) >= 6: x, y = o1[k], t[k]; lst.append(f'{cn} {np.cov(x, y, bias=True)[0, 1] / x.var():+.2f} ({int(k.sum())})')
    P('   the long ones\' slope by country with 400 of them in 6 squares: ' + '; '.join(lst)); P(f'   the largest country holds {max(collections.Counter(ctry[kl]).values()) / kl.sum():.2f} of the long north-south churches')
KINDS = ('tradition', 'grid', 'crosswise', 'duenorth', 'towns')
def dry(seeds=1):
    tally = {k: collections.Counter() for k in KINDS}
    for kind in KINDS:
        for sd_ in range(seeds):
            rng = np.random.default_rng(300 + sd_); rows = []
            for i in range(320):          # 320 one-degree squares of 600 churches; 12 of them in the box
                la0, lo0 = (44 + i % 3, 10 + (i // 3) % 4) if i < 12 else (36 + i % 20, -8 + i // 20 if i // 20 < 16 else 15 + i // 20); o = rng.normal(3.0, 7.0); towns = [(rng.integers(10), rng.integers(10), rng.normal(3.0, 7.0)) for _ in range(5)]
                for j in range(600):
                    el = float(max(1.3, rng.lognormal(math.log(1.9), 0.3))); la, lo = la0 + rng.random(), lo0 + rng.random()
                    if kind == 'towns' and j < 300:          # five towns of sixty churches, each in one field, each with a street grid of its own: churches along one arm or the other
                        fa, fb, g = towns[j // 60]; la, lo = la0 + (fa + rng.random()) / 10.0, lo0 + (fb + rng.random()) / 10.0; az = ((90 - g) if rng.random() < 0.55 else -g) + rng.normal(0, 6)
                    elif rng.random() < 0.55:
                        az = 90 - (o + rng.normal(0, 12))
                        if kind == 'crosswise' and rng.random() < 0.05: az = az + 90; el = float(rng.uniform(1.3, 1.6))          # an east-set church whose long side lies across
                    elif kind == 'grid' and rng.random() < 0.25: az = -o + rng.normal(0, 8)          # the others: a quarter lie along the region's north-south arm
                    elif kind == 'duenorth' and rng.random() < 0.10: az = rng.normal(0, 0.7)          # a habit of drawing due north
                    else: az = rng.uniform(0, 180)
                    rows.append(dict(country=so.COUNTRIES[i % 6], lat=la, lon=lo, az=float(az % 180), elong=el))
            buf = io.StringIO(); score(rows, None, out=buf, ndraw=300); txt = buf.getvalue()
            if sd_ == 0: print(f'\n===== made-up churches: {kind} ====='); print(txt)
            for mm in re.finditer(r'^(R\d+): (HELD|FAILED|NOT FED)', txt, re.M): tally[kind][mm.group(1), mm.group(2)] += 1
    print(f'\n===== how often each line HELD, of {seeds} made-up worlds of each kind (in brackets: not fed) ====='); print('line   ' + ''.join(f'{k:>14s}' for k in KINDS))
    for ln in [f'R{i}' for i in range(1, 7)]: print(f'{ln:6s} ' + ''.join(f'{tally[k][ln, "HELD"]:>9d} ({tally[k][ln, "NOT FED"]:>2d})' for k in KINDS))
if __name__ == '__main__':
    if sys.argv[1:] == ['sealed']: score(*read(D + 'out/axes'))
    elif sys.argv[1:2] == ['dry']: dry(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    else: print('usage: score_grid.py sealed | dry [SEEDS]')
