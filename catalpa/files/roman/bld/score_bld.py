#!/usr/bin/env python3
# The ordinary buildings of the Roman fields: a ninth sheet of the churches (7 December 2026).
#   score_bld.py boxes        prints the 21 fields' boxes, one a line: key west south east north (what the fetch script cuts)
#   score_bld.py sealed       reads the churches (~/orient/out/axes/italy.tsv, in hand since 5 December) and ~/roman/bld/out/LAT_LON.tsv
#                             (axis.py's table of every building outline of each field) and scores B1 to B6
#   score_bld.py dry [N]      the same reckoning on N made-up sets of buildings in each of four made-up worlds, with the real churches
# The fields, their grids' bearings and the churches are the Roman sheet's own (score_roman.py, sealed 6 December); the outline rule is the churches' own (ostat.py).
import sys, os, csv, math, collections, io
import numpy as np
D = os.path.expanduser('~/orient/'); RM = os.path.expanduser('~/roman/'); sys.path.insert(0, RM + 'sheet'); sys.path.insert(0, D + 'src')
import score_roman as S, ostat
NEAR = S.NEAR; OFF = S.OFF; SEED = 20261207; NDRAW = 2000; PLO, PHI = 10, 90; BAND = (0.45, 0.55); WIDE = (0.40, 0.60); CLOSE = 0.10; THIRDS = (320.0, 510.0); MINROWS = 200; MINW = 10
RELIG = set(ostat.KIND) | {'religious', 'monastery', 'convent', 'presbytery', 'bell_tower', 'campanile', 'shrine', 'wayside_shrine', 'temple', 'mosque', 'synagogue', 'baptistery'}
NOTHOUSE = {'greenhouse', 'roof', 'garages', 'garage', 'carport', 'shed', 'hangar', 'construction', 'ruins'}          # left out of "ordinary": not buildings a builder sets on the land as a house or a barn is
HOLYNAME = ('chiesa', 'oratorio', 'cappella', 'pieve', 'santuario', 'abbazia', 'convento', 'duomo', 'basilica', 'monastero')          # a name that begins so: a church the tags do not own up to
fold45 = S.fold45
def the_fields():
    """the Roman fields whose grid is turned OFF degrees or more: key -> (grid bearing, grid number)"""
    F = S.fields(S.HOME); G = S.groups(F)
    return {k: (v['tn'], G[k]) for k, v in F.items() if v['flag'] and abs(v['tn']) >= OFF}
