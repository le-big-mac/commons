"""T22: tests of the Rules and of the table (Theorem A22) by exact counts over all 2^22 signings (fast22.bad_sets).
usage: test_rows22.py SEED SECONDS KIND [MOD ...]     KIND: named | all | even | odd | built | lem
(built: the classes from random trees of 3-splits; lem: only the first splits that close by a lemma of this text and (16,4,2))
For a multiset B with first split s at level j_0: F_0 = sum 0; N' = outside F_0, bad at some e > 1 prime to 3;
II = bad at some d with 3^j_0 || d; III = bad at some d with 3^(j_0+1) | d; E = three equal class sums other than 0;
S' = II outside F_0 and outside E.  ASSERTED for every multiset: (R0) every bad signing outside F_0 is in N', II or III;
|E| equals the column 'equal sums' when the three classes have even sizes, and E lies in II; |II \\ (F_0 + E)| (even
classes) or |II| (a class of one element, classes of mixed parity) is at most the column 'II other'; for two classes
II \\ F_0 lies in N'; |III \\ F_0| is at most the column III (the lemma's number where the table has one); |N'| <= 8206;
the number of bad signings outside F_0 is at most the row.  (The test is that of T20's test_rows20.py, for twenty-two.)"""
import sys, time, random
import numpy as np
import fast22, lib22, tlib22, tables22
seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
MODS = [int(x) for x in sys.argv[4:]] or [135, 405, 945, 2835]
rng = random.Random(seed)
ROWS = {r[0]: r for r in tables22.rows22()}; SPLITS = tables22.splits(22); v3 = tlib22.v3
MAXP = {}; CNT = {}; E4N = [0, 0]
def check(B, n, tag=''):
    j0, s, parts = tlib22.split3(B, n)
    bs = fast22.bad_sets(B, n); F0 = bs[1]; N = 1 << 21
    U = lambda ds: (np.any([bs[d] for d in ds], axis=0)) if ds else np.zeros(N, dtype=bool)
    ds = [d for d in bs if d > 1]
    bad = U(ds) & ~F0; Np = U([d for d in ds if d % 3]) & ~F0
    II = U([d for d in ds if j0 and v3(d) == j0]); III = U([d for d in ds if j0 and v3(d) > j0])
    assert not (bad & ~Np & ~II & ~III).any(), ('R0', B, n)
    sp, e, ii, iii_rules, iii, npr, first, tot, why = ROWS[s]; c = lambda x: 2 * int(x.sum())
    assert c(Np) <= 8206 and c(III & ~F0) <= iii and c(bad) <= tot, (B, n, s, c(Np), c(III & ~F0), c(bad))
    A = fast22.signsf(22)
    if len(s) == 3:
        sums = [A[:, p].sum(axis=1) for p in parts]
        E = (sums[0] == sums[1]) & (sums[1] == sums[2]) & (sums[0] != 0)
        if all(x % 2 == 0 for x in s):
            assert c(E) == e and not (E & ~II).any() and c(II & ~F0 & ~E) <= ii, (B, n, s, c(E), c(II & ~F0 & ~E)); other = c(II & ~F0 & ~E)
            if s == (16, 4, 2) and (B[parts[2][0]] - B[parts[2][1]]) % (n // 3 ** v3(n)) == 0:      # AFTER THE REPORTS (the first referee, E4): the class of two congruent modulo the part of n prime to 3
                assert other <= 2720, ('E4', B, n, other); E4N[0] += 1; E4N[1] = max(E4N[1], other)
        else:
            assert c(II) <= ii, (B, n, s, c(II)); other = c(II)
    else:
        assert not (II & ~F0 & ~Np).any(), (B, n, s); other = 0
    CNT[s] = CNT.get(s, 0) + 1
    m = MAXP.setdefault(s, [0, 0, 0, 0, None])
    m[0] = max(m[0], other); m[1] = max(m[1], c(III & ~F0)); m[2] = max(m[2], c(Np))
    if c(bad) > m[3]: m[3] = c(bad); m[4] = (n, sorted(B))
    if tag: print('%s: Z_%d %s first split %s at level %s: bad %d = %d + %d; N\' %d, II other %d, III outside F_0 %d, equal sums %s; columns II other %d, III %d; row %d' % (tag, n, sorted(B), s, j0, c(bad) + c(F0), c(F0), c(bad), c(Np), other, c(III & ~F0), e if len(s) == 3 and all(x % 2 == 0 for x in s) else '-', ii, iii, tot), flush=True)
    return s
P2 = lambda L: sorted(x for x in L for _ in (0, 1))
NAMED = [('the record (the brief)', 93555, P2([19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047])),
         ("the planner's best of (14,6,2)", 8505, P2([2305, 2799, 4008, 4383, 4641, 4884, 5140, 5832, 7100, 7975, 8382])),
         ("the planner's best of (12,8,2)", 8505, P2([1275, 1507, 3892, 4353, 6048, 6367, 6617, 6969, 6996, 8032, 8076])),
         ("the planner's best of (10,10,2)", 8505, P2([231, 982, 2293, 2769, 2845, 3494, 5437, 6513, 7006, 7719, 8385])),
         ("the planner's best of (14,4,4)", 8505, sorted([15, 15, 873, 873, 2967, 2967, 3873, 3873, 5701, 5701, 5701, 5701, 6279, 6279, 6549, 6549, 7512, 7512, 8291, 8291, 8291, 8291]))]
def gen(n, s):
    """a multiset with the classes of sizes s modulo 3 (j_0 = 1): pairs where the size allows, residues from small palettes"""
    qs = [q for p, q in lib22.ppfac(n)]; q3 = qs[0]; assert q3 % 3 == 0
    res = rng.sample(range(3), len(s)); B = []
    pal = {q: rng.sample(range(q), rng.randint(1, min(q, 6))) for q in qs if q % 3}
    pal3 = [3 * x for x in rng.sample(range(q3 // 3), rng.randint(1, min(q3 // 3, 6)))]
    for r, k in zip(res, s):
        left = k
        while left:
            x = tlib22.crt([(q3, (r + rng.choice(pal3)) % q3)] + [(q, rng.choice(pal[q]) if rng.random() < 0.9 else rng.randrange(q)) for q in pal])
            t = 2 if left >= 2 and rng.random() < 0.8 else 1
            B += [x] * t; left -= t
    return B
def gen_built(n, s):
    B = []
    for r, k in zip(rng.sample(range(3), len(s)), s): B += tlib22.built_class(rng, n, k, lead=[r], palsize=4)
    return B
t0 = time.time()
if kind == 'named':
    for name, n, B in NAMED: check(B, n, name)
else:
    LEM = [(19, 3), (17, 5), (15, 7), (14, 6, 2), (12, 8, 2), (10, 10, 2), (16, 4, 2)]
    pool = [s for s in SPLITS if len(s) > 1 and (kind in ('all', 'built') or (kind == 'even') == all(x % 2 == 0 for x in s))]
    if kind == 'lem': pool = LEM
    if kind == 'r1642': pool = [(16, 4, 2)]                       # AFTER THE REPORTS: the row (16,4,2), for the first referee's E4
    if kind == 'built': pool = pool + LEM * 2
    k = rng.randrange(len(pool))
    while time.time() - t0 < secs:
        s = pool[k % len(pool)]; k += 1; n = rng.choice(MODS)
        B = gen_built(n, s) if kind in ('built', 'lem') and rng.random() < 0.8 else gen(n, s)
        if kind == 'r1642' and rng.random() < 0.6:                     # a neighbour of the first referee's multiset with 2720 in the rest of II (the class of two stays)
            n = 25515; B = [4941, 4941, 4968, 4968, 6399, 6399, 8964, 8964, 10207, 10207, 10207, 10207, 10962, 10962, 14582, 14582, 16740, 16740, 18900, 18900, 24516, 24516]
            for _ in range(rng.randint(0, 2)):
                i = rng.choice([q for q in range(22) if B[q] % 3 != 2]); x = (B[i] + 3 * rng.randrange(n // 3)) % n
                for jx in [jj for jj in range(22) if B[jj] == B[i]][:2]: B[jx] = x
        if kind == 'lem' and rng.random() < 0.3:                       # a neighbour of a named multiset instead
            name, n, B = rng.choice(NAMED[1:4]); B = list(B)
            for _ in range(rng.randint(1, 2)):
                i = rng.randrange(22); x = (B[i] + 3 * rng.randrange(n // 3)) % n
                for jx in [jj for jj in range(22) if B[jj] == B[i]][:2]: B[jx] = x
        check(B, n)
    print('seed %d kind %s moduli %s: %d multisets in %.0f seconds; no assertion failed' % (seed, kind, MODS, sum(CNT.values()), time.time() - t0))
    if E4N[0]: print('(16,4,2) with the class of two congruent modulo the part of n prime to 3: %d multisets, the largest rest of II met %d, asserted at most 2720' % (E4N[0], E4N[1]))
    print('| first split | multisets | II other: met / column | III: met / column | N\': met | bad outside F_0: met / row |'); print('|---|---|---|---|---|---|')
    for s in SPLITS:
        if s in MAXP:
            sp, e, ii, iii_rules, iii, npr, first, tot, why = ROWS[s]; m = MAXP[s]
            print('|', str(s).replace(' ', ''), '|', CNT[s], '|', m[0], '/', ii, '|', m[1], '/', iii, '|', m[2], '|', m[3], '/', tot, '|')
