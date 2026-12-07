#!/usr/bin/env python3
# Which of the roads' two lines does a church take, on strictly gridded land outside Italy?  A tenth sheet of the churches (7 December 2026).
#   score_else.py count      prints how many fields and churches there are, country by country (no direction is read)
#   score_else.py dry [N]    the reckoning on made-up churches set in the real fields (the real churches' fields are used, their directions are not)
#   score_else.py sealed     the real churches
# A FIELD is a cell of a tenth of a degree.  Its CROSS is the Roman sheet's: the two directions at right angles that its roads keep to, with a strength R
# (~/roman/out/fields/COUNTRY.tsv, made by module.py on 6 December for all 21 countries).  A GRIDDED FIELD: R of RMIN or more, the cross turned OFF degrees or more
# from the compass (the Roman sheet's own rule for its "other fields").  Italy is left out: its figures are seen (0.667 in the Roman cells, 0.648 in its other gridded fields).
import sys, os, csv, math, collections, io
import numpy as np
D = os.path.expanduser('~/orient/'); RM = os.path.expanduser('~/roman/'); sys.path.insert(0, RM + 'sheet'); sys.path.insert(0, D + 'src')
import score_roman as S, ostat
NEAR = S.NEAR; OFF = S.OFF; RMIN = S.RMIN; SEED = 20261213; NDRAW = 2000; SPLIT = 25.0; FAR = 40.0; LOW, HIGH = 0.58, 0.72
fold45 = S.fold45
def countries(): return sorted(f[:-4] for f in os.listdir(RM + 'out/fields') if f.endswith('.tsv') and f != 'italy.tsv')
def gridded(c):
    """the gridded fields of a country: key -> (bearing of the cross's arm nearest north, strength, share of the road length along the two arms that lies along the arm nearest east)"""
    out = {}
    for r in csv.DictReader(open(RM + f'out/fields/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        R = float(r['R']); tn = float(fold45(-float(r['rho'])))
        if R >= RMIN and abs(tn) >= OFF:
            e, n = float(r['ekm']), float(r['nkm']); out[S.corner_key(float(r['lat0']) + 0.05, float(r['lon0']) + 0.05)] = (tn, R, e / (e + n) if e + n > 0 else float('nan'))
    return out
def churches(c, G):
    out = []; seen = set()
    for r in csv.DictReader(open(D + f'out/axes/{c}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r['id'] in seen or not ostat.use(r): continue
        seen.add(r['id']); k = S.corner_key(float(r['lat']), float(r['lon']))
        if k in G: out.append((c, k, float(r['az_w'])))
    return out
def read():
    G = {}; rows = []
    for c in countries():
        g = gridded(c); G.update({(c, k): v for k, v in g.items()}); rows += churches(c, g)
    return G, rows
class Set:
    def __init__(self, G, rows):
        self.c = [r[0] for r in rows]; self.f = [(r[0], r[1]) for r in rows]; self.az = np.array([r[2] for r in rows], float)
        self.tn = np.array([G[q][0] for q in self.f]); self.rs = np.array([G[q][2] for q in self.f]); self.th = np.abs(self.tn)
        self.dg = np.abs(fold45(self.az - self.tn)); self.dc = np.abs(fold45(self.az)); self.near = self.dg <= NEAR
        self.east = np.abs((self.az - (self.tn + 90.0) + 90.0) % 180.0 - 90.0) <= 45.0
        # the mirror: the same cross turned the other way from the compass (a church set on the compass with an even scatter falls near it as often as near the true cross)
        self.nearm = np.abs(fold45(self.az + self.tn)) <= NEAR; self.eastm = np.abs((self.az - (-self.tn + 90.0) + 90.0) % 180.0 - 90.0) <= 45.0
        self.byc = collections.defaultdict(list); self.byf = collections.defaultdict(list)
        for i in range(len(rows)): self.byc[self.c[i]].append(i); self.byf[self.f[i]].append(i)
def share(s, ii, band=(0.0, 90.0)):
    jj = [i for i in ii if s.near[i] and band[0] <= s.th[i] < band[1]]; return float(s.east[jj].mean()) if len(jj) else float('nan')
def net(s, ii, band=(0.0, 90.0)):
    """the share along the arm nearest east after taking off, arm by arm, the churches that lie as near the mirrored cross"""
    jj = [i for i in ii if band[0] <= s.th[i] < band[1]]
    if not jj: return float('nan')
    jj = np.array(jj); a = float((s.near[jj] & s.east[jj]).sum() - (s.nearm[jj] & s.eastm[jj]).sum()); b = float((s.near[jj] & ~s.east[jj]).sum() - (s.nearm[jj] & ~s.eastm[jj]).sum())
    return a / (a + b) if a > 0 and b > 0 else float('nan')
def roads(s, ii, band=(0.0, 90.0)):
    jj = [i for i in ii if s.near[i] and band[0] <= s.th[i] < band[1] and not math.isnan(s.rs[i])]; return float(s.rs[jj].mean()) if len(jj) else float('nan')
def ranges(stat, s, ndraw, drop=None):
    """the range of stat(list of church indices) when the countries are drawn again and when the fields are; the lower low end and the higher high end"""
    def draw(by, seed):
        u = sorted(k for k in by if drop is None or (k if isinstance(k, str) else k[0]) != drop); rng = np.random.default_rng(seed); ds = []
        for _ in range(ndraw):
            v = stat([i for j in rng.integers(0, len(u), len(u)) for i in by[u[j]]])
            if v is not None and not math.isnan(v): ds.append(v)
        return (float('nan'), float('nan')) if len(ds) < ndraw // 2 else tuple(float(x) for x in np.percentile(ds, [2.5, 97.5]))
    a = draw(s.byc, SEED); b = draw(s.byf, SEED + 1); return min(a[0], b[0]), max(a[1], b[1]), a, b
def score(G, rows, out=sys.stdout, ndraw=NDRAW):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'; s = Set(G, rows); al = list(range(len(rows))); n = int(s.near.sum())
    P(f'gridded fields outside Italy: {len(G)}; with a usable church {len(s.byf)}; churches {len(rows)} in {len(s.byc)} countries; within {NEAR:.0f} degrees of an arm of their field\'s cross: {n} ({s.near.mean():.3f})')
    nc = {c: int(s.near[ii].sum()) for c, ii in s.byc.items()}; big = max(nc, key=nc.get); P('   churches along the cross, by country: ' + ', '.join(f'{c} {v}' for c, v in sorted(nc.items(), key=lambda x: -x[1])))
    if n < 400 or sum(v >= 20 for v in nc.values()) < 6:
        for g in 'E1 E2 E3 E4 E5 E6 E7'.split(): P(f'{g}: NOT FED  ({n} churches along the cross, {sum(v >= 20 for v in nc.values())} countries with 20 or more; the lines ask for 400 and 6)')
        return
    fmt = lambda r: f'range {r[0]:+.3f} to {r[1]:+.3f}: countries drawn again {r[2][0]:+.3f} to {r[2][1]:+.3f}, fields drawn again {r[3][0]:+.3f} to {r[3][1]:+.3f}'
    # E1
    st = lambda ii: float(s.dg[ii].mean() - s.dc[ii].mean()) if len(ii) else float('nan'); v = st(al); r = ranges(st, s, ndraw)
    P(f'E1: {V(v < 0 and r[1] < 0)}  (mean distance from the nearer arm of the cross {s.dg.mean():.2f} degrees, from the nearer compass point {s.dc.mean():.2f}; cross less compass {v:+.2f}, {fmt(r)}; the line asks for less than 0 and a high end below 0)')
    # E2, E3
    e = share(s, al); r = ranges(lambda ii: share(s, ii) - 0.5, s, ndraw)
    P(f'E2: {V(e > 0.5 and r[0] > 0)}  (of the {n} churches along the cross, {int(s.east[s.near].sum())} lie along the arm nearest east: {e:.3f}; that share less a half {e - 0.5:+.3f}, {fmt(r)}; the line asks for more than a half and a low end above it)')
    P(f'E3: {V(LOW <= e <= HIGH)}  (the share {e:.3f}; the line asks for {LOW:.2f} to {HIGH:.2f}; Italy\'s Roman cells 0.667, its other gridded fields 0.648)')
    # E4, E5
    b1 = (OFF, SPLIT); b2 = (SPLIT, 45.01); b3 = (SPLIT, FAR); n1 = int((s.near & (s.th < SPLIT)).sum()); n2 = int((s.near & (s.th >= SPLIT)).sum()); n3 = int((s.near & (s.th >= SPLIT) & (s.th < FAR)).sum())
    if min(n1, n2) < 150: P(f'E4: NOT FED  ({n1} and {n2} churches along the cross in the two bands; the line asks for 150 in each)')
    else:
        d = share(s, al, b1) - share(s, al, b2); r = ranges(lambda ii: share(s, ii, b1) - share(s, ii, b2), s, ndraw)
        P(f'E4: {V(d > 0 and r[0] > 0)}  (where the arm nearest east stands {OFF:.0f} to {SPLIT:.0f} degrees from east: {share(s, al, b1):.3f} of {n1}; {SPLIT:.0f} to 45 degrees: {share(s, al, b2):.3f} of {n2}; the nearer less the further {d:+.3f}, {fmt(r)}; the line asks for more than 0 and a low end above 0)')
    if n3 < 150: P(f'E5: NOT FED  ({n3} churches along the cross where the arm stands {SPLIT:.0f} to {FAR:.0f} degrees from east; the line asks for 150)')
    else:
        e5 = share(s, al, b3); r = ranges(lambda ii: share(s, ii, b3) - 0.5, s, ndraw)
        P(f'E5: {V(e5 > 0.5 and r[0] > 0)}  (where the arm nearest east stands {SPLIT:.0f} to {FAR:.0f} degrees from east: {e5:.3f} of {n3}; less a half {e5 - 0.5:+.3f}, {fmt(r)}; the line asks for more than a half and a low end above it)')
    # E6
    rd = roads(s, al); d = e - rd; r = ranges(lambda ii: share(s, ii) - roads(s, ii), s, ndraw)
    P(f'E6: {V(d > 0 and r[0] > 0)}  (the churches\' share along the arm nearest east {e:.3f}; the share of road length along that arm in the same fields, weighted as the churches along the cross are spread, {rd:.3f}; churches less roads {d:+.3f}, {fmt(r)}; the line asks for more than 0 and a low end above 0)')
    # E7
    ii7 = [i for i in al if s.c[i] != big]; n7 = int(s.near[ii7].sum())
    if n7 < 200: P(f'E7: NOT FED  (without {big}: {n7} churches along the cross; the line asks for 200)')
    else:
        e7 = share(s, ii7); r = ranges(lambda ii: share(s, [i for i in ii if s.c[i] != big]) - 0.5, s, ndraw, drop=big)
        P(f'E7: {V(e7 > 0.5 and r[0] > 0)}  (without {big}, which holds {nc[big]} of the {n} churches along the cross: {e7:.3f} of {n7}; less a half {e7 - 0.5:+.3f}, {fmt(r)}; the line asks for more than a half and a low end above it)')
    # ---- with no line
    wn = net(s, al, (OFF, FAR)); r = ranges(lambda ii: net(s, ii, (OFF, FAR)) - 0.5, s, ndraw)
    P(f'no line, the second witness (crosses turned {OFF:.0f} to {FAR:.0f} degrees): the share along the arm nearest east after taking off, arm by arm, the churches that lie as near the mirrored cross: {wn:.3f}; less a half {wn - 0.5:+.3f}, {fmt(r)}; along the true cross {int((s.near & (s.th < FAR)).sum())}, along the mirrored {int((s.nearm & (s.th < FAR)).sum())}')
    wn5 = net(s, al, b3); r5 = ranges(lambda ii: net(s, ii, b3) - 0.5, s, ndraw); P(f'no line, the same where the arm stands {SPLIT:.0f} to {FAR:.0f} degrees from east: {wn5:.3f}; less a half {wn5 - 0.5:+.3f}, {fmt(r5)}')
    P('no line: by how far the arm nearest east stands from east (churches along the cross, share along that arm, the same net of the mirror, the roads\' share):')
    for lo, hi in ((10, 15), (15, 20), (20, 25), (25, 30), (30, 35), (35, 40), (40, 45.01)):
        m = int((s.near & (s.th >= lo) & (s.th < hi)).sum()); P(f'   {lo:.0f} to {min(hi, 45):.0f}: {m} {share(s, al, (lo, hi)):.3f} {net(s, al, (lo, hi)) if hi <= FAR else float("nan"):.3f} {roads(s, al, (lo, hi)):.3f}')
    P('no line: country by country (those with 20 churches or more along the cross): churches, along the cross, share along the arm nearest east, the roads\' share')
    above = 0; tot = 0
    for c, v in sorted(nc.items(), key=lambda x: -x[1]):
        if v >= 20: ec = share(s, s.byc[c]); tot += 1; above += ec > 0.5; P(f'   {c}: {len(s.byc[c])} {v} {ec:.3f} {roads(s, s.byc[c]):.3f}')
    P(f'   above a half in {above} of {tot}')
    P(f'no line: the churches NOT along the cross ({int((~s.near).sum())}): nearer east-west than north-south by the compass {float((np.abs((s.az[~s.near] + 90.0) % 180.0 - 90.0) >= 45.0).mean()):.3f}; nearer the cross\'s arm nearest east than its other arm {float(s.east[~s.near].mean()):.3f}')
    P(f'no line: within {NEAR:.0f} degrees of the compass {float((s.dc <= NEAR).mean()):.3f}; of the cross {float(s.near.mean()):.3f}; of the mirrored cross {float(s.nearm.mean()):.3f}')
def dry(nseed=12):
    """made-up directions for the real churches' fields.  A share g follow their field's cross and take its arm nearest east with chance p; a share k are set on the compass (east-west three times in four)
    with a scatter of 8 degrees; the rest lie anyhow.  World A: g 0.40, p 0.65, k 0.25.  World N (nothing to find): g 0.40, p 0.50, k 0.25.  World K (no followers at all): g 0, k 0.5.
    World S (the choice fades with the turning): p from 0.80 at 10 degrees to 0.50 at 45."""
    G, rows = read(); tally = collections.defaultdict(collections.Counter)
    for w, (g, p, k) in (('A', (0.40, 0.65, 0.25)), ('N', (0.40, 0.50, 0.25)), ('K', (0.0, 0.5, 0.5)), ('S', (0.40, None, 0.25))):
        for sd in range(nseed):
            rng = np.random.default_rng(7000 + 100 * (ord(w) % 17) + sd); made = []
            for c, key, _ in rows:
                tn = G[(c, key)][0]; u = rng.random(); pp = p if p is not None else 0.80 - 0.30 * (abs(tn) - 10.0) / 35.0
                if u < g: az = tn + (90.0 if rng.random() < pp else 0.0) + rng.normal(0, 2.5)
                elif u < g + k: az = (90.0 if rng.random() < 0.75 else 0.0) + rng.normal(0, 8.0)
                else: az = rng.uniform(0, 180)
                made.append((c, key, float(az % 180.0)))
            buf = io.StringIO(); score(G, made, out=buf, ndraw=300); txt = buf.getvalue().split('\n')
            for line in txt:
                if line[:2] in ('E1', 'E2', 'E3', 'E4', 'E5', 'E6', 'E7') and line[2] == ':': tally[w][line[:2] + ' ' + line.split()[1]] += 1
                if line.startswith('no line, the second witness'): tally[w]['witness clear of a half'] += int(float(line.split('range ')[1].split(' to ')[0]) > 0)
                if line.startswith('no line, the same where'): tally[w]['far witness clear of a half'] += int(float(line.split('range ')[1].split(' to ')[0]) > 0)
            if sd == 0: print(f'--- world {w}, first set ---'); print('\n'.join(l[:330] for l in txt if l[:1] == 'E' or l.startswith('gridded') or l.startswith('no line, the')))
    for w in 'ANKS': print(f'world {w} ({nseed} sets): ' + '; '.join(f'{k} {v}' for k, v in sorted(tally[w].items())))
if __name__ == '__main__':
    if sys.argv[1] == 'count':
        G, rows = read(); n = collections.Counter(r[0] for r in rows); print(f'{len(G)} gridded fields outside Italy; {len(rows)} usable churches in {len(set((r[0], r[1]) for r in rows))} of them: ' + ', '.join(f'{c} {v}' for c, v in n.most_common()))
        th = np.array([abs(G[(r[0], r[1])][0]) for r in rows]); print('churches by how far the cross is turned (10-15, 15-20, ... 40-45): ' + ' '.join(str(int(((th >= a) & (th < a + 5.01 * (a == 40) + 5 * (a != 40))).sum())) for a in range(10, 45, 5)))
    elif sys.argv[1] == 'dry': dry(int(sys.argv[2]) if len(sys.argv) > 2 else 12)
    elif sys.argv[1] == 'sealed': G, rows = read(); score(G, rows)
