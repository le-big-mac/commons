#!/usr/bin/env python3
# An addendum to the ninth sheet (7 December 2026): the outlines that stand a little OFF an arm of the grid.  On which side?
#   score_bld2.py sealed      the churches and the matched buildings of the 21 fields (the ninth sheet's own tables, functions and box)
#   score_bld2.py dry [N]     the same with made-up buildings that lie anyhow, and with made-up buildings that follow the compass in one grid
# For each arm: the outlines more than LO and at most HI degrees from it; "toward the compass point" = turned from the arm toward true east (for the arm nearest
# east) or true north (for the arm nearest north).  The reckoning is the Roman sheet's own (score_roman.py, R6; after/look1.py, B).
import sys, os, math, collections, io
import numpy as np
RM = os.path.expanduser('~/roman/'); sys.path.insert(0, RM + 'bld')
import score_bld as B
LO, HI = 6.0, 15.0; BAND = (0.45, 0.55); SEED = 20261210; NDRAW = 2000; MINW = 10
def sides(s, off):
    """for a Set: which outlines stand in the window about the arm at grid bearing + off, and which of those are turned toward the compass point"""
    raw = (s.az - (s.tn + off) + 90.0) % 180.0 - 90.0; t = -np.sign(s.tn) * raw
    return (np.abs(raw) > LO) & (np.abs(raw) <= HI), t > 0
def share(win, tow, ii):
    jj = [i for i in ii if win[i]]; return float(tow[jj].mean()) if len(jj) else float('nan')
def ranges(stat, C, M, ndraw):
    def draw(units, cby, bby, seed):
        rng = np.random.default_rng(seed); u = sorted(units); ds = []
        for _ in range(ndraw):
            pick = [u[i] for i in rng.integers(0, len(u), len(u))]; v = stat([i for q in pick for i in cby.get(q, [])], [i for q in pick for i in bby.get(q, [])])
            if v is not None and not math.isnan(v): ds.append(v)
        return (float('nan'), float('nan')) if len(ds) < ndraw // 2 else tuple(float(x) for x in np.percentile(ds, [2.5, 97.5]))
    a = draw(set(C.byf) | set(M.byf), C.byf, M.byf, SEED); b = draw(set(C.byg) | set(M.byg), C.byg, M.byg, SEED + 1)
    return min(a[0], b[0]), max(a[1], b[1]), a, b
def weighted(C, M, T, cw, ct, mw, mt, ndraw):
    """the churches' share less the buildings' share weighted to the churches' fields (weights: the field's churches in the window); a field with fewer than MINW buildings in the window is left out of both sides"""
    n = []; x = []; sb = []; gg = []; left = 0
    for q in sorted(T):
        ci = [i for i in C.byf.get(q, []) if cw[i]]; bi = [j for j in M.byf.get(q, []) if mw[j]]
        if not ci: continue
        if len(bi) < MINW: left += 1; continue
        n.append(len(ci)); x.append(float(ct[ci].sum())); sb.append(float(mt[bi].mean())); gg.append(T[q][1])
    if not n: return (float('nan'),) * 5 + (0, left)
    n = np.array(n, float); x = np.array(x); sb = np.array(sb); gg = np.array(gg); d = lambda w: float(((x - n * sb) * w).sum() / (n * w).sum()) if (n * w).sum() > 0 else float('nan')
    rng = np.random.default_rng(SEED + 2); ds = [d(np.bincount(rng.integers(0, len(n), len(n)), minlength=len(n))) for _ in range(ndraw)]; a = np.nanpercentile(ds, [2.5, 97.5]); ug = sorted(set(gg)); ds = []
    for _ in range(ndraw):
        w = np.zeros(len(n))
        for g in rng.integers(0, len(ug), len(ug)): w += (gg == ug[g])
        ds.append(d(w))
    b = np.nanpercentile(ds, [2.5, 97.5])
    return float(x.sum() / n.sum()), float((n * sb).sum() / n.sum()), d(np.ones(len(n))), float(min(a[0], b[0])), float(max(a[1], b[1])), len(n), left
