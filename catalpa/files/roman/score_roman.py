# Where Roman surveyors laid out the fields, do the churches lie along the surveyors' lines?  The scoring of sheet/expectations-roman.md.
#   score_roman.py sealed      reads ~/roman/out/fields/COUNTRY.tsv (the roads' cross and even spacings, field by field) and ~/orient/out/axes/COUNTRY.tsv (the outlines)
#   score_roman.py dry [N]     the same lines on made-up churches in the same fields: churches that keep the directions of churches elsewhere; half of them along the grid; one in seven
#   score_roman.py fields      the Roman fields and their groups, roads only (no church is read)
# A ROMAN FIELD is a tenth-of-a-degree field of Italy whose roads keep to a cross of strength 0.35 or more and show the surveyors' unit: the best even spacing of the roads
# along BOTH arms of the cross lies between 700 and 720 m; or along ONE arm, with an evenness A of 0.5 or more and 40 km or more of road along that arm.  Its GRID BEARING is the bearing of the arm nearest north
# (degrees east of north, between -45 and 45): the middle of the two arms' found bearings (both), or the found bearing of the one arm.
# For a church with axis az: dg, how far its axis stands from the nearer arm of the grid (0 to 45 degrees); dc, how far from the nearer compass point (0 to 45).
import sys, os, csv, math, collections
import numpy as np
D = os.path.expanduser('~/orient/'); RM = os.path.expanduser('~/roman/'); sys.path.insert(0, D + 'src'); sys.path.insert(0, D + 'dates')
import ostat, score_orient as so
from year import year
BAND = (700.0, 720.0); AMIN = 0.5; KMMIN = 40.0; RFLAG = 0.35; OFF = 10.0; NEAR = 5.0; RMIN = 0.4; SAME = 1.5; APART = 4.0; WIN = 6.0; FAR = 4.0; HOME = 'italy'; SEED = 20261206
fold45 = lambda a: (np.asarray(a, float) + 45.0) % 90.0 - 45.0
def corner_key(lat, lon): return (int(math.floor(lat * 10 + 1e-9)), int(math.floor(lon * 10 + 1e-9)))
def fields(country):
    """every field of a country: key -> dict(R, tn_rho: the cross's arm nearest north by the whole field's roads, flag: None / 'both' / 'one', tn: the grid bearing if flagged)"""
    F = {}
    for r in csv.DictReader(open(RM + f'out/fields/{country}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        k = corner_key(float(r['lat0']) + 0.05, float(r['lon0']) + 0.05); e = BAND[0] <= float(r['eS']) <= BAND[1]; n = BAND[0] <= float(r['nS']) <= BAND[1]
        eT = float(fold45(float(r['eT']) - 90.0)); nT = float(fold45(float(r['nT']))); flag = None; tn = None
        if float(r['R']) < RFLAG: pass
        elif e and n: flag = 'both'; tn = nT + float(fold45(eT - nT)) / 2.0
        elif e and float(r['eA']) >= AMIN and float(r['ekm']) >= KMMIN: flag = 'one'; tn = eT
        elif n and float(r['nA']) >= AMIN and float(r['nkm']) >= KMMIN: flag = 'one'; tn = nT
        F[k] = dict(R=float(r['R']), tn_rho=float(fold45(-float(r['rho']))), flag=flag, tn=None if tn is None else float(fold45(tn)), km=float(r['km']))
    return F
def groups(F):
    """flagged fields that touch (sides or corners) and whose grid bearings differ by less than 2 degrees are one grid: key -> group number"""
    fl = sorted(k for k, v in F.items() if v['flag']); g = {}
    for k in fl:
        if k in g: continue
        g[k] = len(set(g.values())); todo = [k]
        while todo:
            a = todo.pop()
            for da in (-1, 0, 1):
                for db in (-1, 0, 1):
                    b = (a[0] + da, a[1] + db)
                    if b in F and F[b]['flag'] and b not in g and abs(float(fold45(F[b]['tn'] - F[a]['tn']))) < 2.0: g[b] = g[k]; todo.append(b)
    return g
def extended(F):
    """fields beside a Roman field, not Roman themselves, with a strong cross on the same bearing: key -> (the neighbour's grid bearing, the neighbour)"""
    X = {}
    for k, v in F.items():
        if v['flag'] or v['R'] < RMIN: continue
        for da in (-1, 0, 1):
            for db in (-1, 0, 1):
                b = (k[0] + da, k[1] + db)
                if b in F and F[b]['flag'] and abs(float(fold45(v['tn_rho'] - F[b]['tn']))) <= SAME: X[k] = (F[b]['tn'], b)
    return X
def beside(F):
    s = set()
    for k, v in F.items():
        if v['flag']:
            for da in (-1, 0, 1):
                for db in (-1, 0, 1): s.add((k[0] + da, k[1] + db))
    return s
def churches(country):
    out = []; seen = set()
    for r in csv.DictReader(open(D + f'out/axes/{country}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r['id'] in seen or not ostat.use(r): continue
        seen.add(r['id']); y = year(r['start_date']); out.append((corner_key(float(r['lat']), float(r['lon'])), float(r['az_w']), y if y is not None else 9999))
    return out
def squares():
    """the first page's published map: one-degree square (lat, lon) -> the direction of its churches at large, degrees north of east"""
    Q = {}
    for line in open(D + 'page/img/orient-map.out', encoding='utf-8'):
        t = line.split()
        if len(t) == 5 and t[0].lstrip('-').isdigit() and t[1].lstrip('-').isdigit(): Q[(int(t[0]), int(t[1]))] = float(t[3])
    return Q
def read():
    F = fields(HOME); G = groups(F); X = extended(F); B = beside(F); ch = churches(HOME)
    rom = [(k, az, y) for k, az, y in ch if k in F and F[k]['flag']]; ext = [(k, az, y) for k, az, y in ch if k in X]
    oth = [(k, az, y) for k, az, y in ch if k in F and not F[k]['flag'] and k not in B and F[k]['R'] >= RMIN and abs(F[k]['tn_rho']) >= OFF]
    pool = np.array([az for k, az, y in ch if not (k in F and F[k]['flag']) and k not in X])
    return dict(F=F, G=G, X=X, rom=rom, ext=ext, oth=oth, pool=pool, Q=squares())
def dg_dc(az, tn): return np.abs(fold45(np.asarray(az) - np.asarray(tn))), np.abs(fold45(az))
def rng_of(stat, units, ndraw, seed):
    """the range of a statistic when the units (fields, or grids) are drawn again; stat takes a list of unit labels with repeats"""
    u = sorted(set(units)); rng = np.random.default_rng(seed); ds = []
    for _ in range(ndraw):
        v = stat([u[i] for i in rng.integers(0, len(u), len(u))])
        if v is not None and not math.isnan(v): ds.append(v)
    return (float('nan'), float('nan')) if len(ds) < ndraw // 2 else tuple(np.percentile(ds, [2.5, 97.5]))
def score(W, out=sys.stdout, ndraw=2000):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'; F, G, X = W['F'], W['G'], W['X']
    nfl = sum(1 for v in F.values() if v['flag']); P(f'Roman fields of {HOME}: {nfl} ({sum(1 for v in F.values() if v["flag"] == "both")} by both arms, {sum(1 for v in F.values() if v["flag"] == "one")} by one), in {len(set(G.values()))} grids; fields beside them on the same bearing: {len(X)}')
    P(f'usable outlines in the Roman fields: {len(W["rom"])}; in the fields beside them on the same bearing: {len(W["ext"])}; in other fields of {HOME} with a cross of strength {RMIN} or more turned {OFF:.0f} degrees or more: {len(W["oth"])}')
    def pack(rows, tnf):
        k = [r[0] for r in rows]; az = np.array([r[1] for r in rows]); tn = np.array([tnf(r[0]) for r in rows]); yr = np.array([r[2] for r in rows]); dg, dc = dg_dc(az, tn); return k, az, tn, yr, dg, dc
    # ---- the Roman fields whose grid is turned OFF degrees or more
    k, az, tn, yr, dg, dc = pack(W['rom'], lambda q: F[q]['tn']); m = np.abs(tn) >= OFF; idx = np.flatnonzero(m); P(f'of these, in Roman fields whose grid is turned {OFF:.0f} degrees or more from the compass: {int(m.sum())} outlines in {len(set(k[i] for i in idx))} fields of {len(set(G[k[i]] for i in idx))} grids')
    byf = collections.defaultdict(list); byg = collections.defaultdict(list)
    for i in idx: byf[k[i]].append(i); byg[G[k[i]]].append(i)
    def both_ranges(fn):
        """fn(list of church indices) -> statistic; the wider of the ranges by fields drawn again and by grids drawn again"""
        a = rng_of(lambda u: fn([i for q in u for i in byf[q]]), list(byf), ndraw, SEED); b = rng_of(lambda u: fn([i for q in u for i in byg[q]]), list(byg), ndraw, SEED + 1)
        return min(a[0], b[0]), max(a[1], b[1]), a, b
    if len(idx) < 60 or len(byg) < 4:
        P('fewer than 60 such outlines or than 4 such grids: the sheet says the lines are NOT FED'); [P(f'R{i}: NOT FED') for i in range(1, 8)]; return
    # R1
    d1 = float(dg[idx].mean() - dc[idx].mean()); lo, hi, ra, rb = both_ranges(lambda ii: float(dg[ii].mean() - dc[ii].mean()) if len(ii) else None)
    P(f'mean distance from the nearer arm of the grid {dg[idx].mean():.2f} degrees; from the nearer compass point {dc[idx].mean():.2f}; a direction drawn anyhow would stand 22.5 from either')
    P(f'R1: {V(d1 < 0 and hi < 0)}  (grid less compass: {d1:+.2f} degrees; range {lo:+.2f} to {hi:+.2f}, the wider of fields drawn again ({ra[0]:+.2f} to {ra[1]:+.2f}) and grids drawn again ({rb[0]:+.2f} to {rb[1]:+.2f}); the line asks for less than 0 and a high end below 0)')
    # R2
    sg = float((dg[idx] <= NEAR).mean()); sc = float((dc[idx] <= NEAR).mean()); lo2, hi2, _, _ = both_ranges(lambda ii: float((dg[ii] <= NEAR).mean() - (dc[ii] <= NEAR).mean()) if len(ii) else None)
    P(f'R2: {V(sg > sc and lo2 > 0 and sg >= 0.25)}  (within {NEAR:.0f} degrees of an arm of the grid: {sg:.3f} of the outlines; of a compass point: {sc:.3f}; the difference {sg - sc:+.3f}, range {lo2:+.3f} to {hi2:+.3f}; by chance 0.111 each; the line asks for more by the grid, a low end above 0, and 0.25 or more by the grid)')
    # R3: grid by grid
    big = {g: ii for g, ii in byg.items() if len(ii) >= 10}; nb = len(big); nw = sum(1 for g, ii in big.items() if dg[ii].mean() < dc[ii].mean())
    if nb < 5: P(f'R3: NOT FED  ({nb} grids with ten outlines or more; the line asks for five)')
    else: P(f'R3: {V(nw >= math.ceil(0.8 * nb))}  (in {nw} of the {nb} grids with ten outlines or more the mean distance from the grid is the smaller; the line asks for four in five: {math.ceil(0.8 * nb)})')
    # no line: against other fields of the country with as strong a cross, both by the whole field's roads (the same function for both)
    k3, az3, tn3, yr3, dg3, dc3 = pack(W['rom'], lambda q: F[q]['tn_rho']); m3 = np.abs(tn3) >= OFF; i3 = np.flatnonzero(m3); ko, azo, tno, yro, dgo, dco = pack(W['oth'], lambda q: F[q]['tn_rho'])
    a3 = float(dg3[i3].mean() - dc3[i3].mean()); ao = float(dgo.mean() - dco.mean())
    P(f'no line: by the cross of each field\'s whole roads (the same reckoning for both): Roman fields, grid less compass {a3:+.2f} degrees ({len(i3)} outlines); other fields of {HOME} with a cross of strength {RMIN} or more turned {OFF:.0f} degrees or more and not beside a Roman field, {ao:+.2f} ({len(ko)} outlines in {len(set(ko))} fields; mean distances {dgo.mean():.2f} and {dco.mean():.2f}; within {NEAR:.0f} degrees {(dgo <= NEAR).mean():.3f} and {(dco <= NEAR).mean():.3f})')
    # R4: the fields beside, on the same bearing
    kx, azx, tnx, yrx, dgx, dcx = pack(W['ext'], lambda q: X[q][0]); mx = np.abs(tnx) >= OFF; ix = np.flatnonzero(mx); fx = collections.defaultdict(list); gx = collections.defaultdict(list)
    for i in ix: fx[kx[i]].append(i); gx[G[X[kx[i]][1]]].append(i)
    if len(ix) < 40 or len(fx) < 5: P(f'R4: NOT FED  ({len(ix)} outlines in {len(fx)} fields beside the Roman fields; the line asks for 40 in 5)')
    else:
        d4 = float(dgx[ix].mean() - dcx[ix].mean()); st4 = lambda ii: float(dgx[ii].mean() - dcx[ii].mean()) if len(ii) else None
        r4a = rng_of(lambda u: st4([i for q in u for i in fx[q]]), list(fx), ndraw, SEED + 3); r4b = rng_of(lambda u: st4([i for q in u for i in gx[q]]), list(gx), ndraw, SEED + 4); r4 = (min(r4a[0], r4b[0]), max(r4a[1], r4b[1]))
        P(f'R4: {V(d4 < 0 and r4[1] < 0)}  (fields beside the Roman fields, with a strong cross on the same bearing: grid less compass {d4:+.2f} degrees, range {r4[0]:+.2f} to {r4[1]:+.2f}, the wider of fields drawn again ({r4a[0]:+.2f} to {r4a[1]:+.2f}) and their neighbours\' grids drawn again ({r4b[0]:+.2f} to {r4b[1]:+.2f}); {len(ix)} outlines in {len(fx)} fields beside {len(gx)} grids; mean distances {dgx[ix].mean():.2f} and {dcx[ix].mean():.2f}; the line asks for less than 0 and a high end below 0)')
    # R5: each grid's churches against their own grid's bearing and against the bearing of every other grid that stands APART degrees or more from it
    gtn = {g: float(np.mean([F[q]['tn'] for q in G if G[q] == g])) for g in set(G.values())}; won = tot = 0; wonw = totw = 0.0; lines = []
    for g, ii in sorted(byg.items()):
        own = float(dg[ii].mean())
        for h, th in sorted(gtn.items()):
            if h == g or abs(float(fold45(th - gtn[g]))) < APART or abs(th) < OFF: continue
            oth_ = float(np.abs(fold45(az[ii] - th)).mean()); tot += 1; won += own < oth_; totw += len(ii); wonw += len(ii) * (own < oth_)
        lines.append(f'grid {g} (bearing {gtn[g]:+.1f}, {len(ii)} outlines in {len(set(k[i] for i in ii))} fields): mean distance from own grid {own:.2f}, from the compass {float(dc[ii].mean()):.2f}')
    P(f'R5: {V(tot > 0 and wonw / max(totw, 1) >= 0.8)}  (each grid\'s churches lie nearer their own grid than another grid\'s bearing in {won} of {tot} pairings of a grid with another that stands {APART:.0f} degrees or more from it; counted by churches, {wonw / max(totw, 1):.3f}; the line asks for 0.8 or more by churches)')
    # R6: do the churches that lie along the grid's arm nearest east stand a little off it, toward true east?
    e_raw = (az - (tn + 90.0) + 90.0) % 180.0 - 90.0; ee = -np.sign(tn) * e_raw; i6 = [i for i in idx if abs(e_raw[i]) <= WIN]; n_raw = (az - tn + 90.0) % 180.0 - 90.0; nn_ = -np.sign(tn) * n_raw; i6n = [i for i in idx if abs(n_raw[i]) <= WIN]
    if len(i6) < 40: P(f'R6: NOT FED  ({len(i6)} outlines within {WIN:.0f} degrees of the arm nearest east; the line asks for 40)')
    else:
        s6 = set(i6); m6 = float(ee[i6].mean()); lo6, hi6, _, _ = both_ranges(lambda ii: (lambda jj: float(ee[jj].mean()) if len(jj) >= 5 else None)([i for i in ii if i in s6]))
        P(f'R6: {V(m6 > 0 and lo6 > 0)}  (the {len(i6)} outlines within {WIN:.0f} degrees of their grid\'s arm nearest east stand on average {m6:+.2f} degrees off it toward true east; range {lo6:+.2f} to {hi6:+.2f}, the wider of fields and grids drawn again; the line asks for more than 0 and a low end above 0)')
    if len(i6n): P(f'no line: the {len(i6n)} outlines within {WIN:.0f} degrees of the arm nearest north stand on average {float(nn_[i6n].mean()):+.2f} degrees off it toward true north')
    # R7: the grids whose one-degree square's churches at large (the first page's published map) point FAR degrees or more from the grid's arm nearest east
    Q = W['Q']; gsq = {}; far = []
    for g, ii in sorted(byg.items()):
        c = collections.Counter((k[i][0] // 10, k[i][1] // 10) for i in ii); sq = c.most_common(1)[0][0]; o = Q.get(sq); gsq[g] = (sq, o)
        if o is not None and abs(float(fold45(o + gtn[g]))) >= FAR: far.append(g)
    dsq = np.full(len(az), np.nan)
    for g, ii in byg.items():
        if gsq[g][1] is not None: dsq[ii] = np.abs(fold45(az[ii] + gsq[g][1]))
    i7 = [i for g in far for i in byg[g]]; f7 = collections.defaultdict(list)
    for i in i7: f7[k[i]].append(i)
    if len(i7) < 60 or len(far) < 3: P(f'R7: NOT FED  ({len(i7)} outlines in {len(far)} grids whose square points {FAR:.0f} degrees or more from the grid; the line asks for 60 in 3)')
    else:
        a7 = float(dg[i7].mean()); c7 = float(dc[i7].mean()); q7 = float(dsq[i7].mean()); r7 = rng_of(lambda u: (lambda jj: float(dg[jj].mean() - dc[jj].mean()) if len(jj) else None)([i for q in u for i in f7[q]]), list(f7), ndraw, SEED + 5)
        P(f'R7: {V(a7 < c7 and a7 < q7 and r7[1] < 0)}  (the {len(i7)} outlines of the {len(far)} grids whose square\'s churches at large point {FAR:.0f} degrees or more from the grid: mean distance from the grid {a7:.2f}, from the compass {c7:.2f}, from the nearer arm of their square\'s own direction {q7:.2f}; grid less compass {a7 - c7:+.2f}, range {r7[0]:+.2f} to {r7[1]:+.2f} by the {len(f7)} fields drawn again; the line asks for the grid to be the nearest of the three and a high end below 0)')
    P('no line: grid by grid (the square is the one-degree square that holds most of the grid\'s outlines; its direction is the first page\'s published figure for all its churches)')
    for g, ii in sorted(byg.items()):
        sq, o = gsq[g]; P(f'   grid {g} (bearing {gtn[g]:+.1f}; its arm nearest east points {-gtn[g]:+.1f} north of east; its square {sq[0]} north {sq[1]} east points {"?" if o is None else f"{o:+.1f}"}; {len(ii)} outlines in {len(set(k[i] for i in ii))} fields): mean distance from own grid {dg[ii].mean():.2f}, from the square\'s direction {np.nanmean(dsq[ii]):.2f}, from the compass {dc[ii].mean():.2f}')
    multi = [i for g, ii in byg.items() if len(set(q for q in G if G[q] == g)) >= 2 for i in ii]
    if len(multi):
        wm = tm = 0.0
        for g, ii in byg.items():
            if len(set(q for q in G if G[q] == g)) < 2: continue
            for h, th in gtn.items():
                if h == g or abs(float(fold45(th - gtn[g]))) < APART or abs(th) < OFF or len(set(q for q in G if G[q] == h)) < 2: continue
                tm += len(ii); wm += len(ii) * (float(dg[ii].mean()) < float(np.abs(fold45(az[ii] - th)).mean()))
        P(f'no line: without the grids of a single field (which may be chance finds): {len(multi)} outlines; mean distance from the grid {dg[multi].mean():.2f}, from the compass {dc[multi].mean():.2f}; within {NEAR:.0f} degrees of the grid {(dg[multi] <= NEAR).mean():.3f}, of the compass {(dc[multi] <= NEAR).mean():.3f}; own grid against another\'s bearing, by churches: {wm / max(tm, 1):.3f}')
    # ---- prints with no line
    P('no line: how far the outlines stand from the nearer arm of their grid, in steps of 3 degrees from 0 to 45 (count), and from the nearer compass point:')
    P('   grid:    ' + ' '.join(str(int(v)) for v in np.histogram(dg[idx], np.arange(0, 46, 3.0))[0])); P('   compass: ' + ' '.join(str(int(v)) for v in np.histogram(dc[idx], np.arange(0, 46, 3.0))[0]))
    nearg = idx[dg[idx] <= NEAR]; east = np.abs((az[nearg] - (tn[nearg] + 90.0) + 90.0) % 180.0 - 90.0) <= 45.0
    P(f'no line: of the {len(nearg)} outlines within {NEAR:.0f} degrees of an arm of their grid, {int(east.sum())} lie along the arm nearest east and {int((~east).sum())} along the arm nearest north')
    for nm, mm in (('by both arms', [i for i in idx if F[k[i]]['flag'] == 'both']), ('by one arm', [i for i in idx if F[k[i]]['flag'] == 'one']), ('built to 1499', [i for i in idx if yr[i] <= 1499]), ('built 1500 to 1799', [i for i in idx if 1499 < yr[i] <= 1799]), ('built 1800 or later', [i for i in idx if 1799 < yr[i] < 9999]), ('no date', [i for i in idx if yr[i] == 9999]),
                   ('fields with 20 outlines or more', [i for i in idx if len(byf[k[i]]) >= 20]), ('fields with fewer', [i for i in idx if len(byf[k[i]]) < 20])):
        if len(mm): P(f'no line: {nm}: {len(mm)} outlines; mean distance from the grid {dg[mm].mean():.2f}, from the compass {dc[mm].mean():.2f}; within {NEAR:.0f} degrees of the grid {(dg[mm] <= NEAR).mean():.3f}, of the compass {(dc[mm] <= NEAR).mean():.3f}')
        else: P(f'no line: {nm}: no outlines')
    lowm = np.flatnonzero(~m)
    if len(lowm): P(f'no line: Roman fields whose grid is turned less than {OFF:.0f} degrees: {len(lowm)} outlines; mean distance from the grid {dg[lowm].mean():.2f}, from the compass {dc[lowm].mean():.2f}')
def dry(nseed=12):
    W = read(); F = W['F']; rng0 = np.random.default_rng(7); tally = collections.defaultdict(lambda: collections.Counter())
    import io, re
    for name, q, lean in (('nothing: the directions of churches elsewhere in the country', 0.0, 0.0), ('half along the grid', 0.5, 0.0), ('one in seven along the grid', 0.15, 0.0), ('half along the grid, those on the arm nearest east turned 2 degrees toward true east', 0.5, 2.0), ('no grid: half the churches point as their square\'s churches do at large (the published map), spread 6 degrees', -0.5, 0.0)):
        for s in range(nseed):
            rng = np.random.default_rng(1000 + s)
            def make(rows, tnf):
                o = []
                for k_, az_, y_ in rows:
                    a = float(rng.choice(W['pool']))
                    if q < 0:
                        o_ = W['Q'].get((k_[0] // 10, k_[1] // 10))
                        if o_ is not None and rng.random() < -q: a = (90.0 - o_ + rng.normal(0, 6.0)) % 180.0
                    elif rng.random() < q:
                        t_ = tnf(k_); onE = rng.random() < 0.75; a = (t_ + (90.0 - lean * np.sign(t_) if onE else 0.0) + rng.normal(0, 3.0)) % 180.0
                    o.append((k_, a, y_))
                return o
            V_ = dict(W); V_['rom'] = make(W['rom'], lambda q_: F[q_]['tn']); V_['ext'] = make(W['ext'], lambda q_: W['X'][q_][0]); buf = io.StringIO(); score(V_, buf, ndraw=300)
            for g, v in re.findall(r'^(R\d): (HELD|FAILED|NOT FED)', buf.getvalue(), re.M): tally[name][(g, v)] += 1
            if s == 0: print(f'===== made-up churches: {name} (first seed) ====='); print(buf.getvalue())
    print('===== how often each line held, of', nseed, 'made-up worlds of each kind =====')
    for name in tally: print(f'   {name}: ' + ', '.join(f'{g} {tally[name][(g, "HELD")]}' + (f' (not fed {tally[name][(g, "NOT FED")]})' if tally[name][(g, 'NOT FED')] else '') for g in ('R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7')))
def show_fields():
    F = fields(HOME); G = groups(F); X = extended(F)
    for g in sorted(set(G.values())):
        ks = sorted(q for q in G if G[q] == g); print(f'grid {g}: {len(ks)} fields; bearing {np.mean([F[q]["tn"] for q in ks]):+.1f}; ' + ' '.join(f'{q[0] / 10:.1f}/{q[1] / 10:.1f}({F[q]["flag"]},{F[q]["tn"]:+.1f})' for q in ks))
    print(f'{len(X)} fields beside them on the same bearing: ' + ' '.join(f'{q[0] / 10:.1f}/{q[1] / 10:.1f}({F[q]["tn_rho"]:+.1f}, beside grid {G[X[q][1]]})' for q in sorted(X)))
if __name__ == '__main__':
    if sys.argv[1] == 'sealed': score(read())
    elif sys.argv[1] == 'dry': dry(int(sys.argv[2]) if len(sys.argv) > 2 else 12)
    elif sys.argv[1] == 'fields': show_fields()
