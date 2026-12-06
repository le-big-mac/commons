# The other unit: is the even spacing near 755 m in Poland, Denmark and Germany the Prussian foresters' 200 rods (753.25 m)?  The scoring of rod/expectations-rod.md.
#   score_rod.py test       self-test on made-up rides with worked answers
#   score_rod.py sealed     reads ~/roman/out/fields/{poland,denmark,germany}.tsv and cuts the roads of the cells it needs from the kept road files (roads only)
# A ROD CELL is a cell that the rule for a Roman field finds when its band is moved to 740-770 m (cross 0.35 or more; best spacing in the band along both arms, or along one
# arm with an evenness of 0.5 or more and 40 km of road along it).  ROD = 3.7662 m (the Prussian rod of 12 feet of 0.313853 m); 200 rods = 753.25 m; 100 rods = 376.62 m.
import sys, os, csv, math, json, subprocess, collections
import numpy as np
RM = os.path.expanduser('~/roman/'); sys.path.insert(0, RM + 'src'); sys.path.insert(0, RM + 'sheet')
import module as M, segs as SG, score_roman as S
ROD = 12 * 0.313853543; U200 = 200 * ROD; U100 = 100 * ROD; BAND = (740.0, 770.0); PBF = os.path.expanduser('~/orient/roads/work/{}-roads.osm.pbf'); W = RM + 'rod/work/'
def cells(country):
    """the rod cells of a country: key (lat*10, lon*10) -> dict(kind 'both'/'one', arm: which arm(s) are in the band, tn: bearing of the arm nearest north, R)"""
    out = {}
    for r in csv.DictReader(open(RM + f'out/fields/{country}.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if float(r['R']) < S.RFLAG: continue
        e = BAND[0] <= float(r['eS']) <= BAND[1]; n = BAND[0] <= float(r['nS']) <= BAND[1]; eT = float(S.fold45(float(r['eT']) - 90.0)); nT = float(S.fold45(float(r['nT']))); k = S.corner_key(float(r['lat0']) + 0.05, float(r['lon0']) + 0.05)
        if e and n: out[k] = dict(kind='both', arms='en', tn=nT + float(S.fold45(eT - nT)) / 2.0, R=float(r['R']))
        elif e and float(r['eA']) >= S.AMIN and float(r['ekm']) >= S.KMMIN: out[k] = dict(kind='one', arms='e', tn=eT, R=float(r['R']))
        elif n and float(r['nA']) >= S.AMIN and float(r['nkm']) >= S.KMMIN: out[k] = dict(kind='one', arms='n', tn=nT, R=float(r['R']))
    return out
def groups(C):
    g = {}
    for k in sorted(C):
        if k in g: continue
        g[k] = len(set(g.values())); todo = [k]
        while todo:
            a = todo.pop()
            for da in (-1, 0, 1):
                for db in (-1, 0, 1):
                    b = (a[0] + da, a[1] + db)
                    if b in C and b not in g and abs(float(S.fold45(C[b]['tn'] - C[a]['tn']))) < 2.0: g[b] = g[k]; todo.append(b)
    return g
def cut(country, boxes):
    """the road stretches of several boxes of one country in one pass: name -> (lat, lon, bearing, length, kind)"""
    os.makedirs(W, exist_ok=True); cfg = {'directory': W, 'extracts': [{'output': f'{nm}.osm.pbf', 'bbox': list(bb)} for nm, bb in boxes.items()]}; json.dump(cfg, open(W + 'cfg.json', 'w'))
    subprocess.run(['osmium', 'extract', '-c', W + 'cfg.json', PBF.format(country), '--overwrite'], check=True, capture_output=True); out = {}
    for nm in boxes:
        subprocess.run(['osmium', 'export', W + f'{nm}.osm.pbf', '-f', 'geojsonseq', '-o', W + f'{nm}.geojsonseq', '--overwrite'], check=True, capture_output=True); A, n = SG.collect(W + f'{nm}.geojsonseq')
        cat = lambda v, t: np.concatenate(v) if v else np.zeros(0, t); out[nm] = (cat(A[0], np.float64), cat(A[1], np.float64), cat(A[2], np.float32).astype(float), cat(A[3], np.float32).astype(float), cat(A[4], np.int8)); os.remove(W + f'{nm}.geojsonseq'); os.remove(W + f'{nm}.osm.pbf')
    return out
def spectrum(x, y, b, L, T):
    """evenness at every frequency of the transform (not only 400 to 1,200 m), for the roads within TOL degrees of bearing T; and the mask of those roads"""
    d = np.abs((b - T + 90.0) % 180.0 - 90.0); m = d <= M.TOL
    if m.sum() < 20: return None, m
    t = math.radians(T); u = x[m] * math.cos(t) - y[m] * math.sin(t); lo = u.min(); nb = int((u.max() - lo) / M.BIN) + 1
    if nb > M.NFFT: return None, m
    h = np.bincount(((u - lo) / M.BIN).astype(int), weights=L[m], minlength=nb) ** M.POW; return np.abs(np.fft.rfft(h, M.NFFT)) / h.sum(), m
def best(x, y, b, L, T0, lo, hi, span=2.0, dt=0.1):
    """the largest evenness at a spacing between lo and hi m, the bearing tried within span degrees of T0: (A, spacing or nan if the top lies at the band's edge, bearing, mask of the roads along the arm)"""
    with np.errstate(divide='ignore'): sp = np.where(M.KF > 0, 1.0 / np.maximum(M.KF, 1e-12), np.inf)
    sel = (sp >= lo) & (sp <= hi); out = (0.0, float('nan'), T0, None)
    for T in np.arange(T0 - span, T0 + span + dt / 2, dt):
        A, m = spectrum(x, y, b, L, T)
        if A is None: continue
        j = int(np.where(sel, A, -1.0).argmax())
        if A[j] > out[0]:
            Sp = float('nan')
            if sel[j - 1] and sel[j + 1]:
                a0, a1, a2 = A[j - 1], A[j], A[j + 1]; den = a0 - 2 * a1 + a2; Sp = 1.0 / (M.KF[j] + (0.5 * (a0 - a2) / den * (M.KF[1] - M.KF[0]) if den < 0 else 0.0))
            out = (float(A[j]), float(Sp), float(T), m)
    return out
def one_cell(z, k, tn):
    """the stretches of one cell from a cut, in metres about its middle"""
    lat, lon, b, L, kd = z; m = (np.floor(lat * 10 + 1e-9).astype(int) == k[0]) & (np.floor(lon * 10 + 1e-9).astype(int) == k[1]); x, y = M.xy(lat[m], lon[m], k[0] / 10.0 + 0.05, k[1] / 10.0 + 0.05); return x, y, b[m], L[m], kd[m]
def score(out=sys.stdout):
    P = lambda *a: print(*a, file=out, flush=True); V = lambda ok: 'HELD' if ok else 'FAILED'
    C = {c: cells(c) for c in ('poland', 'denmark', 'germany')}; P('rod cells (the rule moved to 740-770 m): ' + ', '.join(f'{c} {len(v)} ({sum(1 for q in v.values() if q["kind"] == "both")} by both arms)' for c, v in C.items()))
    # H5: Germany
    G = C['germany']; east = sum(1 for k in G if k[1] >= 110); P(f'H5: {V(len(G) >= 30 and east >= 2 * len(G) / 3)}  (Germany: {len(G)} rod cells, {east} of them east of 11 degrees east; the line asks for 30 or more, two thirds or more of them east of 11)')
    P('no line: Germany\'s rod cells by degree of longitude: ' + ' '.join(f'{lo}:{n}' for lo, n in sorted(collections.Counter(k[1] // 10 for k in G).items())) + '; by degree of latitude: ' + ' '.join(f'{la}:{n}' for la, n in sorted(collections.Counter(k[0] // 10 for k in G).items())))
    # the cuts: every rod cell of the three countries, one pass a country
    Z = {}
    for c in C:
        boxes = {f'{c}-{k[0]}-{k[1]}': (k[1] / 10.0, k[0] / 10.0, k[1] / 10.0 + 0.1, k[0] / 10.0 + 0.1) for k in C[c]}
        for i in range(0, len(boxes), 40):
            part = dict(list(boxes.items())[i:i + 40]); zz = cut(c, part)
            for nm, z in zz.items(): Z[(c, int(nm.split('-')[-2]), int(nm.split('-')[-1]))] = z
    # H1: the other arm of the cells found by one arm
    rows = []; kinds = []
    for c in C:
        for k, v in sorted(C[c].items()):
            x, y, b, L, kd = one_cell(Z[(c, k[0], k[1])], k, v['tn'])
            for arm in 'en':
                T = (v['tn'] + (90.0 if arm == 'e' else 0.0)) % 180.0
                if arm in v['arms']:
                    A, Sp, Tb, m = best(x, y, b, L, T, 700.0, 800.0)
                    if m is not None and m.any(): kinds.append((c, k, float(L[m][kd[m] == 3].sum()), float(L[m].sum()), Sp))
                elif v['kind'] == 'one':
                    A, Sp, Tb, m = best(x, y, b, L, T, 300.0, 500.0); rows.append((c, k, arm, A, Sp))
    inb = [r for r in rows if r[4] == r[4] and 370.0 <= r[4] <= 383.0]; P(f'H1: {V(len(rows) >= 10 and len(inb) >= len(rows) / 2)}  (the other arm of the cells found by one arm, searched from 300 to 500 m: in {len(inb)} of {len(rows)} the best spacing lies between 370 and 383 m (100 rods are {U100:.1f} m); the line asks for half or more of 10 or more; by chance {len(rows) * (1 / 370 - 1 / 383) / (1 / 300 - 1 / 500):.1f})')
    e = np.arange(300.0, 501.0, 10.0); h = np.histogram([r[4] for r in rows if r[4] == r[4]], e)[0]; P('no line: those best spacings in steps of 10 m from 300: ' + ' '.join(f'{int(a)}:{n}' for a, n in zip(e[:-1], h)) + f'; with no top inside 300 to 500 m: {sum(1 for r in rows if r[4] != r[4])}')
    for c in C: P(f'no line: {c}: ' + '; '.join(f'{r[1][0] / 10:.1f}/{r[1][1] / 10:.1f} {r[4]:.1f} (A {r[3]:.2f})' for r in rows if r[0] == c))
    # H3: what kind of road carries the spacing
    tr = sum(q[2] for q in kinds); al = sum(q[3] for q in kinds); nmaj = sum(1 for q in kinds if q[2] >= 0.5 * q[3]); P(f'H3: {V(tr >= 0.7 * al)}  (of the road length along the arms found in the band, {tr / al:.3f} is tracks and paths ({tr / 1000:.0f} of {al / 1000:.0f} km over {len(kinds)} arms; in {nmaj} arms more than half); the line asks for 0.7 or more)')
    for c in C:
        q = [v for v in kinds if v[0] == c]
        if q: P(f'no line: {c}: {sum(v[2] for v in q) / sum(v[3] for v in q):.3f} tracks and paths, {len(q)} arms')
    # H2: grid by grid over all its cells at once
    vals = []; lines = []
    for c in C:
        g = groups(C[c])
        for gi in sorted(set(g.values())):
            ks = sorted(q for q in g if g[q] == gi)
            if len(ks) < 2: continue
            tn = float(np.mean([C[c][q]['tn'] for q in ks])); la0 = (min(q[0] for q in ks) + max(q[0] for q in ks) + 1) / 20.0; lo0 = (min(q[1] for q in ks) + max(q[1] for q in ks) + 1) / 20.0; X, Y, B_, L_ = [], [], [], []
            for q in ks:
                lat, lon, b, L, kd = Z[(c, q[0], q[1])]; m = (np.floor(lat * 10 + 1e-9).astype(int) == q[0]) & (np.floor(lon * 10 + 1e-9).astype(int) == q[1]); x, y = M.xy(lat[m], lon[m], la0, lo0); X.append(x); Y.append(y); B_.append(b[m]); L_.append(L[m])
            x, y, b, L = np.concatenate(X), np.concatenate(Y), np.concatenate(B_), np.concatenate(L_); got = []
            for arm in 'ne':
                A, Sp, Tb, m = best(x, y, b, L, (tn + (90.0 if arm == 'e' else 0.0)) % 180.0, 735.0, 775.0, span=0.6, dt=0.02)
                if Sp == Sp and A >= 0.4: got.append(Sp)
            vals += got; lines.append(f'{c} grid {gi}: {len(ks)} cells about {la0:.1f} north {lo0:.1f} east, bearing {tn:+.1f}: ' + (', '.join(f'{v:.1f}' for v in got) if got else 'no top with an evenness of 0.4 or more inside 735 to 775 m'))
    if len(vals) < 4: P(f'H2: NOT FED  ({len(vals)} spacings from grids of two cells or more; the line asks for four)')
    else:
        mv = float(np.mean(vals)); se = float(np.std(vals, ddof=1) / math.sqrt(len(vals))); P(f'H2: {V(abs(mv - U200) <= 1.5)}  (the {len(vals)} spacings of the grids of two cells or more: mean {mv:.1f} m (s.d. {np.std(vals, ddof=1):.1f}; standard error {se:.1f}); 200 rods are {U200:.2f} m; the difference {mv - U200:+.1f} m, {1000 * (mv - U200) / U200:+.1f} in a thousand; the line asks for 1.5 m or less either way)')
    for l in lines: P('no line: ' + l)
    # H4: the Reichswald by Kleve, where a heritage database says the rides of 1826 are 200 rods ("742 m") apart
    z = cut('germany', {'reichswald': (5.95, 51.71, 6.10, 51.79)})['reichswald']; lat, lon, b, L, kd = z; x, y = M.xy(lat, lon, 51.75, 6.025); h = np.bincount(b.astype(int) % 180, weights=L, minlength=180); R, rho, tot = M.SR.grain(h)
    tn = float(S.fold45(-rho)); got = []
    for arm in 'ne':
        A, Sp, Tb, m = best(x, y, b, L, (tn + (90.0 if arm == 'e' else 0.0)) % 180.0, 700.0, 800.0); got.append((arm, A, Sp))
    ok = [v for v in got if v[2] == v[2]]; P(f'H4: {"NOT FED" if not ok else V(any(750.0 <= v[2] <= 756.5 for v in ok) and not any(739.0 <= v[2] <= 745.0 for v in ok))}  (the Reichswald box, 51.71 to 51.79 north, 5.95 to 6.10 east, {tot / 1000:.0f} km of road, cross {R:.2f} at bearing {tn:+.1f}: best spacing between 700 and 800 m along the arm nearest north {got[0][2]:.1f} m (A {got[0][1]:.2f}), nearest east {got[1][2]:.1f} m (A {got[1][1]:.2f}); the line asks for one of them within 750 to 756.5 m and neither within 739 to 745)')
def test():
    rng = np.random.default_rng(3); ok = True
    def rides(T, places, length=9000.0, step=30.0):
        t = math.radians(T); X, Y, B, LL = [], [], [], []
        for u0 in places:
            s = np.arange(-length / 2, length / 2, step) + step / 2; X.append(u0 * math.cos(t) + s * math.sin(t)); Y.append(-u0 * math.sin(t) + s * math.cos(t)); B.append(np.full(len(s), T % 180.0)); LL.append(np.full(len(s), step))
        return [np.concatenate(v) for v in (X, Y, B, LL)]
    a = rides(20.0, np.arange(-4500, 4501, U200)); c = rides(110.0, np.arange(-4500, 4501, U100)); x, y, b, L = [np.concatenate([p, q]) for p, q in zip(a, c)]
    A1, S1, T1, m1 = best(x, y, b, L, 20.0, 700.0, 800.0); A2, S2, T2, m2 = best(x, y, b, L, 110.0, 300.0, 500.0); t1 = abs(S1 - U200) < 1.0 and abs(S2 - U100) < 1.0; ok &= t1
    print(f'1 rides 200 rods apart one way and 100 the other: {S1:.1f} and {S2:.1f} m (worked: {U200:.1f} and {U100:.1f}): {"ok" if t1 else "WRONG"}')
    A3, S3, T3, m3 = best(x, y, b, L, 20.0, 300.0, 500.0); t3 = abs(S3 - U100) < 1.5 or S3 != S3; print(f'2 the rides 200 rods apart, searched from 300 to 500 m: {S3:.1f} m (worked: their half, {U100:.1f}, since rides 753 m apart also repeat every 377; this is why the line is asked of the OTHER arm only): {"ok" if abs(S3 - U100) < 1.5 else "WRONG"}'); ok &= abs(S3 - U100) < 1.5
    a = rides(20.0, np.arange(-4500, 4501, 742.0)); A4, S4, T4, m4 = best(*a, 20.0, 700.0, 800.0); t4 = abs(S4 - 742.0) < 1.0; ok &= t4; print(f'3 rides 742 m apart are read as {S4:.1f} m (worked: 742.0): {"ok" if t4 else "WRONG"}')
    C = {(513, 150): dict(tn=-16.8), (513, 151): dict(tn=-15.4), (513, 153): dict(tn=-16.0), (520, 150): dict(tn=-16.5)}; g = groups(C); t5 = g[(513, 150)] == g[(513, 151)] and g[(513, 153)] != g[(513, 150)] and g[(520, 150)] != g[(513, 150)]; ok &= t5; print(f'4 cells that touch and keep one bearing are one grid, others not: {"ok" if t5 else "WRONG"}')
    print('ALL OK' if ok else 'SOMETHING IS WRONG')
if __name__ == '__main__':
    if sys.argv[1] == 'test': test()
    elif sys.argv[1] == 'sealed': score()
    elif sys.argv[1] == 'plumb':          # the cutting of cells tried on two Danish cells: counts only, no spacing
        C = cells('denmark'); ks = sorted(C)[:2]; z = cut('denmark', {f'denmark-{k[0]}-{k[1]}': (k[1] / 10.0, k[0] / 10.0, k[1] / 10.0 + 0.1, k[0] / 10.0 + 0.1) for k in ks})
        for k in ks: x, y, b, L, kd = one_cell(z[f'denmark-{k[0]}-{k[1]}'], k, C[k]['tn']); print(f'cell {k[0] / 10:.1f}/{k[1] / 10:.1f}: {len(L)} stretches, {L.sum() / 1000:.0f} km, kinds {np.bincount(kd, minlength=4).tolist()}; x from {x.min():.0f} to {x.max():.0f} m, y from {y.min():.0f} to {y.max():.0f} m')
