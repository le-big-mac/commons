#!/usr/bin/env python3
# Which of the roads' two lines does a church take, on strictly gridded land outside Italy?  A tenth sheet of the churches (7 December 2026).
#   score_else.py count      prints how many fields, groups and churches there are, country by country (no direction is read)
#   score_else.py dry [N]    the reckoning on made-up churches set in the real fields (the real churches' fields are used; their directions and the roads' shares are not)
#   score_else.py sealed     the real churches
# A FIELD is a cell of a tenth of a degree.  Its CROSS is the Roman sheet's: the two directions at right angles that its roads keep to, with a strength R
# (~/roman/out/fields/COUNTRY.tsv, made by module.py on 6 December for all 21 countries).  A GRIDDED FIELD: R of RMIN or more, the cross turned OFF degrees or more
# from the compass.  Italy is left out: its figures are seen (0.667 in the Roman cells, 0.648 in its other gridded fields).  A cell that stands in two countries'
# tables is kept once, under the country that comes first in the alphabet, and so is a church.
import sys, os, csv, math, collections, io
import numpy as np
D = os.path.expanduser('~/orient/'); RM = os.path.expanduser('~/roman/'); sys.path.insert(0, RM + 'sheet'); sys.path.insert(0, D + 'src')
import score_roman as S, ostat
NEAR = S.NEAR; OFF = S.OFF; RMIN = S.RMIN; SEED = 20261213; NDRAW = 2000; SPLIT = 25.0; FAR = 40.0; LOW, HIGH = 0.58, 0.72; SAME = 5.0; CUTS = (0.45, 0.55)
fold45 = S.fold45
def countries(): return sorted(f[:-4] for f in os.listdir(RM + 'out/fields') if f.endswith('.tsv') and f != 'italy.tsv')
def read():
    """G: cell -> (country, bearing of the cross's arm nearest north, strength, the roads' share along the arm nearest east); rows: (cell, the church's axis)"""
    G = {}; rows = []; seen = set()
    for c in countries():
        mine = set()
        for r in csv.DictReader(open(RM + f'out/fields/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            R = float(r['R']); tn = float(fold45(-float(r['rho']))); k = S.corner_key(float(r['lat0']) + 0.05, float(r['lon0']) + 0.05)
            if R >= RMIN and abs(tn) >= OFF and k not in G:
                e, n = float(r['ekm']), float(r['nkm']); G[k] = (c, tn, R, e / (e + n) if e + n > 0 else float('nan')); mine.add(k)
        for r in csv.DictReader(open(D + f'out/axes/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['id'] in seen or not ostat.use(r): continue
            k = S.corner_key(float(r['lat']), float(r['lon']))
            if k in mine: seen.add(r['id']); rows.append((k, float(r['az_w'])))
    return G, rows
def groups(G):
    """cells that touch by a side or a corner and whose crosses stand within SAME degrees of each other are one group: cell -> group number"""
    par = {k: k for k in G}
    def find(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for k in G:
        for da in (-1, 0, 1):
            for db in (-1, 0, 1):
                b = (k[0] + da, k[1] + db)
                if b != k and b in G and abs(float(fold45(G[k][1] - G[b][1]))) <= SAME: par[find(k)] = find(b)
    ids = {}; return {k: ids.setdefault(find(k), len(ids)) for k in sorted(G)}
class Set:
    def __init__(self, G, rows, GR):
        f = [r[0] for r in rows]; self.n = len(rows); self.az = np.array([r[1] for r in rows], float); self.c = np.array([G[q][0] for q in f]); self.tn = np.array([G[q][1] for q in f]); self.rs = np.array([G[q][3] for q in f]); self.th = np.abs(self.tn)
        self.dg = np.abs(fold45(self.az - self.tn)); self.dc = np.abs(fold45(self.az)); self.near = self.dg <= NEAR; self.east = np.abs((self.az - (self.tn + 90.0) + 90.0) % 180.0 - 90.0) <= 45.0
        nearm = np.abs(fold45(self.az + self.tn)) <= NEAR; eastm = np.abs((self.az - (-self.tn + 90.0) + 90.0) % 180.0 - 90.0) <= 45.0; fl = (self.dg > NEAR) & (self.dg <= 2 * NEAR); sg = np.where(self.east, 1.0, -1.0); sgm = np.where(eastm, 1.0, -1.0)
        # for each church: what it adds to (left on the arm nearest east) less (left on the other arm), after the mirror is taken off, and after the flanks are
        self.mir = self.near * sg - nearm * sgm; self.fla = self.near * sg - fl * sg; self.onm = nearm
        self.units = []          # three kinds of unit for the ranges: country, group of touching fields, field
        for lab in (list(self.c), [GR[q] for q in f], f):
            ids = {}; self.units.append(np.array([ids.setdefault(x, len(ids)) for x in lab]))
        self.nf = len(set(f)); self.ng = len(set(GR[q] for q in f)); self.ncn = len(set(self.c))
    def ranges(self, fn, ndraw, kinds=('countries', 'groups', 'fields')):
        """fn(w): a statistic of the churches with weights w.  Its range when the countries, the groups of touching fields and the fields are drawn again: (lowest low end, highest high end, the three ranges)"""
        out = []
        for j, uid in enumerate(self.units):
            m = int(uid.max()) + 1; rng = np.random.default_rng(SEED + j); ds = []
            for _ in range(ndraw):
                v = fn(np.bincount(rng.integers(0, m, m), minlength=m)[uid].astype(float))
                if v is not None and not math.isnan(v): ds.append(v)
            out.append((float('nan'), float('nan')) if len(ds) < ndraw // 2 else tuple(float(x) for x in np.percentile(ds, [2.5, 97.5])))
        return min(a[0] for a in out), max(a[1] for a in out), out
def ratio(a, b): return float(a / b) if b > 0 else float('nan')
def score(G, rows, out=sys.stdout, ndraw=NDRAW):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'; GR = groups(G); s = Set(G, rows, GR); one = np.ones(s.n); n = int(s.near.sum())
    band = lambda lo, hi: ((s.th >= lo) & (s.th < hi)).astype(float); allb = one; b1 = band(OFF, SPLIT); b2 = band(SPLIT, 45.01); b3 = band(SPLIT, FAR); bw = band(OFF, FAR)
    share = lambda w, b=allb: ratio((w * b * s.near * s.east).sum(), (w * b * s.near).sum())
    mean = lambda w, x, b=allb: ratio((w * b * x).sum(), (w * b).sum())
    fmt = lambda r, d=3: f'range {r[0]:+.{d}f} to {r[1]:+.{d}f} (countries drawn again {r[2][0][0]:+.{d}f} to {r[2][0][1]:+.{d}f}, groups of touching fields {r[2][1][0]:+.{d}f} to {r[2][1][1]:+.{d}f}, fields {r[2][2][0]:+.{d}f} to {r[2][2][1]:+.{d}f})'
    P(f'gridded fields outside Italy: {len(G)}, in {len(set(GR.values()))} groups of touching fields; with a usable church {s.nf} fields in {s.ng} groups; churches {s.n} in {s.ncn} countries; within {NEAR:.0f} degrees of an arm of their field\'s cross: {n} ({s.near.mean():.3f})')
    nc = collections.Counter(s.c[s.near]); big = nc.most_common(1)[0][0] if nc else None; P('   churches along the cross, by country: ' + ', '.join(f'{c} {v}' for c, v in nc.most_common()))
    if n < 400 or sum(v >= 20 for v in nc.values()) < 6:
        for g in 'E1 E2 E3 E4 E5 E6 E7 E8 E9'.split(): P(f'{g}: NOT FED  ({n} churches along the cross, {sum(v >= 20 for v in nc.values())} countries with 20 or more; the lines ask for 400 and 6)')
        return
    # E1
    f1 = lambda w: mean(w, s.dg - s.dc); v = f1(one); r = s.ranges(f1, ndraw)
    P(f'E1: {V(v < 0 and r[1] < 0)}  (mean distance from the nearer arm of the cross {s.dg.mean():.2f} degrees, from the nearer compass point {s.dc.mean():.2f}; cross less compass {v:+.2f}, {fmt(r, 2)}; the line asks for less than 0 and a high end below 0)')
    # E2, E3
    e = share(one); r2 = s.ranges(lambda w: share(w) - 0.5, ndraw)
    P(f'E2: {V(e > 0.5 and r2[0] > 0)}  (of the {n} churches along the cross, {int((s.near & s.east).sum())} lie along the arm nearest east: {e:.3f}; that share less a half {e - 0.5:+.3f}, {fmt(r2)}; the line asks for more than a half and a low end above it)')
    P(f'E3: {V(LOW <= e <= HIGH)}  (the share {e:.3f}, with a range of {0.5 + r2[0]:.3f} to {0.5 + r2[1]:.3f}; the line asks for {LOW:.2f} to {HIGH:.2f}; Italy\'s Roman cells 0.667 (0.571 to 0.816), its other gridded fields 0.648)')
    # E4, E5
    n1 = int((s.near * b1).sum()); n2 = int((s.near * b2).sum()); n3 = int((s.near * b3).sum())
    if min(n1, n2) < 150: P(f'E4: NOT FED  ({n1} and {n2} churches along the cross in the two bands; the line asks for 150 in each)')
    else:
        f4 = lambda w: share(w, b1) - share(w, b2); d = f4(one); r = s.ranges(f4, ndraw)
        P(f'E4: {V(d > 0 and r[0] > 0)}  (where the arm nearest east stands {OFF:.0f} to {SPLIT:.0f} degrees from east: {share(one, b1):.3f} of {n1}; {SPLIT:.0f} to 45 degrees: {share(one, b2):.3f} of {n2}; the nearer less the further {d:+.3f}, {fmt(r)}; the line asks for more than 0 and a low end above 0)')
    if n3 < 150: P(f'E5: NOT FED  ({n3} churches along the cross where the arm stands {SPLIT:.0f} to {FAR:.0f} degrees from east; the line asks for 150)')
    else:
        e5 = share(one, b3); r = s.ranges(lambda w: share(w, b3) - 0.5, ndraw)
        P(f'E5: {V(e5 > 0.5 and r[0] > 0)}  (where the arm nearest east stands {SPLIT:.0f} to {FAR:.0f} degrees from east: {e5:.3f} of {n3}; less a half {e5 - 0.5:+.3f}, {fmt(r)}; the line asks for more than a half and a low end above it)')
    # E6
    okr = (~np.isnan(s.rs)).astype(float); rsz = np.nan_to_num(s.rs); roads = lambda w, b=allb: ratio((w * b * s.near * okr * rsz).sum(), (w * b * s.near * okr).sum())
    f6 = lambda w: share(w) - roads(w); d = f6(one); r = s.ranges(f6, ndraw)
    P(f'E6: {V(d > 0 and r[0] > 0)}  (the churches\' share along the arm nearest east {e:.3f}; the roads\' own split between the two arms in the same fields, weighted as the churches along the cross are spread, {roads(one):.3f} along that arm; churches less roads {d:+.3f}, {fmt(r)}; the line asks for more than 0 and a low end above 0)')
    # E7
    nb = (s.c != big).astype(float); n7 = int((s.near * nb).sum())
    if n7 < 200: P(f'E7: NOT FED  (without {big}: {n7} churches along the cross; the line asks for 200)')
    else:
        e7 = share(one, nb); r = s.ranges(lambda w: share(w, nb) - 0.5, ndraw)
        P(f'E7: {V(e7 > 0.5 and r[0] > 0)}  (without {big}, which holds {nc[big]} of the {n} churches along the cross: {e7:.3f} of {n7}; less a half {e7 - 0.5:+.3f}, {fmt(r)}; the line asks for more than a half and a low end above it)')
    # E8, E9: the two witnesses, for crosses turned OFF to FAR degrees, each as a difference for each church of those fields
    nw = int(bw.sum())
    for g, x, what in (('E8', s.mir, 'the mirror'), ('E9', s.fla, 'the flanks')):
        fw = lambda w, x=x: mean(w, x, bw); v = fw(one); r = s.ranges(fw, ndraw)
        P(f'{g}: {V(v > 0 and r[0] > 0)}  ({what} taken off, crosses turned {OFF:.0f} to {FAR:.0f} degrees, {nw} churches: what is left on the arm nearest east less what is left on the other arm, for each church, {v:+.4f}, {fmt(r, 4)}; the line asks for more than 0 and a low end above 0)')
    # ---- with no line
    onE = float((bw * s.near * s.east).sum()); onN = float((bw * s.near * ~s.east).sum()); flE = float((bw * (s.dg > NEAR) * (s.dg <= 2 * NEAR) * s.east).sum()); flN = float((bw * (s.dg > NEAR) * (s.dg <= 2 * NEAR) * ~s.east).sum())
    P(f'no line, the counts behind E9 (crosses turned {OFF:.0f} to {FAR:.0f} degrees): on the arm nearest east {onE:.0f}, in its flanks {flE:.0f}; on the other arm {onN:.0f}, in its flanks {flN:.0f}; the share along the arm nearest east of what is left: {ratio(onE - flE, onE - flE + onN - flN) if onE > flE and onN > flN else float("nan"):.3f}; churches along the mirrored cross {int((bw * s.onm).sum())}')
    for g, x, what in (('mirror', s.mir, 'the mirror'), ('flanks', s.fla, 'the flanks')):
        fw = lambda w, x=x: mean(w, x, b3); v = fw(one); r = s.ranges(fw, ndraw); P(f'no line, the far band ({SPLIT:.0f} to {FAR:.0f} degrees, {int(b3.sum())} churches), {what} taken off: {v:+.4f}, {fmt(r, 4)}; clear of nothing: {"yes" if v > 0 and r[0] > 0 else "no"}')
    bn = band(OFF, SPLIT); fd = lambda w: mean(w, s.fla, bn) - mean(w, s.fla, b3); v = fd(one); r = s.ranges(fd, ndraw)
    P(f'no line, fading: the flanks\' figure where the arm stands {OFF:.0f} to {SPLIT:.0f} degrees from east less the same at {SPLIT:.0f} to {FAR:.0f}: {v:+.4f}, {fmt(r, 4)}; clear of nothing: {"yes" if v > 0 and r[0] > 0 else "no"}')
    P('no line, by the roads\' own split (the share of the field\'s road along the arm nearest east): churches along the cross, their share along that arm, less a half, range')
    for nm, m in ((f'below {CUTS[0]:.2f}', s.rs < CUTS[0]), (f'{CUTS[0]:.2f} to {CUTS[1]:.2f}', (s.rs >= CUTS[0]) & (s.rs <= CUTS[1])), (f'above {CUTS[1]:.2f}', s.rs > CUTS[1])):
        m = m.astype(float); k = int((s.near * m).sum())
        if k < 30: P(f'   {nm}: {k} churches along the cross, too few'); continue
        v = share(one, m); r = s.ranges(lambda w, m=m: share(w, m) - 0.5, ndraw); P(f'   {nm}: {k} {v:.3f} {v - 0.5:+.3f}, {fmt(r)}')
    P('no line: by how far the arm nearest east stands from east: churches, along the cross, share along that arm, the mirror\'s and the flanks\' figures for each church')
    for lo, hi in ((10, 15), (15, 20), (20, 25), (25, 30), (30, 35), (35, 40), (40, 45.01)):
        b = band(lo, hi); P(f'   {lo:.0f} to {min(hi, 45):.0f}: {int(b.sum())} {int((b * s.near).sum())} {share(one, b):.3f} {mean(one, s.mir, b):+.4f} {mean(one, s.fla, b):+.4f}')
    P('no line: country by country (those with 20 churches or more along the cross): churches, along the cross, share along the arm nearest east')
    above = tot = 0
    for c, v in nc.most_common():
        if v >= 20: m = (s.c == c).astype(float); ec = share(one, m); tot += 1; above += ec > 0.5; P(f'   {c}: {int(m.sum())} {v} {ec:.3f}')
    P(f'   above a half in {above} of {tot}')
    north = s.tn < 0          # the arm nearest east points north of east when the arm nearest north is turned west of north
    P(f'no line: fields whose arm nearest east points north of east: {int(north.sum())} churches, share along that arm {share(one, north.astype(float)):.3f}; south of east: {int((~north).sum())}, {share(one, (~north).astype(float)):.3f}')
    P(f'no line: the churches NOT along the cross ({int((~s.near).sum())}): nearer east-west than north-south by the compass {float((np.abs((s.az[~s.near] + 90.0) % 180.0 - 90.0) >= 45.0).mean()):.3f}')
    P(f'no line: within {NEAR:.0f} degrees of the compass {float((s.dc <= NEAR).mean()):.3f}; of the cross {float(s.near.mean()):.3f}; of the mirrored cross {float(s.onm.mean()):.3f}; distances from the nearer arm in steps of 3 degrees from 0 to 45, as shares: ' + ' '.join(f'{v / s.n:.3f}' for v in np.histogram(s.dg, np.arange(0, 46, 3.0))[0]))
def dry(nseed=12):
    """made-up directions for the real churches' fields, and made-up shares for the roads (a half, give or take a tenth).  A share g follow their field's cross, standing off their arm by a
    two-sided exponential of 3.5 degrees (as wide as the Roman cells' churches), and take the arm nearest east with chance p; a share k are set near the compass (east-west three times in four)
    with a scatter sc and a lean ln toward the side on which their own field's cross is turned; the rest lie anyhow.
    A: g 0.45, p 0.65, k 0.25, scatter 8, no lean.   W: the same with p 0.57.   S: p fades from 0.80 at 10 degrees to 0.50 at 45.
    N: nothing to find (p 0.50), k 0.25, scatter 8, no lean.   L: nothing to find, k 0.40, scatter 10, lean 8 toward the cross.   M: nothing to find, k 0.25, scatter 8, lean 6.   K: no church follows."""
    G, rows = read(); tally = collections.defaultdict(collections.Counter); worlds = (('A', 0.45, 0.65, 0.25, 8, 0), ('W', 0.45, 0.57, 0.25, 8, 0), ('S', 0.45, None, 0.25, 8, 0), ('N', 0.45, 0.50, 0.25, 8, 0), ('L', 0.45, 0.50, 0.40, 10, 8), ('M', 0.45, 0.50, 0.25, 8, 6), ('K', 0.0, 0.5, 0.5, 8, 0))
    for wi, (w, g, p, k, sc, ln) in enumerate(worlds):
        for sd in range(nseed):
            rng = np.random.default_rng(9000 + 100 * wi + sd); made = []; G2 = {q: (v[0], v[1], v[2], float(np.clip(rng.normal(0.5, 0.1), 0.05, 0.95))) for q, v in G.items()}
            for key, _ in rows:
                tn = G[key][1]; u = rng.random(); pp = p if p is not None else 0.80 - 0.30 * (abs(tn) - 10.0) / 35.0
                if u < g: az = tn + (90.0 if rng.random() < pp else 0.0) + rng.laplace(0, 3.5)
                elif u < g + k: az = (90.0 if rng.random() < 0.75 else 0.0) + rng.normal(0, sc) + ln * np.sign(tn)
                else: az = rng.uniform(0, 180)
                made.append((key, float(az % 180.0)))
            buf = io.StringIO(); score(G2, made, out=buf, ndraw=300); txt = buf.getvalue().split('\n'); v = {l[:2]: l.split()[1] for l in txt if l[:2] in ('E1', 'E2', 'E3', 'E4', 'E5', 'E6', 'E7', 'E8', 'E9') and l[2:3] == ':'}
            for q, x in v.items(): tally[w][q + ' ' + x] += 1
            if v.get('E2') in ('HELD', 'FAILED'):
                far = [l for l in txt if l.startswith('no line, the far band')]; fade = [l for l in txt if l.startswith('no line, fading')]; e7 = [l for l in txt if l.startswith('E7:')][0]
                first = v['E2'] == 'HELD' and v['E8'] == 'HELD' and v['E9'] == 'HELD'
                tally[w]['SENTENCE 1 (E2, E8 and E9 all held)'] += int(first)
                tally[w]['SENTENCE 2 (sentence 1, E5 held, both far witnesses clear)'] += int(first and v.get('E5') == 'HELD' and all('clear of nothing: yes' in l for l in far))
                tally[w]['"the choice fades" (sentence 1, E4 held, the fading figure clear)'] += int(first and v.get('E4') == 'HELD' and 'clear of nothing: yes' in fade[0])
                tally[w]['"it rests on" (sentence 1, E7 failed, the share without the largest country at or below a half)'] += int(first and v.get('E7') == 'FAILED' and float(e7.split('less a half ')[1].split(',')[0]) <= 0)
            if sd == 0: print(f'--- world {w}, first set ---'); print('\n'.join(l[:300] for l in txt if l[:1] == 'E' or l.startswith('gridded') or l.startswith('no line, the') or l.startswith('no line, fading')))
    for w, *_ in worlds: print(f'world {w} ({nseed} sets): ' + '; '.join(f'{k} {v}' for k, v in sorted(tally[w].items())))
if __name__ == '__main__':
    if sys.argv[1] == 'count':
        G, rows = read(); GR = groups(G); n = collections.Counter(G[r[0]][0] for r in rows); gc = collections.Counter(GR[r[0]] for r in rows)
        print(f'{len(G)} gridded fields outside Italy in {len(set(GR.values()))} groups of touching fields; {len(rows)} usable churches in {len(set(r[0] for r in rows))} fields of {len(gc)} groups: ' + ', '.join(f'{c} {v}' for c, v in n.most_common()))
        th = np.array([abs(G[r[0]][1]) for r in rows]); print('churches by how far the cross is turned (10-15, 15-20, ... 40-45): ' + ' '.join(str(int(((th >= a) & (th < a + 5 + 0.01 * (a == 40))).sum())) for a in range(10, 45, 5)))
        print('the five groups with most churches: ' + ' '.join(str(v) for _, v in gc.most_common(5)) + f'; churches in fields turned {OFF:.0f} to {FAR:.0f} degrees: {int(((th >= OFF) & (th < FAR)).sum())}; {SPLIT:.0f} to {FAR:.0f}: {int(((th >= SPLIT) & (th < FAR)).sum())}')
    elif sys.argv[1] == 'dry': dry(int(sys.argv[2]) if len(sys.argv) > 2 else 12)
    elif sys.argv[1] == 'sealed': G, rows = read(); score(G, rows)