def church_rows(T):
    out = []; seen = set()
    for r in csv.DictReader(open(D + 'out/axes/italy.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r['id'] in seen or not ostat.use(r): continue
        seen.add(r['id']); k = S.corner_key(float(r['lat']), float(r['lon']))
        if k in T: out.append((k, float(r['az_w']), float(r['area']), float(r['elong']), 'church'))
    return out
def holy(r):
    return (r['building'] in RELIG or r['amenity'] in ('place_of_worship', 'monastery') or bool(r['religion']) or bool(r['denomination']) or bool(r['place_of_worship'])
            or r['historic'] in ('church', 'chapel', 'monastery') or r['name'].strip().lower().startswith(HOLYNAME))
def usable(r): return float(r['area']) >= ostat.AREA and float(r['elong']) >= ostat.ELONG and float(r['share']) >= ostat.SHARE
def building_rows(T, folder):
    """every ordinary building with a usable outline, once, in the field its centre lies in; and the counts of what was passed over.  Returns (rows, counts, usable ordinary buildings by field)"""
    out = []; seen = set(); n = collections.Counter(); perfield = collections.Counter(); nrows = {}
    for k in sorted(T):
        p = folder + f'{k[0]}_{k[1]}.tsv'
        if not os.path.exists(p): n['fields with no table'] += 1; nrows[k] = -1; continue
        nrows[k] = 0
        for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            n['rows read'] += 1; nrows[k] += 1
            try: kk = S.corner_key(float(r['lat']), float(r['lon']))
            except (ValueError, TypeError): n['rows that could not be read'] += 1; continue
            if kk != k: n['outlines whose centre lies outside the field of their table'] += 1; continue
            if r['id'] in seen: n['outlines met twice'] += 1; continue
            seen.add(r['id'])
            if r['building'] in ('', 'no'): n['areas that are not buildings'] += 1; continue
            if holy(r):
                n['churches and other religious houses' if (r['building'] in RELIG or r['amenity'] in ('place_of_worship', 'monastery') or r['religion'] or r['denomination'] or r['place_of_worship']) else 'buildings left out for a holy name or a historic tag of church, chapel or monastery'] += 1; continue
            if r['building'] in NOTHOUSE: n['greenhouses, roofs, garages, sheds, hangars, building sites and ruins, left out'] += 1; continue
            if not usable(r): n['ordinary buildings that fail the outline rule'] += 1; continue
            n['ordinary buildings with a usable outline'] += 1; perfield[k] += 1; out.append((k, float(r['az_w']), float(r['area']), float(r['elong']), r['building']))
    return out, n, perfield, nrows
class Set:
    """a set of outlines in the fields: its distances from the grid and the compass, and which arm each lies along"""
    def __init__(self, rows, T):
        self.k = [r[0] for r in rows]; self.az = np.array([r[1] for r in rows], float); self.area = np.array([r[2] for r in rows], float); self.el = np.array([r[3] for r in rows], float); self.tag = [r[4] for r in rows]
        self.tn = np.array([T[q][0] for q in self.k], float); self.g = np.array([T[q][1] for q in self.k], int)
        self.dg = np.abs(fold45(self.az - self.tn)); self.dc = np.abs(fold45(self.az)); self.near = self.dg <= NEAR
        self.east = np.abs((self.az - (self.tn + 90.0) + 90.0) % 180.0 - 90.0) <= 45.0
        self.index()
    def index(self):
        self.byf = collections.defaultdict(list); self.byg = collections.defaultdict(list)
        for i, q in enumerate(self.k): self.byf[q].append(i); self.byg[int(self.g[i])].append(i)
    def sub(self, mask):
        o = Set.__new__(Set); m = np.flatnonzero(mask)
        o.k = [self.k[i] for i in m]; o.tag = [self.tag[i] for i in m]
        for a in ('az', 'area', 'el', 'tn', 'g', 'dg', 'dc', 'near', 'east'): setattr(o, a, getattr(self, a)[m])
        o.index(); return o
    def __len__(self): return len(self.k)
def share_near(s, ii): return float(s.near[ii].mean()) if len(ii) else float('nan')
def share_east(s, ii):
    jj = [i for i in ii if s.near[i]]; return float(s.east[jj].mean()) if len(jj) else float('nan')
def gminusc(s, ii): return float(s.dg[ii].mean() - s.dc[ii].mean()) if len(ii) else float('nan')
def less(x, y): return None if (math.isnan(x) or math.isnan(y)) else x - y
def ranges(stat, C, B, ndraw=NDRAW):
    """stat(church indices, building indices) -> a number; its range when the fields are drawn again and when the grids are (the same draw for churches and buildings).
    Returns the lowest of the two low ends, the highest of the two high ends, and the two ranges."""
    def draw(units, cby, bby, seed):
        rng = np.random.default_rng(seed); u = sorted(units); ds = []
        for _ in range(ndraw):
            pick = [u[i] for i in rng.integers(0, len(u), len(u))]; v = stat([i for q in pick for i in cby.get(q, [])], [i for q in pick for i in bby.get(q, [])])
            if v is not None and not math.isnan(v): ds.append(v)
        return (float('nan'), float('nan')) if len(ds) < ndraw // 2 else tuple(float(x) for x in np.percentile(ds, [2.5, 97.5]))
    a = draw(set(C.byf) | set(B.byf), C.byf, B.byf, SEED); b = draw(set(C.byg) | set(B.byg), C.byg, B.byg, SEED + 1)
    return min(a[0], b[0]), max(a[1], b[1]), a, b
def weighted(C, M, T, kind, ndraw=NDRAW):
    """the churches' share less the buildings' share WEIGHTED TO THE CHURCHES' FIELDS: each field's share among its matched buildings, averaged with the number of that field's churches as weights.
    kind 'near': the share along the grid (weights: all the field's churches); kind 'east': of those along the grid, the share along the arm nearest east (weights: the field's churches along the grid).
    A field with fewer than MINW such buildings is left out of both sides.  Returns (churches' share over the fields kept, buildings' weighted share, difference, low, high, fields kept, fields left out)."""
    n = []; x = []; sb = []; gg = []; left = 0
    for q in sorted(T):
        ci = C.byf.get(q, []); bi = M.byf.get(q, [])
        if kind == 'east': ci = [i for i in ci if C.near[i]]; bi = [j for j in bi if M.near[j]]
        if not len(ci): continue
        if len(bi) < MINW: left += 1; continue
        n.append(len(ci)); x.append(float((C.near if kind == 'near' else C.east)[ci].sum())); sb.append(float((M.near if kind == 'near' else M.east)[bi].mean())); gg.append(T[q][1])
    if not n: return (float('nan'),) * 5 + (0, left)
    n = np.array(n, float); x = np.array(x); sb = np.array(sb); gg = np.array(gg); d = lambda w: float(((x - n * sb) * w).sum() / (n * w).sum()) if (n * w).sum() > 0 else float('nan')
    rng = np.random.default_rng(SEED + 2); ds = [d(np.bincount(rng.integers(0, len(n), len(n)), minlength=len(n))) for _ in range(ndraw)]; a = np.nanpercentile(ds, [2.5, 97.5]); ug = sorted(set(gg)); ds = []
    for _ in range(ndraw):
        w = np.zeros(len(n))
        for g in rng.integers(0, len(ug), len(ug)): w += (gg == ug[g])
        ds.append(d(w))
    b = np.nanpercentile(ds, [2.5, 97.5]); one = np.ones(len(n))
    return float(x.sum() / n.sum()), float((n * sb).sum() / n.sum()), d(one), float(min(a[0], b[0])), float(max(a[1], b[1])), len(n), left
def score(T, crows, brows, counts, perfield=None, nrows=None, out=sys.stdout, ndraw=NDRAW):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'
    C = Set(crows, T); A = Set(brows, T); grids = sorted(set(v[1] for v in T.values()))
    P(f'the fields: {len(T)} in {len(grids)} grids; churches with a usable outline in them: {len(C)}; within {NEAR:.0f} degrees of an arm of their grid {int(C.near.sum())} ({C.near.mean():.3f}), of these along the arm nearest east {int(C.east[C.near].sum())} ({C.east[C.near].mean():.3f})')
    for kx, vx in sorted(counts.items()): P(f'   building tables: {kx}: {vx}')
    if nrows is not None:
        bad = [k for k in sorted(T) if nrows.get(k, -1) < MINROWS or not perfield.get(k, 0)]
        P('   outlines in each field\'s table (ordinary buildings with a usable outline): ' + ' '.join(f'{k[0] / 10:.1f}/{k[1] / 10:.1f}:{nrows.get(k, -1)}({perfield.get(k, 0)})' for k in sorted(T)))
        if bad: P(f'NOTHING IS SCORED: {len(bad)} of the {len(T)} fields have no table, a table of fewer than {MINROWS} outlines, or no ordinary building: ' + ' '.join(f'{k[0] / 10:.1f}/{k[1] / 10:.1f}' for k in bad)); return
    alo, ahi = np.percentile(C.area, [PLO, PHI]); elo, ehi = np.percentile(C.el, [PLO, PHI])
    P(f'the churches\' size and shape, {PLO}th to {PHI}th in a hundred (the box): area {alo:.0f} to {ahi:.0f} square metres, elongation {elo:.2f} to {ehi:.2f}; half-way: {np.median(C.area):.0f} square metres, {np.median(C.el):.2f}')
    box = lambda s: (s.area >= alo) & (s.area <= ahi) & (s.el >= elo) & (s.el <= ehi); CB = C.sub(box(C))
    P(f'the churches inside the box (the lines are about ALL the churches; these are printed beside): {len(CB)}; along the grid {int(CB.near.sum())} ({CB.near.mean():.3f}); of those along the arm nearest east {int(CB.east[CB.near].sum())} ({CB.east[CB.near].mean():.3f})')
    M = A.sub(box(A)); P(f'ordinary buildings with a usable outline: {len(A)}; inside the box (the matched set, which the lines are about): {len(M)}, in {len(M.byf)} fields of {len(M.byg)} grids')
    if len(M) < 300 or len(M.byg) < 4 or int(M.near.sum()) < 100:
        for b in 'B1 B2 B3 B4 B5 B6'.split(): P(f'{b}: NOT FED  ({len(M)} matched buildings in {len(M.byg)} grids, {int(M.near.sum())} of them within {NEAR:.0f} degrees of an arm; the lines ask for 300, 4 and 100)')
        return
    allc = list(range(len(C))); allm = list(range(len(M)))
    # B1: the matched buildings lie nearer the grid than the compass
    v1 = gminusc(M, allm); lo1, hi1, a1, b1 = ranges(lambda ci, bi: gminusc(M, bi), C, M, ndraw)
    P(f'B1: {V(v1 < 0 and hi1 < 0)}  (matched buildings: mean distance from the nearer arm of the grid {M.dg.mean():.2f} degrees, from the nearer compass point {M.dc.mean():.2f}; grid less compass {v1:+.2f}, range {lo1:+.2f} to {hi1:+.2f}: fields drawn again {a1[0]:+.2f} to {a1[1]:+.2f}, grids drawn again {b1[0]:+.2f} to {b1[1]:+.2f}; the line asks for less than 0 and a high end below 0.  The churches: {C.dg.mean():.2f} and {C.dc.mean():.2f})')
    # B2, B3: along the grid, buildings against churches
    sc = share_near(C, allc); sm = share_near(M, allm); d = sc - sm; lo2, hi2, a2, b2 = ranges(lambda ci, bi: less(share_near(C, ci), share_near(M, bi)), C, M, ndraw)
    P(f'B2: {V(sm >= sc)}  (within {NEAR:.0f} degrees of an arm of the grid: matched buildings {int(M.near.sum())} of {len(M)}, {sm:.4f}; churches {int(C.near.sum())} of {len(C)}, {sc:.4f}; churches less buildings {d:+.3f}, range {lo2:+.3f} to {hi2:+.3f}: fields {a2[0]:+.3f} to {a2[1]:+.3f}, grids {b2[0]:+.3f} to {b2[1]:+.3f}; the line asks that the buildings\' share be the churches\' or more)')
    P(f'B3: {V(abs(d) <= CLOSE)}  (the two shares stand {abs(d):.3f} apart; the line asks for {CLOSE:.2f} or less)')
    w = weighted(C, M, T, 'near', ndraw); P(f'no line: the same weighted to the churches\' fields: churches {w[0]:.3f}, matched buildings {w[1]:.3f}; churches less buildings {w[2]:+.3f}, range {w[3]:+.3f} to {w[4]:+.3f} ({w[5]} fields; {w[6]} left out for fewer than {MINW} matched buildings)')
    # B4, B5: which arm
    ec = share_east(C, allc); em = share_east(M, allm); de = ec - em; lo5, hi5, a5, b5 = ranges(lambda ci, bi: less(share_east(C, ci), share_east(M, bi)), C, M, ndraw)
    lo4, hi4, a4, b4 = ranges(lambda ci, bi: share_east(M, bi), C, M, ndraw)
    P(f'B4: {V(BAND[0] <= em <= BAND[1])}  (of the {int(M.near.sum())} matched buildings within {NEAR:.0f} degrees of an arm, {int(M.east[M.near].sum())} lie along the arm nearest east: {em:.3f}, range {lo4:.3f} to {hi4:.3f}: fields {a4[0]:.3f} to {a4[1]:.3f}, grids {b4[0]:.3f} to {b4[1]:.3f}; the line asks for {BAND[0]:.2f} to {BAND[1]:.2f}; "alike" is said only if the range lies inside {WIDE[0]:.2f} to {WIDE[1]:.2f}: {"it does" if (lo4 >= WIDE[0] and hi4 <= WIDE[1]) else "it does not"})')
    P(f'B5: {V(de > 0 and lo5 > 0)}  (along the arm nearest east: churches {ec:.3f} ({int(C.east[C.near].sum())} of {int(C.near.sum())}), matched buildings {em:.3f}; churches less buildings {de:+.3f}, range {lo5:+.3f} to {hi5:+.3f}: fields {a5[0]:+.3f} to {a5[1]:+.3f}, grids {b5[0]:+.3f} to {b5[1]:+.3f}; the line asks for more than 0 and a low end above 0)')
    w = weighted(C, M, T, 'east', ndraw); wv = (w[2] > 0 and w[3] > 0)
    P(f'no line: the same weighted to the churches\' fields: churches {w[0]:.3f}, matched buildings {w[1]:.3f}; churches less buildings {w[2]:+.3f}, range {w[3]:+.3f} to {w[4]:+.3f} ({w[5]} fields; {w[6]} left out for fewer than {MINW} matched buildings along the grid); by this figure B5 would have {"held" if wv else "failed"}: {"the same verdict" if wv == (de > 0 and lo5 > 0) else "ANOTHER VERDICT than the pooled one"}')
    # B6: the same without the grid that holds most churches
    big = collections.Counter(int(g) for g in C.g).most_common(1)[0][0]; C6 = C.sub(C.g != big); M6 = M.sub(M.g != big); n6 = int(C6.near.sum()); m6 = int(M6.near.sum())
    if n6 < 30 or m6 < 50 or len(M6.byg) < 3: P(f'B6: NOT FED  (without grid {big}, which holds {int((C.g == big).sum())} of the {len(C)} churches: {n6} churches and {m6} matched buildings within {NEAR:.0f} degrees of an arm, in {len(M6.byg)} grids; the line asks for 30, 50 and 3)')
    else:
        e6c = share_east(C6, list(range(len(C6)))); e6m = share_east(M6, list(range(len(M6)))); lo6, hi6, a6, b6 = ranges(lambda ci, bi: less(share_east(C6, ci), share_east(M6, bi)), C6, M6, ndraw)
        P(f'B6: {V(e6c - e6m > 0 and lo6 > 0)}  (without grid {big}, which holds {int((C.g == big).sum())} of the {len(C)} churches: along the arm nearest east, churches {e6c:.3f} ({int(C6.east[C6.near].sum())} of {n6}), matched buildings {e6m:.3f} (of {m6}); churches less buildings {e6c - e6m:+.3f}, range {lo6:+.3f} to {hi6:+.3f}: fields {a6[0]:+.3f} to {a6[1]:+.3f}, grids {b6[0]:+.3f} to {b6[1]:+.3f}; the line asks for more than 0 and a low end above 0)')
    # ---- prints with no line
    P(f'no line: all {len(A)} ordinary buildings with a usable outline, in the box or not: mean distance from the grid {A.dg.mean():.2f}, from the compass {A.dc.mean():.2f}; within {NEAR:.0f} degrees of an arm {A.near.mean():.3f}; of those, along the arm nearest east {A.east[A.near].mean():.3f} (of {int(A.near.sum())})')
    P('no line: grid by grid (churches | matched buildings): outlines, share within 5 degrees of an arm, of those the share along the arm nearest east')
    for g in grids:
        ci = C.byg.get(g, []); bi = M.byg.get(g, []); P(f'   grid {g}: {len(ci)} {share_near(C, ci):.3f} {share_east(C, ci):.3f} (of {int(C.near[ci].sum()) if len(ci) else 0}) | {len(bi)} {share_near(M, bi):.3f} {share_east(M, bi):.3f} (of {int(M.near[bi].sum()) if len(bi) else 0})')
    P('no line: how far the outlines stand from the nearer arm of their grid, in steps of 3 degrees from 0 to 45, as shares:')
    for nm, s in (('churches', C), ('matched ', M), ('all     ', A)): P(f'   {nm}: ' + ' '.join(f'{v / len(s):.3f}' for v in np.histogram(s.dg, np.arange(0, 46, 3.0))[0]))
    P(f'no line: by size, cut at the churches\' thirds of area ({THIRDS[0]:.0f} and {THIRDS[1]:.0f} square metres): churches in the box | matched buildings: outlines, share within 5 degrees, of those along the arm nearest east')
    es = []
    for nm, f in (('smallest', lambda s: s.area <= THIRDS[0]), ('middle', lambda s: (s.area > THIRDS[0]) & (s.area <= THIRDS[1])), ('largest', lambda s: s.area > THIRDS[1])):
        ci = list(np.flatnonzero(f(CB))); bi = list(np.flatnonzero(f(M))); es.append(share_east(M, bi))
        P(f'   {nm}: {len(ci)} {share_near(CB, ci):.3f} {share_east(CB, ci):.3f} (of {int(CB.near[ci].sum()) if len(ci) else 0}) | {len(bi)} {share_near(M, bi):.3f} {share_east(M, bi):.3f} (of {int(M.near[bi].sum()) if len(bi) else 0}); churches less buildings along the arm nearest east {less(share_east(CB, ci), share_east(M, bi)) if less(share_east(CB, ci), share_east(M, bi)) is None else format(less(share_east(CB, ci), share_east(M, bi)), "+.3f")}')
    if not any(math.isnan(v) for v in es): P(f'   the matched buildings\' share along the arm nearest east differs by {abs(es[0] - es[2]):.3f} between the smallest and the largest third (the sheet asks for the thirds to be told beside the pooled figure if this is more than 0.10)')
    P('no line: matched buildings by what the map calls them (the eight commonest): outlines, share within 5 degrees, of those along the arm nearest east')
    for t, nt in collections.Counter(M.tag).most_common(8):
        ii = [i for i in allm if M.tag[i] == t]; P(f'   {t}: {nt} {share_near(M, ii):.3f} {share_east(M, ii):.3f}')
    farm = {'farm', 'farm_auxiliary', 'barn', 'cowshed', 'stable', 'sty', 'silo'}; ii = [i for i in allm if M.tag[i] in farm]
    if len(ii) >= 30: P(f'no line: matched buildings the map calls farm buildings: {len(ii)} {share_near(M, ii):.3f} {share_east(M, ii):.3f}')
def boxes():
    for k in sorted(the_fields()): print(f'{k[0]}_{k[1]} {k[1] / 10:.1f} {k[0] / 10:.1f} {(k[1] + 1) / 10:.1f} {(k[0] + 1) / 10:.1f}')
def dry(nseed=6):
    """made-up buildings with the real fields and the real churches.  The fields are of unequal size (some hold a town).
    World A: half the buildings follow the grid, either arm alike.  World B: the same, but along the grid they take the arm nearest east two times in three (the churches' own share).
    World C: buildings that lie anyhow.  World D: in every field the buildings take the arm nearest east as often as that field's own churches do (nothing to find, field by field).
    Counts how often each line holds."""
    T = the_fields(); crows = church_rows(T); keys = sorted(T); tally = collections.defaultdict(collections.Counter)
    C = Set(crows, T); alo, ahi = np.percentile(C.area, [PLO, PHI]); elo, ehi = np.percentile(C.el, [PLO, PHI])
    own = {k: (float(C.east[[i for i in C.byf[k] if C.near[i]]].mean()) if any(C.near[i] for i in C.byf.get(k, [])) else 2 / 3) for k in keys}
    for w, (pg, pe) in (('A', (0.5, 0.5)), ('B', (0.5, 2 / 3)), ('C', (0.0, 0.5)), ('D', (0.5, None))):
        for sd in range(nseed):
            rng = np.random.default_rng(1000 * (ord(w) - 64) + sd); rows = []
            for k in keys:
                tn = T[k][0]; nb = int(rng.integers(150, 600)) * (8 if rng.random() < 0.2 else 1); p_e = own[k] if pe is None else pe
                for _ in range(nb):
                    if rng.random() < pg: az = (tn + (90.0 if rng.random() < p_e else 0.0) + rng.normal(0, 2.0)) % 180.0
                    else: az = rng.uniform(0, 180)
                    rows.append((k, float(az), float(rng.uniform(alo, ahi)), float(rng.uniform(elo, ehi)), 'yes'))
            buf = io.StringIO(); score(T, crows, rows, {}, out=buf, ndraw=300); txt = buf.getvalue().split('\n')
            for line in txt:
                if line[:2] in ('B1', 'B2', 'B3', 'B4', 'B5', 'B6') and line[2] == ':': tally[w][line[:2] + ' ' + line.split()[1]] += 1
                if 'by this figure B5 would have' in line: tally[w]['weighted B5 ' + line.split('would have ')[1].split(':')[0]] += 1
            b5 = [l for l in txt if l.startswith('B5:')]; wl = [l for l in txt if 'by this figure B5 would have' in l]
            if b5 and wl: tally[w]['B5 held by both the pooled and the weighted figure'] += int(b5[0].split()[1] == 'HELD' and 'would have held' in wl[0])
            if sd == 0: print(f'--- world {w}, first set ---'); print('\n'.join(l for l in txt if l[:1] == 'B' or l.startswith('the fields') or l.startswith('ordinary') or l.startswith('the churches') or 'weighted to' in l))
    for w in 'ABCD': print(f'world {w} ({nseed} sets): ' + '; '.join(f'{k} {v}' for k, v in sorted(tally[w].items())))
if __name__ == '__main__':
    if sys.argv[1] == 'boxes': boxes()
    elif sys.argv[1] == 'dry': dry(int(sys.argv[2]) if len(sys.argv) > 2 else 6)
    elif sys.argv[1] == 'sealed':
        T = the_fields(); crows = church_rows(T); brows, counts, perfield, nrows = building_rows(T, RM + 'bld/out/'); score(T, crows, brows, counts, perfield, nrows)
