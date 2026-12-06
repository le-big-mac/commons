# Do the roads share the churches' regional turning?  The scoring of roads/expectations-roads.md.
#   score_roads.py sealed    reads ~/orient/out/axes/COUNTRY.tsv, ~/orient/out/ground/COUNTRY.tsv and ~/orient/out/roads/COUNTRY.npz (made by roads/roads.py)
#   score_roads.py dry [N]   the same lines on made-up squares: roads with grids of their own; a grain of the land that roads and churches share; a grain that only the
#                            streets beside the churches share; grids that all lie near the compass points whatever the churches do
# Kinds of road and rings about the places of worship are those of roads/roads.py (streets, lanes, main roads, tracks; near, between, beyond).
# For a one-degree square: o is the churches' direction (the first sheet's offset with no model, degrees north of east).  Its roads of one kind have so many metres in each
# degree of bearing; their FOURFOLD GRAIN is the cross along whose two arms most length runs: strength R (0 for roads running every way alike, 1 for a perfect grid) and
# turning rho, how far the arm nearest east stands north of east (-45 to 45).  THE ALIGNMENT of a square's roads with its churches is R x cos(4 x (rho - o)): R if the
# roads' cross is the churches' cross, 0 if roads run every way, -R if the two crosses stand 45 degrees apart.
# The yardstick: the same roads paired with the churches of the square 3 to 6 degrees away (every such shift east-west and north-south: 144 of them).  That keeps whatever
# roads and churches share everywhere (both like the compass points) and whatever wide regions share by chance.
import sys, os, csv, math, collections, io, re
import numpy as np
D = os.path.expanduser('~/orient/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'roads')
import ostat, score_orient as so, roads as rd
A4 = 4 * np.radians(np.arange(180) + 0.5); A2 = 2 * np.radians(np.arange(180) + 0.5); SHIFTS = [(dy, dx) for dy in range(-6, 7) for dx in range(-6, 7) if max(abs(dy), abs(dx)) >= 3]
def grain(h):
    """strength and turning (degrees north of east of the arm nearest east) of a histogram of road length by bearing"""
    tot = h.sum(-1); C = (h * np.cos(A4)).sum(-1); S = (h * np.sin(A4)).sum(-1); R = np.hypot(C, S) / np.maximum(tot, 1e-9); a0 = (np.degrees(np.arctan2(S, C)) / 4.0) % 90.0; return R, -(((a0 - 90.0 + 45.0) % 90.0) - 45.0), tot
def twofold(h):
    """the strength of ONE direction in the same histogram (0 to 1): roads along one valley have this; a grid has none"""
    return np.hypot((h * np.cos(A2)).sum(-1), (h * np.sin(A2)).sum(-1)) / np.maximum(h.sum(-1), 1e-9)
def read():
    """one-degree squares: the churches' direction o, the share of church sites that are level, and the roads' histograms [kind (streets, lanes, main, tracks), ring (near, between, beyond), bearing]"""
    bins = collections.defaultdict(lambda: np.zeros(180)); lev = collections.defaultdict(list); seen = set()
    for c in so.COUNTRIES:
        G = {r['id']: r for r in csv.DictReader(open(D + f'out/ground/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
        for r in csv.DictReader(open(D + f'out/axes/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['id'] in seen or not ostat.use(r): continue
            seen.add(r['id']); k = (int(math.floor(float(r['lat']))), int(math.floor(float(r['lon'])))); bins[k][int(float(r['az_w']) % 180)] += 1; g = G[r['id']]; lev[k].append(math.hypot(float(g['gx']), float(g['gy'])) < 0.02)
    roads = collections.defaultdict(lambda: np.zeros((4, 3, 180)))
    for c in so.COUNTRIES:
        z = np.load(D + f'out/roads/{c}.npz')
        for key, h in zip(z['keys'].tolist(), z['H']): roads[rd.square_of(key)] += h
    sq = {}
    for k, h in bins.items():
        if h.sum() >= 150:
            o = ostat.offset_plain_h(h)
            if not math.isnan(o) and abs(o) <= 30 and k in roads: sq[k] = dict(o=o, n=int(h.sum()), level=float(np.mean(lev[k])), roads=roads[k])
    return sq
def score(sq, out=sys.stdout, ndraw=1000):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'; keys = sorted(sq); ix = {k: i for i, k in enumerate(keys)}; o = np.array([sq[k]['o'] for k in keys]); lvl = np.array([sq[k]['level'] for k in keys]); H = np.array([sq[k]['roads'] for k in keys]); m = len(keys)
    blk = np.array([(k[0] // 3) * 1000 + k[1] // 3 for k in keys]); ub, bi = np.unique(blk, return_inverse=True)
    P(f'one-degree squares with 150 church outlines, a direction of their own and roads: {m}; o at 10, 50, 90 in 100: {np.percentile(o, 10):+.1f}, {np.percentile(o, 50):+.1f}, {np.percentile(o, 90):+.1f}')
    SETS = (('lanes and tracks beyond the first ring', H[:, (1, 3)][:, :, 1:].sum((1, 2))), ('streets near a church', H[:, 0, 0]), ('tracks and paths beyond the second ring (700 m at the least)', H[:, 3, 2]), ('lanes and tracks near a church', H[:, (1, 3)][:, :, 0].sum(1)),
            ('streets beyond the first ring', H[:, 0, 1:].sum(1)), ('main roads beyond the first ring', H[:, 2, 1:].sum(1)), ('all roads beyond the first ring', H[:, :, 1:].sum((1, 2))))
    def align(h, sel=None, least_km=200.0):
        """the mean alignment over squares at shift nought, the mean and the range over the 144 shifts, and how many shifts give as much"""
        R, rho, tot = grain(h); ok = tot >= least_km * 1000.0
        if sel is not None: ok = ok & sel
        a0 = float(np.mean((R * np.cos(np.radians(4 * (rho - o))))[ok])); sh = []
        for dy, dx in SHIFTS:
            pr = [(i, ix[(k[0] + dy, k[1] + dx)]) for i, k in enumerate(keys) if ok[i] and (k[0] + dy, k[1] + dx) in ix]
            if len(pr) >= 40: i_, j_ = np.array(pr).T; sh.append(float(np.mean(R[i_] * np.cos(np.radians(4 * (rho[i_] - o[j_]))))))
        sh = np.array(sh) if sh else np.array([float('nan')]); return a0, float(sh.mean()), float(sh.min()), float(sh.max()), int((sh >= a0).sum()), len(sh), int(ok.sum()), R, rho, ok
    def slope(h, sel=None, least_km=200.0):
        """the slope of the roads' turning on the churches', squares weighted by the strength of their grain; range by blocks of three degrees drawn again"""
        R, rho, tot = grain(h); ok = tot >= least_km * 1000.0
        if sel is not None: ok = ok & sel
        w, x, y, b_ = R[ok], o[ok], rho[ok], bi[ok]; S = np.zeros((len(ub), 5)); 
        for j, v in enumerate((w, w * x, w * y, w * x * x, w * x * y)): S[:, j] = np.bincount(b_, v, minlength=len(ub))
        f = lambda v: (v[4] - v[1] * v[2] / v[0]) / (v[3] - v[1] * v[1] / v[0]) if v[0] > 0 and v[3] - v[1] * v[1] / v[0] > 0 else float('nan'); rng = np.random.default_rng(20261206); ds = [f(S[rng.integers(0, len(ub), len(ub))].sum(0)) for _ in range(ndraw)]; lo, hi = np.nanpercentile(ds, [2.5, 97.5]); return f(S.sum(0)), float(lo), float(hi), int(ok.sum())
    def slope_shift(h, least_km=200.0):
        """the same slope at shift nought, and with the churches of squares 3 to 6 degrees away: how many shifts give as large a slope"""
        R, rho, tot = grain(h); ok = tot >= least_km * 1000.0; f = lambda w, x, y: (np.sum(w * x * y) - np.sum(w * x) * np.sum(w * y) / np.sum(w)) / (np.sum(w * x * x) - np.sum(w * x) ** 2 / np.sum(w)); b0 = f(R[ok], o[ok], rho[ok]); sh = []
        for dy, dx in SHIFTS:
            pr = [(i, ix[(k[0] + dy, k[1] + dx)]) for i, k in enumerate(keys) if ok[i] and (k[0] + dy, k[1] + dx) in ix]
            if len(pr) >= 40: i_, j_ = np.array(pr).T; sh.append(f(R[i_], o[j_], rho[i_]))
        sh = np.array(sh); return float(b0), float(sh.mean()), float(sh.min()), float(sh.max()), int((sh >= b0).sum()), len(sh)
    P('\nTHE ALIGNMENT OF A SQUARE\'S ROADS WITH ITS OWN CHURCHES, against the same roads with the churches of squares 3 to 6 degrees away')
    res = {}
    for name, h in SETS:
        a0, mean, lo, hi, nge, ns, nok, R, rho, ok = align(h); res[name] = (a0, mean, nge, ns); R2 = twofold(h); P(f'   {name}: {a0:+.4f} with their own churches; {mean:+.4f} with churches elsewhere ({lo:+.4f} to {hi:+.4f} over {ns} shifts; {nge} shifts give as much); {nok} squares with 200 km or more; fourfold strength at 10, 50, 90 in 100: {np.percentile(R[ok], 10):.3f}, {np.percentile(R[ok], 50):.3f}, {np.percentile(R[ok], 90):.3f}; the strength of one direction (twofold) in the middle case {np.median(R2[ok]):.3f}; the fourfold is the larger in {int((R[ok] > R2[ok]).sum())} squares')
    line = lambda r: r[0] > r[1] and (1 + r[2]) / (1 + r[3]) <= 0.02
    r = res['lanes and tracks beyond the first ring']; P(f'Q1: {V(line(r))}  (lanes and tracks beyond the first ring: {r[0]:+.4f} against {r[1]:+.4f}; {r[2]} of {r[3]} shifts give as much; the line asks for more than elsewhere and at most 1 shift in 50 as large)')
    r = res['tracks and paths beyond the second ring (700 m at the least)']; P(f'   for rule 1 (no line): tracks and paths beyond the second ring: {r[0]:+.4f} against {r[1]:+.4f}; {r[2]} of {r[3]} shifts give as much; agrees: {"yes" if r[0] > r[1] and (1 + r[2]) / (1 + r[3]) <= 0.05 else "no"} (more than elsewhere and at most 1 shift in 20 as large)')
    R4_, _, tot_ = grain(SETS[0][1]); cross = R4_ > twofold(SETS[0][1]); a0, mean, lo, hi, nge, ns, nok, _, _, _ = align(SETS[0][1], cross); P(f'   for rule 1 (no line): Q1 in the {nok} squares where the fourfold is the larger (a cross, not one line): {a0:+.4f} against {mean:+.4f}; {nge} of {ns} shifts give as much; agrees: {"yes" if a0 > mean and (1 + nge) / (1 + ns) <= 0.05 else "no"}')
    r = res['streets near a church']; P(f'Q2: {V(line(r))}  (streets near a church: {r[0]:+.4f} against {r[1]:+.4f}; {r[2]} of {r[3]} shifts give as much; the same asking)')
    b, lo, hi, nok = slope(SETS[0][1]); b0, bm, blo, bhi, bge, bns = slope_shift(SETS[0][1]); P(f'   the slope of the far lanes\' turning on the churches\' (squares weighted by the strength of their grain): {b:+.3f} ({lo:+.3f} to {hi:+.3f}, blocks of three degrees drawn again); with the churches of squares elsewhere {bm:+.3f} ({blo:+.3f} to {bhi:+.3f} over {bns} shifts; {bge} give as much); {nok} squares')
    P(f'Q3: {V(b0 > 0 and (1 + bge) / (1 + bns) <= 0.02)}  (slope {b0:+.3f}; {bge} of {bns} shifts give as much; the line asks for a slope above 0 and at most 1 shift in 50 as large)'); P(f'Q4: {V(b >= 0.3)}  (the same slope {b:+.3f}; the line asks for 0.3 or more)')
    lv = lvl >= 0.5; a0, mean, lo, hi, nge, ns, nok, _, _, _ = align(SETS[0][1], lv); a1, mean1, _, _, nge1, ns1, nok1, _, _, _ = align(SETS[0][1], ~lv)
    if nok >= 40 and ns >= 20: P(f'Q5: {V(a0 > mean and (1 + nge) / (1 + ns) <= 0.05)}  (far lanes in the {nok} squares where half or more of the church sites are level: {a0:+.4f} against {mean:+.4f}; {nge} of {ns} shifts give as much; the line asks for more than elsewhere and at most 1 shift in 20 as large; the other {nok1} squares: {a1:+.4f} against {mean1:+.4f}, {nge1} of {ns1})')
    else: P(f'Q5: NOT FED  ({nok} level squares, {ns} shifts)')
    P('\nWITHOUT LINES')
    for name, h in SETS:
        if (h.sum(-1) >= 200000.0).sum() < 30: P(f'   {name}: too few squares'); continue
        b, lo, hi, nok = slope(h); R, rho, tot = grain(h); ok = tot >= 200000.0; P(f'   {name}: slope of their turning on the churches\' {b:+.3f} ({lo:+.3f} to {hi:+.3f}); the two go together at {np.corrcoef(o[ok], rho[ok])[0, 1]:+.3f} over {int(ok.sum())} squares; turning within 5 degrees of the churches\': {int((np.abs(rho[ok] - o[ok]) <= 5).sum())} squares (if the two were strangers about {np.mean([np.mean(np.abs(rho[ok] - np.roll(o[ok], s_)) <= 5) for s_ in range(20, 60)]) * ok.sum():.0f})')
    R, rho, tot = grain(SETS[0][1]); ok = tot >= 200000.0
    for name, a_, b_ in (('point 6 degrees or more north of east', 6, 99), ('2 to 6 north', 2, 6), ('2 south to 2 north', -2, 2), ('more than 2 south', -99, -2)):
        k = ok & (o >= a_) & (o < b_)
        if k.sum() >= 8: C = (R[k] * np.cos(np.radians(4 * rho[k]))).sum(); S = (R[k] * np.sin(np.radians(4 * rho[k]))).sum(); P(f'   squares whose churches {name}: {int(k.sum())}; their lanes and tracks beyond the first ring, taken together, point {np.degrees(np.arctan2(S, C)) / 4:+.1f} degrees north of east; their streets near churches {np.degrees(np.arctan2((grain(SETS[1][1])[0][k] * np.sin(np.radians(4 * grain(SETS[1][1])[1][k]))).sum(), (grain(SETS[1][1])[0][k] * np.cos(np.radians(4 * grain(SETS[1][1])[1][k]))).sum())) / 4:+.1f}')
KINDS = ('own', 'land', 'settlement', 'compass')
def dry(seeds=1):
    tally = {k: collections.Counter() for k in KINDS}; a = np.radians(np.arange(180) + 0.5)
    def hist(rho, R, km, rng): h = km * 1000.0 / 180.0 * (1 + 2 * R * np.cos(4 * (a - np.radians(90 - rho)))); return np.maximum(h * (1 + rng.normal(0, 0.02, 180)), 0)
    for kind in KINDS:
        for sd_ in range(seeds):
            rng = np.random.default_rng(700 + sd_); sq = {}; region = {}
            for la in range(40, 58):
                for lo in range(-6, 20):
                    rk = (la // 4, lo // 4)
                    if rk not in region: region[rk] = (rng.normal(3.0, 5.0), rng.normal(0.0, 8.0))          # a region's church direction and, apart from it, a region's road grain
                    o = region[rk][0] + rng.normal(0, 5.0); own = region[rk][1] + rng.normal(0, 10.0); H = np.zeros((4, 3, 180))
                    for kd in range(4):
                        for nf in range(3):
                            if kind == 'land': rho = o + rng.normal(0, 6)
                            elif kind == 'settlement': rho = o + rng.normal(0, 6) if nf == 0 else own + rng.normal(0, 5)
                            elif kind == 'compass': rho = rng.normal(0, 4)
                            else: rho = own + rng.normal(0, 5)
                            H[kd, nf] = hist(rho, float(np.clip(rng.normal(0.06, 0.03), 0.01, 0.2)), rng.uniform(500, 5000), rng)
                    sq[(la, lo)] = dict(o=float(np.clip(o, -29, 29)), n=300, level=float(rng.random()), roads=H)
            buf = io.StringIO(); score(sq, out=buf, ndraw=300); txt = buf.getvalue()
            if sd_ == 0: print(f'\n===== made-up squares: {kind} ====='); print(txt)
            for mm in re.finditer(r'^(Q\d+): (HELD|FAILED|NOT FED)', txt, re.M): tally[kind][mm.group(1), mm.group(2)] += 1
    print(f'\n===== how often each line HELD, of {seeds} made-up worlds of each kind (in brackets: not fed) ====='); print('line   ' + ''.join(f'{k:>14s}' for k in KINDS))
    for ln in [f'Q{i}' for i in range(1, 6)]: print(f'{ln:6s} ' + ''.join(f'{tally[k][ln, "HELD"]:>9d} ({tally[k][ln, "NOT FED"]:>2d})' for k in KINDS))
if __name__ == '__main__':
    if sys.argv[1:] == ['sealed']: score(read())
    elif sys.argv[1:2] == ['dry']: dry(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    else: print('usage: score_roads.py sealed | dry [SEEDS]')