def score(T, crows, brows, out=sys.stdout, ndraw=NDRAW):
    P = lambda *a: print(*a, file=out); V = lambda ok: 'HELD' if ok else 'FAILED'
    C = B.Set(crows, T); A = B.Set(brows, T); alo, ahi = np.percentile(C.area, [B.PLO, B.PHI]); elo, ehi = np.percentile(C.el, [B.PLO, B.PHI])
    M = A.sub((A.area >= alo) & (A.area <= ahi) & (A.el >= elo) & (A.el <= ehi)); allc = list(range(len(C))); allm = list(range(len(M)))
    P(f'churches {len(C)}; matched buildings {len(M)}; the window: more than {LO:.0f} and at most {HI:.0f} degrees from an arm')
    res = {}
    for arm, off in (('east', 90.0), ('north', 0.0)):
        cw, ct = sides(C, off); mw, mt = sides(M, off); sc = share(cw, ct, allc); sm = share(mw, mt, allm)
        lo, hi, a, b = ranges(lambda ci, bi: B.less(share(cw, ct, ci), share(mw, mt, bi)), C, M, ndraw); lob, hib, ab, bb = ranges(lambda ci, bi: share(mw, mt, bi), C, M, ndraw)
        w = weighted(C, M, T, cw, ct, mw, mt, ndraw); res[arm] = (sc, sm, sc - sm, lo, hi, w, int(cw.sum()), int(ct[cw].sum()), int(mw.sum()), int(mt[mw].sum()), lob, hib)
        if arm == 'east':
            fed = int(cw.sum()) >= 40 and int(mw.sum()) >= 300
            P(f'C1: {V(BAND[0] <= sm <= BAND[1]) if fed else "NOT FED"}  (of the {int(mw.sum())} matched buildings in the window about the arm nearest east, {int(mt[mw].sum())} are turned toward true east: {sm:.3f}, range {lob:.3f} to {hib:.3f}; the line asks for {BAND[0]:.2f} to {BAND[1]:.2f})')
            P(f'C2: {V(sc - sm > 0 and lo > 0) if fed else "NOT FED"}  (turned toward true east: churches {int(ct[cw].sum())} of {int(cw.sum())}, {sc:.3f}; matched buildings {sm:.3f}; churches less buildings {sc - sm:+.3f}, range {lo:+.3f} to {hi:+.3f}: fields {a[0]:+.3f} to {a[1]:+.3f}, grids {b[0]:+.3f} to {b[1]:+.3f}; the line asks for more than 0 and a low end above 0)')
            wv = w[2] > 0 and w[3] > 0
            P(f'no line: the same weighted to the churches\' fields: churches {w[0]:.3f}, matched buildings {w[1]:.3f}; churches less buildings {w[2]:+.3f}, range {w[3]:+.3f} to {w[4]:+.3f} ({w[5]} fields; {w[6]} left out for fewer than {MINW} matched buildings in the window); by this figure C2 would have {"held" if wv else "failed"}: {"the same verdict" if wv == (sc - sm > 0 and lo > 0) else "ANOTHER VERDICT than the pooled one"}')
        else:
            P(f'no line, the mirror (the window about the arm nearest north; turned toward true north): churches {int(ct[cw].sum())} of {int(cw.sum())}, {sc:.3f}; matched buildings {int(mt[mw].sum())} of {int(mw.sum())}, {sm:.3f}; churches less buildings {sc - sm:+.3f}, range {lo:+.3f} to {hi:+.3f}; weighted to the churches\' fields {w[2]:+.3f}, range {w[3]:+.3f} to {w[4]:+.3f}')
    P('no line: grid by grid, the window about the arm nearest east (churches | matched buildings): in the window, share turned toward true east')
    cw, ct = sides(C, 90.0); mw, mt = sides(M, 90.0)
    for g in sorted(set(v[1] for v in T.values())):
        ci = C.byg.get(g, []); bi = M.byg.get(g, []); P(f'   grid {g} (bearing {np.mean([v[0] for v in T.values() if v[1] == g]):+.1f}): {int(cw[ci].sum()) if len(ci) else 0} {share(cw, ct, ci):.3f} | {int(mw[bi].sum()) if len(bi) else 0} {share(mw, mt, bi):.3f}')
    P('no line: the matched buildings in the window about the arm nearest east, by what the map calls them (the five commonest): in the window, share turned toward true east')
    for t, nt in collections.Counter(M.tag[i] for i in allm if mw[i]).most_common(5):
        ii = [i for i in allm if M.tag[i] == t]; P(f'   {t}: {int(mw[ii].sum())} {share(mw, mt, ii):.3f}')
    return res
def dry(nseed=12):
    T = B.the_fields(); crows = B.church_rows(T); C = B.Set(crows, T); alo, ahi = np.percentile(C.area, [B.PLO, B.PHI]); elo, ehi = np.percentile(C.el, [B.PLO, B.PHI]); keys = sorted(T); tally = collections.defaultdict(collections.Counter)
    for w in ('anyhow', 'compass in grid 7'):
        for sd in range(nseed):
            rng = np.random.default_rng(5000 + sd + (100 if w != 'anyhow' else 0)); rows = []
            for k in keys:
                tn, g = T[k]
                for _ in range(int(rng.integers(600, 2400)) * (8 if rng.random() < 0.2 else 1)):
                    u = rng.random()
                    if u < 0.5: az = (tn + (90.0 if rng.random() < 0.5 else 0.0) + rng.normal(0, 2.0)) % 180.0
                    elif w != 'anyhow' and g == 7 and u < 0.7: az = ((90.0 if rng.random() < 0.5 else 0.0) + rng.normal(0, 2.0)) % 180.0
                    else: az = rng.uniform(0, 180)
                    rows.append((k, float(az), float(rng.uniform(alo, ahi)), float(rng.uniform(elo, ehi)), 'yes'))
            buf = io.StringIO(); score(T, crows, rows, out=buf, ndraw=300); txt = buf.getvalue().split('\n')
            for line in txt:
                if line[:3] in ('C1:', 'C2:'): tally[w][line[:2] + ' ' + line.split()[1]] += 1
                if 'by this figure C2 would have' in line: tally[w]['weighted C2 ' + line.split('would have ')[1].split(':')[0]] += 1
            if sd == 0: print(f'--- made-up buildings: {w}; first set ---'); print('\n'.join(l for l in txt if l[:1] == 'C' or l.startswith('churches') or 'weighted' in l or 'mirror' in l))
    for w in tally: print(f'made-up buildings, {w} ({nseed} sets): ' + '; '.join(f'{k} {v}' for k, v in sorted(tally[w].items())))
if __name__ == '__main__':
    if sys.argv[1] == 'dry': dry(int(sys.argv[2]) if len(sys.argv) > 2 else 12)
    elif sys.argv[1] == 'sealed':
        T = B.the_fields(); crows = B.church_rows(T); brows, counts, perfield, nrows = B.building_rows(T, RM + 'bld/out/'); score(T, crows, brows)
