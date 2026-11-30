# Referee's tests of the columns of Theorem A20 by exact counts (cnt20c.py) against the
# referee's own table (rows20c.py, which was compared with the text's table: 44 rows equal).
# modes:  built SEED SECONDS      random built multisets with 3-trees, every one of the 44 first splits
#         climbII SEED SECONDS    climbs for |II| (rows with an odd class) and |S'| (three even classes); 3 || n or 9 || n
#         climbIII SEED SECONDS   climbs for |III \ F_0|, every row with two or three classes
import sys, time, random
import numpy as np
import cnt20c as C
import rows20c as R

T = R.table(); PARTS = R.partitions20()
FAILS = []

def crt(a, pa, r, m):
    """the element of Z_(pa*m) that is a modulo pa and r modulo m (pa, m coprime)"""
    if m == 1: return a % pa
    inv = pow(pa, -1, m)
    return (a + pa * (((r - a) * inv) % m)) % (pa * m)

def check(B, n, P, st, full):
    sizes = P['sizes']; row = T[sizes]; f = []
    if not P['lowlevel_ok']: f.append('a level below the split level is not the level of its part prime to 3')
    if full and P['Nprime'] > 2178: f.append('Nprime')
    if len(sizes) == 2 and full and not P['II_in_N']: f.append('two classes: II outside F_0 not in N')
    if len(sizes) == 1 or sizes == (19, 1):
        if P['II'] or P['III']: f.append('(R1)')
    if len(sizes) == 3 and sizes[2] == 1 and P['III'] != 0: f.append('(R5): III is not empty')   # added after the first two runs
    if len(sizes) == 3:
        if all(r % 2 == 0 for r in sizes):
            if P['E'] != row['E'] or P['E_in_II'] is False or P['F1_at_3'] is False: f.append('(R4) E')
            if P['Sprime'] > row['II']: f.append('(R4) Sprime')
            x, y, z = sizes
            def t(a, b, c): return R.NP[a + b] * R.NP[a + c] / 2
            def u(a, b, c): return min(t(a, b, c), R.NP[a + b] * R.M(c), R.NP[a + c] * R.M(b))
            ts = [t(x, y, z), t(y, x, z), t(z, x, y)]; us = [u(x, y, z), u(y, x, z), u(z, x, y)]
            for k in range(3):
                if P['S_oddone'][k] > ts[k]: f.append('(R4) t')
                if P['S_exact'][k] > us[k]: f.append('(R4) u')
            if P['S_alldiff'] > min(ts): f.append('(R4) all sums differ')
            # added after the first two runs: the referee's sharpened (R4), and the partition of S' by the pattern of the sums
            if P['Sprime'] != sum(P['S_exact']) + P['S_alldiff']: f.append('partition of S\'')
            if any(P['S_oddone'][k] != P['S_exact'][k] + P['S_alldiff'] for k in range(3)): f.append('odd one out')
            if P['Sprime'] > min(ts[k] + sum(us) - us[k] for k in range(3)): f.append('sharpened (R4)')
            key = 'Sprime'
        else:
            if P['II'] > row['II']: f.append('(R5)/(R6) II')
            key = 'II'
        st['IIo'] = max(st.get('IIo', (-1,)), (P[key], n, tuple(B)))
    if P['III_out'] > row['III']: f.append('III')
    if full and P['bad_out'] > row['row']: f.append('row')
    st['n'] = st.get('n', 0) + 1
    st['III'] = max(st.get('III', (-1,)), (P['III_out'], n, tuple(B)))
    if P['III_out'] > 0: st['nIII'] = st.get('nIII', 0) + 1
    if len(sizes) == 3 and P[key] > 0: st['nII'] = st.get('nII', 0) + 1
    if full:
        st['N'] = max(st.get('N', (-1,)), (P['Nprime'], n))
        st['tot'] = max(st.get('tot', (-1,)), (P['bad_out'], n, tuple(B)))
        if P['bad'] > 219190: f.append('ABOVE 219190')
    if f:
        FAILS.append((f, n, list(B), {k: v for k, v in P.items() if k != 'classes'}))
        print('FAILURE', f, n, list(B), flush=True)

def splits_of(r, good):
    out = []
    for a in range(r, 0, -1):
        for b in range(min(a, r - a), 0, -1):
            c = r - a - b
            if c > b: continue
            p = (a, b) if c == 0 else (a, b, c)
            if good:
                if r % 2 == 1 and not (len(p) == 3 and all(v % 2 for v in p)): continue
                if r % 2 == 0 and not all(v % 2 == 0 for v in p): continue
            out.append(p)
    return out

