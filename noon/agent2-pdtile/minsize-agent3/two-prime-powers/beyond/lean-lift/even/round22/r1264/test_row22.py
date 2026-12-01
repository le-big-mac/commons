r"""R1264, test of Theorem R1264 and its lemmas on multisets of twenty-two elements with 3-split (12,6,4).
Counter: exactn.py (another instance's; integers; every signing, every divisor).  For every multiset B, ASSERTED:
 (a) the cover Bad(B) \ F_0 = E u S' u III° u N'(B) (as sets), |E| = 100980, E inside II;
 (b) |III°| <= 6 * (pairs of the proof's set for the classes X, Y: t_pairs22.pairs) <= 6 * (number of the case) <= 18672,
     with every assertion of t_pairs22.check on (X, Y);
 (c) Lemma B22 (1): |S'| <= W+(A) + |N'(A')|, A = X u Z, A' = X u Y, with W+(A) summed over the exact set N'(A);
     every signing of S' is of kind (a), (b1) or (b2) (checked through the three counts);
 (d) |N'(Y u Z)| <= 2, |N'(A)| <= 136, |N'(A')| <= 544, W+(A) <= 2478, |N'(B)| <= 8206 (7998 is not asserted: no test of 'heavy' here);
 (e) the row: |Bad(B) \ F_0| <= 100980 + 18672 + 3022 + 8206 = 130880.
usage: test_row22.py SEED SECONDS [named]"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
import t_pairs22 as tp
W6 = {0: 20, 2: 15, -2: 15, 4: 6, -4: 6}
def sigma_bits(m, idxs):
    s = np.zeros(1 << m, dtype=np.int8); ar = np.arange(1 << m, dtype=np.int64)
    for i in idxs: s += (1 - 2 * ((ar >> i) & 1)).astype(np.int8)
    return s
def nprime(A, n):
    """boolean array over the signings of A: bad at some divisor prime to 3, sum not 0"""
    ds = [d for d in exactn.divisors(n) if d % 3]
    tot, first, bad, sets = exactn.count(A, n, want_sets=True, ds=ds)
    F0 = np.zeros(1 << len(A), dtype=bool)
    if 1 in sets: F0[sets[1]] = True
    return bad & ~F0
def check(B, n, stats, name=''):
    m = len(B); assert m == 22
    j0, cls = tp.split(B, n); assert tuple(len(c) for c in cls) == (12, 6, 4), [len(c) for c in cls]
    tot, first, bad, sets = exactn.count(B, n, want_sets=True)
    N = 1 << m
    F0 = np.zeros(N, dtype=bool); F0[sets[1]] = True
    Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool); III = np.zeros(N, dtype=bool)
    for d, idx in sets.items():
        v = tp.v3(d)
        if v < j0: Np[idx] = True                 # v < j0: bad at d iff bad at the part prime to 3 (Lemma T); none for j0 = 1 except 3 not | d
        elif v == j0: II[idx] = True
        else: III[idx] = True
    assert all(d % 3 for d in sets if tp.v3(d) < j0) or j0 > 1
    Np &= ~F0
    sg = [sigma_bits(m, c) for c in cls]
    eq = (sg[0] == sg[1]) & (sg[1] == sg[2])
    E = eq & ~F0
    assert int(E.sum()) == 100980 and not (E & ~II).any()
    Sp = II & ~F0 & ~eq
    III0 = III & ~F0 & ~Np
    out = bad & ~F0
    assert (out == (E | Sp | III0 | Np)).all()
    X = [B[i] for i in cls[0]]; Y = [B[i] for i in cls[1]]; Z = [B[i] for i in cls[2]]
    # (b)
    bx = tp.bad_all(X, n); by = tp.bad_all(Y, n); fx = tp.facts(X, n, bx); fy = tp.facts(Y, n, by)
    st2 = {}
    c, case = tp.check(X, Y, n, st2); num = st2[case][1]
    nIII0 = int(III0.sum())
    assert nIII0 <= 6 * c <= 6 * num <= 18672, (B, n, nIII0, c, case, num)
    # (c), (d)
    A = X + Z; NA = nprime(A, n)
    sZ = sigma_bits(16, range(12, 16)).astype(np.int64)
    idx = np.nonzero(NA)[0]
    Wplus = sum(W6[int(-sZ[i])] + 1 for i in idx)
    NA2 = int(nprime(X + Y, n).sum()); NYZ = int(nprime(Y + Z, n).sum())
    nSp = int(Sp.sum()); nNp = int(Np.sum()); nout = int(out.sum())
    assert NYZ <= 2 and len(idx) <= 136 and NA2 <= 544 and Wplus <= 2478, (B, n, NYZ, len(idx), NA2, Wplus)
    assert nSp <= Wplus + NA2, (B, n, nSp, Wplus, NA2)
    # ---- after the two referees' reports: assertions of the statements added then ----
    assert Wplus <= 2216 and nSp <= 2760 and nout <= 130618, (B, n, Wplus, nSp, nout)       # Lemma B22+ (the second referee's item 3)
    if NYZ == 0: assert nSp <= Wplus - len(idx), (B, n, nSp, Wplus, len(idx))                 # Remark B4: then only kind (a), with the weights w
    numplus = 2 * (924 + fx['Np']) + fy['Zge'] * fx['Ostar'] + min(2, fy['Zge']) * fx['Np']
    if case.startswith('C2a'): assert nIII0 <= 6 * numplus <= 18288, (B, n, nIII0, numplus)    # Lemma A22+ (the first referee's E3 (i))
    if nIII0 > 18432: assert case.startswith('C2b (8,2,2)') and fx['IIout'] > 112, (B, n, nIII0, case)
    assert tp.v3(n) - j0 > 1 or nIII0 <= 15600, (B, n, nIII0)                                  # Remark E2 (1)
    assert tp.v3(n) - j0 > 2 or nIII0 <= 18192, (B, n, nIII0)                                  # Remark E2 (2)
    assert nNp <= 8206 and nout <= 130880, (B, n, nNp, nout)
    for key, val in (('III0', nIII0), ('Sp', nSp), ('Np', nNp), ('Sp+Np', int((Sp | Np).sum())), ('out', nout), ('Wplus', Wplus), ('N\'(A)', len(idx)), ('N\'(A\')', NA2), ('Sp minus bound', nSp - Wplus - NA2)):
        if key not in stats or val > stats[key][0]: stats[key] = (val, n, sorted(B), nout, nIII0, nSp, nNp, case)
    stats['n'] = stats.get('n', 0) + 1
    stats.setdefault('cases', {}); stats['cases'][case] = max(stats['cases'].get(case, (0, 0)), (nIII0, 6 * num))
    if name:
        print('%s: Z_%d %s\n   bad %d, outside F_0 %d = E 100980 + III° %d + S\' %d + N\' %d (S\' and N\' share %d) | pairs %d, case %s (number %d) | W+(A) %d, |N\'(A)| %d, |N\'(A\')| %d, |N\'(Y u Z)| %d | modulo 5: %s, 7: %s' % (
            name, n, sorted(B), tot, nout, nIII0, nSp, nNp, int((Sp & Np).sum()), c, case, num, Wplus, len(idx), NA2, NYZ,
            tp.lib20.classes(B, 5) if n % 5 == 0 else '-', tp.lib20.classes(B, 7) if n % 7 == 0 else '-'), flush=True)
    return nout
def build(rng, K, m):
    """3-adic residues c + 3*t (t on K levels) for X (c = 0), Y (c = 1), Z (c = 2); residues modulo m by the distinct 3-adic residue"""
    def cls(size, pairs):
        while True:
            t = tp.digits(rng, size, K, pairs)
            return t
    r = rng.random()
    X = cls(12, r < 0.85); Y = cls(6, r < 0.9)
    yk = rng.random()
    if yk < 0.6:
        base = 3 ** (rng.randint(1, K) - 1); Y = [g * base for g in rng.sample(range(3), 3) for _ in (0, 1)]
    Z = [0] * 4 if rng.random() < 0.6 else cls(4, True)
    res3 = [3 * t for t in X] + [3 * t + 1 for t in Y] + [3 * t + 2 for t in Z]
    if m == 1: return res3
    key = sorted(set(res3)); mp = {}
    kind = rng.random()
    for k in key:
        if kind < 0.15: mp[k] = 0
        elif kind < 0.75:
            r5 = rng.randrange(5) if m % 5 == 0 else 0; r7 = rng.randrange(7) if m % 7 == 0 else 0
            mp[k] = (r5, r7)
        else:
            r5 = rng.choice([0, 0, 1, 2]) if m % 5 == 0 else 0; r7 = rng.choice([0, 1, 2, 3]) if m % 7 == 0 else 0
            mp[k] = (r5, r7)
    def resm(k):
        v = mp[k]
        if v == 0: return 0
        r5, r7 = v
        if m == 5: return r5
        if m == 7: return r7
        return tp.crt(r5, 5, r7, 7)
    return [tp.crt(r, 3 ** (K + 1), resm(r), m) for r in res3]
NAMED = [('the planner\'s best of the row (834012)', 8505, [1107, 1107, 2244, 2244, 2826, 2826, 3129, 3129, 3335, 3335, 4550, 4550, 5256, 5256, 5868, 5868, 6115, 6115, 6520, 6520, 6925, 6925]),
         ('built: III° = 18672 with (8,6,4,2,2) at 5', 1215, [0, 0, 18, 18, 55, 55, 81, 81, 249, 249, 252, 252, 489, 489, 730, 730, 731, 731, 731, 731, 1000, 1000]),
         ('built: III° = 18672 with (12,4,2,2,2) at 5', 1215, [0, 0, 18, 18, 55, 55, 81, 81, 245, 245, 245, 245, 249, 249, 252, 252, 489, 489, 730, 730, 1000, 1000]),
         ('the planner\'s second start', 8505, sorted(2 * [1495, 2103, 2435, 4866, 5262, 5964, 6080, 6747, 7975, 8304, 8380])),
         ('the planner\'s third start', 8505, sorted(2 * [955, 1225, 3339, 3744, 4233, 5315, 5871, 7053, 7617, 7745, 7975]))]
if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); stats = {}; t0 = time.time()
    if len(sys.argv) > 3 and sys.argv[3] == 'named':
        for name, n, B in NAMED: check(B, n, stats, name)
        raise SystemExit
    MODS = [(4, 35), (3, 35), (4, 5), (5, 5), (4, 7), (3, 5), (3, 35), (5, 1), (2, 35)]
    while time.time() - t0 < secs:
        K, m = rng.choice(MODS); n = 3 ** (K + 1) * m
        B = build(rng, K, m)
        cur = check(B, n, stats)
        for step in range(4):
            if time.time() - t0 > secs: break
            B2 = B[:]; i = rng.randrange(22); r = rng.random()
            same = [k for k in range(22) if B[k] == B[i]]
            if r < 0.5 and m > 1: sh = 3 ** (K + 1) * rng.randrange(1, m)
            else: sh = (n // 3 ** rng.randint(1, K)) * rng.choice([1, 2])
            for k in same: B2[k] = (B[k] + sh) % n
            if tp.lib20.classes(B2, 3) != (12, 6, 4): continue
            c2 = check(B2, n, stats)
            if c2 >= cur: B, cur = B2, c2
    print('multisets of the row checked (all assertions held): %d in %.0f s' % (stats.get('n', 0), time.time() - t0))
    for k in ('out', 'III0', 'Sp', 'Np', 'Sp+Np', 'Wplus', 'N\'(A)', 'N\'(A\')', 'Sp minus bound'):
        v = stats[k]; print('  largest %-16s %7d  on Z_%d %s (outside F_0 %d: III° %d, S\' %d, N\' %d; case %s)' % (k, v[0], v[1], v[2], v[3], v[4], v[5], v[6], v[7]))
    for k, v in sorted(stats['cases'].items()): print('  case %-50s largest III° met %6d (6 * its number: %6d)' % (k, v[0], v[1]))