def tree_digits(r, levels, rnd, good, pstay):
    if levels == 0: return [()] * r
    sp = splits_of(r, good and rnd.random() < 0.85) if r > 1 else []
    if not sp or rnd.random() < pstay:
        d = rnd.randrange(3)
        return [(d,) + t for t in tree_digits(r, levels - 1, rnd, good, pstay)]
    parts = rnd.choice(sp); digs = rnd.sample(range(3), len(parts)); out = []
    for d, pr in zip(digs, parts):
        out += [(d,) + t for t in tree_digits(pr, levels - 1, rnd, good, pstay)]
    return out

def design_class(size, c, p, rnd):
    ks = [k for k in range(-4, 5) if sum(abs(ci + k) for ci in c) <= size and (size - sum(abs(ci + k) for ci in c)) % 2 == 0]
    if not ks: return None
    k = rnd.choice(ks); res = []
    for r, ci in enumerate(c): res += [r] * abs(ci + k)
    while len(res) < size:
        r = rnd.randrange(p) if (rnd.random() < 0.4 or not res) else rnd.choice(res)
        res += [r, r]
    rnd.shuffle(res)
    return res

def designed_residues(sizes, p, rnd):
    """residues modulo p for the classes such that some signing has equal slices at the p-th roots"""
    for _ in range(200):
        c = [0] * p
        if 1 in sizes: c[0] = 1
        else:
            for _k in range(rnd.choice([0, 1, 1, 2])): c[rnd.randrange(p)] += rnd.choice([1, 1, -1])
        res = [design_class(s, c, p, rnd) for s in sizes]
        if all(r is not None for r in res): return res
    return None

def build(sizes, k, j0, m, rnd, resmode, good=True, pstay=0.3):
    """twenty elements of Z_(3^k * m) with the first split `sizes` at level j0"""
    n = 3 ** k * m
    cd = rnd.sample(range(3), len(sizes)) if len(sizes) > 1 else [0]
    base = rnd.randrange(3 ** (j0 - 1)) if j0 > 1 else 0
    res = None
    if resmode == 'designed' and m > 1:
        ps = [p for p in C.factorize(m)]
        p = rnd.choice(ps)
        dr = designed_residues(sizes, p, rnd)
        if dr is not None:
            other = m // p
            res = [[crt(r, p, rnd.choice([0, 0, 0, 1]) if other > 1 and rnd.random() < 0.3 else 0, other) for r in cl] for cl in dr]
    B = []
    for t, s in enumerate(sizes):
        if len(sizes) == 1:
            digs = tree_digits(s, k, rnd, good, 1.0)   # (20): no split at any level
            lows = [sum(d * 3 ** i for i, d in enumerate(dg)) for dg in digs]
        else:
            digs = tree_digits(s, k - j0, rnd, good, pstay)
            lows = [base + cd[t] * 3 ** (j0 - 1) + sum(d * 3 ** (j0 + i) for i, d in enumerate(dg)) for dg in digs]
        if res is not None: rs = res[t]
        elif m == 1 or resmode == 'zero': rs = [0] * s
        else:
            pal = [rnd.randrange(m) for _ in range(rnd.choice([1, 2, 2, 3, 5]))]
            rs = []
            while len(rs) < s:
                r = rnd.choice(pal); rs += [r, r] if rnd.random() < 0.8 else [r]
            rs = rs[:s]
        B += [crt(a, 3 ** k, r, m) for a, r in zip(lows, rs)]
    rnd.shuffle(B)
    return n, B

def report(stats, cols, title):
    print(title)
    print('| first split | multisets | with II (or S\') not empty | II other: met / column | with III outside F_0 | III: met / column | N\': met | outside F_0: met / row |')
    for p in PARTS:
        st = stats.get(p)
        if not st: print('|', p, '| 0 |'); continue
        print('|', p, '|', st['n'], '|', st.get('nII', 0), '|', (str(st['IIo'][0]) if 'IIo' in st else '-'), '/', T[p]['II'], '|', st.get('nIII', 0), '|', st['III'][0], '/', T[p]['III'],
              '|', (st['N'][0] if 'N' in st else '-'), '|', (st['tot'][0] if 'tot' in st else '-'), '/', T[p]['row'], '|')
    print('the multisets of the largest values:')
    for p in PARTS:
        st = stats.get(p)
        if st:
            for kk in cols:
                if kk in st and st[kk][0] > 0: print('  ', p, kk, st[kk])

def main():
    mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rnd = random.Random(seed); t0 = time.time(); stats = {}
    if mode == 'built':
        MODS = [(2, 1, 35), (3, 1, 5), (3, 1, 35), (4, 1, 35), (3, 2, 35), (3, 2, 5), (2, 1, 55), (2, 1, 65), (3, 1, 7), (2, 1, 77), (3, 2, 1), (4, 1, 1), (2, 1, 91), (3, 1, 11), (3, 1, 13)]
        it = 0
        while time.time() - t0 < secs:
            p = PARTS[it % len(PARTS)]; it += 1
            k, j0, m = rnd.choice(MODS)
            n, B = build(p, k, j0, m, rnd, rnd.choice(['designed', 'designed', 'zero', 'palette']), good=rnd.random() < 0.85, pstay=rnd.choice([0.1, 0.3, 0.5]))
            P = C.pieces(B, n)
            if P['sizes'] != p or P['j0'] != (j0 if len(p) > 1 else None): FAILS.append(('builder', p, n, B)); print('BUILDER', p, P['sizes'], n, B); continue
            check(B, n, P, stats.setdefault(p, {}), True)
        report(stats, ('IIo', 'III', 'tot'), 'mode built, seed %d: %d multisets in %d seconds' % (seed, sum(s['n'] for s in stats.values()), time.time() - t0))
    elif mode in ('climbII', 'climbIII'):
        rows = [p for p in PARTS if len(p) == 3] if mode == 'climbII' else [p for p in PARTS if len(p) >= 2 and p != (19, 1)]
        if mode == 'climbII': MODS = [(1, 1, 5), (1, 1, 5), (1, 1, 7), (1, 1, 35), (2, 2, 5), (1, 1, 11), (1, 1, 13), (1, 1, 55), (2, 2, 7)]
        else: MODS = [(3, 1, 1), (4, 1, 1), (4, 2, 1), (3, 1, 5), (5, 1, 1), (3, 1, 7), (4, 1, 5)]
        want = ('II',) if mode == 'climbII' else ('III',)
        per = secs / len(rows); starts = {}
        rounds = 3
        for rd in range(rounds):
            for p in rows:
                tr = time.time(); st = stats.setdefault(p, {})
                even3 = len(p) == 3 and all(r % 2 == 0 for r in p)
                key = ('Sprime' if even3 else 'II') if mode == 'climbII' else 'III_out'
                while time.time() - tr < per / rounds:
                    k, j0, m = rnd.choice(MODS)
                    n, B = build(p, k, j0, m, rnd, 'designed' if mode == 'climbII' else rnd.choice(['zero', 'zero', 'palette']), good=True, pstay=rnd.choice([0.0, 0.2, 0.4]))
                    P = C.pieces(B, n, want)
                    assert P['sizes'] == p and P['j0'] == j0
                    check(B, n, P, st, False); cur = P[key]; starts[p] = starts.get(p, 0) + 1
                    q3 = 3 ** k; stale = 0
                    while stale < 60 and time.time() - tr < per / rounds:
                        B2 = list(B); i = rnd.randrange(20)
                        a, r = B2[i] % q3, B2[i] % m
                        if mode == 'climbII' or (m > 1 and rnd.random() < 0.25):
                            r = rnd.randrange(m) if rnd.random() < 0.5 else B2[rnd.randrange(20)] % m
                        else:
                            if rnd.random() < 0.5:
                                lev = rnd.randrange(j0, k); a = (a + rnd.choice([1, 2]) * 3 ** lev) % q3
                            else:
                                same = [b for b in B2 if b % 3 ** j0 == a % 3 ** j0]; a = rnd.choice(same) % q3
                        B2[i] = crt(a, q3, r, m)
                        if B2[i] == B[i]: continue
                        P2 = C.pieces(B2, n, want)
                        if P2['sizes'] != p or P2['j0'] != j0: continue
                        check(B2, n, P2, st, False)
                        if P2[key] >= cur:
                            stale = 0 if P2[key] > cur else stale + 1
                            B, cur = B2, P2[key]
                        else: stale += 1
        report(stats, ('IIo',) if mode == 'climbII' else ('III',), 'mode %s, seed %d: %d multisets in %d seconds; starts per row: %s' % (mode, seed, sum(s['n'] for s in stats.values()), time.time() - t0, sorted(set(starts.values()))))
    print('FAILURES:', len(FAILS))
    for f in FAILS: print('  ', f)

main()
