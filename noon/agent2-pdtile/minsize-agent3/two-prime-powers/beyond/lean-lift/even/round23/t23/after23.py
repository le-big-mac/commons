"""Role T23, after the referees' reports.  The statements added after the reports, asserted from the tables and from the
description (no multiset is built here; the exact counts are in test_add23.py):
 Proposition D' (the second referee's F3): the case (D) is at most 943676;
 Proposition E' (its F5): sub-case (3) is at most 947054;
 Proposition 3, the line for sets that are not pairwise disjoint (its change 1), for all thirty-two moduli;
 Proposition 3' (its F4): the count on every set of the primes 11, 13, 17, 19, with and without 23, in every configuration
 of top23.py's table;  and the arithmetic of the additions."""
from math import comb
from itertools import combinations
import zq23, top23, tab23, tab22
# ---- F3: which pairs of S_3, S_5, S_7 meet; a pair that meets is admissible at no prime
PAIRS = ((3, 5), (3, 7), (5, 7))
LO = {q: zq23.loose(q) for q in (11, 13, 17, 19)}
def best(q, allowed):
    return max(v[0] - sum(v[1]) + sum(t for P, t in zip(PAIRS, v[1]) if P in allowed) for v in LO[q].values())
res = {}
for r in (1, 2, 3):
    for meet in combinations(PAIRS, r):
        allowed = [P for P in PAIRS if P not in meet]
        z = {q: best(q, allowed) for q in (11, 13, 17, 19)}
        res[meet] = (938808 + z[11] + (z[13] + 2) + z[17] + z[19] + 2, z)
top = max(res.values(), key=lambda t: t[0]); arg = [m for m, t in res.items() if t[0] == top[0]]
print('case (D), by the pairs that meet:', {str(m): t[0] for m, t in res.items()})
assert top[0] == 943676 and arg == [((5, 7),)] and top[1] == {11: 3432 + 252 + 70, 13: 924 + 70 + 20, 17: 76, 19: 20}
assert 938808 + (3432 + 252 + 70) + (924 + 70 + 20 + 2) + 76 + 20 + 2 == 943676
# ---- F5
assert zq23.F(13, (10, 2), (), {}, ()) == 0 and 942240 + 3774 + 944 + 76 + 20 == 947054 and 942240 + 3774 + 2 + 76 + 20 == 946112
# ---- Proposition 3, not pairwise disjoint
worst = None
for r in range(5):
    for Pi in combinations((11, 13, 17, 19), r):
        for t in (0, 1):
            pd = 942240 + 3774 * (11 in Pi) + 994 * (13 in Pi) + 76 * (17 in Pi) + 20 * (19 in Pi) - 4 * (11 in Pi and 13 in Pi) + 2 * (t and 11 not in Pi)
            nd = 938808 + 3774 * (11 in Pi) + (1020 + 2 * (11 in Pi)) * (13 in Pi) + 76 * (17 in Pi) + 20 * (19 in Pi) + 2 * t
            assert nd <= pd - (3432 - 34); worst = min(worst, pd - nd) if worst is not None else pd - nd
print('Proposition 3, not pairwise disjoint: below the formula by at least', worst, 'in all thirty-two cases (ASSERTED: at least 3432 - 34)')
assert worst == 3432 - 34
# ---- F4: every configuration of top23.py, every set of primes
M = 23; S3, S5, S7 = top23.S3, top23.S5, top23.S7; y = 12; S11 = list(range(13, 23)); T11 = list(range(13))
inW = top23.inW
def sets(T):
    S = [t for t in range(M) if t not in T]; z = top23.F_all(S, [(list(T), 1)])[0]
    assert not any(inW(x) for x in z)          # no signing of a set F_q lies in W in these structures
    return z
Z11 = sets(T11); ALL = {0, (1 << M) - 1}; assert ALL <= Z11 and len(Z11) == 3774
SUBS = [Pi for r in range(5) for Pi in combinations((11, 13, 17, 19), r)]
ncfg = 0; nchk = 0
for a in range(6):
    for b in (0, 1):
        c = 5 - a - b
        if c < 0 or c > 10: continue
        T13 = list(S3 | S5) + list(range(6, 6 + a)) + ([y] if b else []) + S11[:c]; Z13 = sets(T13); assert len(Z13) == 994
        i1113 = len(Z11 & Z13)
        types = {'S7 in T13': list(range(6, 6 + a)), 'S7 not in T13': list(range(6 + a, 12)), 'y': [y], 'S11 in T13': S11[:c], 'S11 not in T13': S11[c:]}
        for ztype, zl in types.items():
            if not zl: continue
            z = zl[0]; Z17 = sets(list(S3 | S5) + [z]); assert len(Z17) == 76
            assert not (Z11 & Z17) and not (Z13 & Z17)
            tl = [('S3', sorted(S3)), ('S5', sorted(S5))] + [(k, [t for t in v if t != z]) for k, v in types.items()] + [('z', [z])]
            tl = [(k, v) for k, v in tl if v]
            def rec(i, left, chosen):
                if i == len(tl):
                    if left == 0: yield list(chosen)
                    return
                for k in range(0, min(left, len(tl[i][1])) + 1): yield from rec(i + 1, left - k, chosen + tl[i][1][:k])
            for T19 in rec(0, 5, []):
                Z19 = sets(T19); assert len(Z19) == 20
                i1119 = len(Z11 & Z19); i1319 = len(Z13 & Z19); i1719 = len(Z17 & Z19); assert i1319 == 0
                assert not any(x in Z11 and x in Z17 for x in Z19)        # no signing in three sets
                h = len(set(T19) & (set(S7) | {y})); s3 = int(S3 <= set(T19))
                assert i1113 == 4 + 4 * b + 2 * comb(a + b, 3) + 2 * comb(a + b, 2) and i1119 == 2 * comb(h, 2) and i1719 == 2 * s3
                size = {11: 3774, 13: 994, 17: 76, 19: 20}; inter = {(11, 13): i1113, (11, 19): i1119, (17, 19): i1719}
                for Pi in SUBS:
                    for t in (0, 1):
                        cnt = 942240 + sum(size[q] for q in Pi) - sum(v for (p, q), v in inter.items() if p in Pi and q in Pi) + 2 * (t and 11 not in Pi)
                        f = 942240 + 3774 * (11 in Pi) + 994 * (13 in Pi) + 76 * (17 in Pi) + 20 * (19 in Pi) - (11 in Pi and 13 in Pi) * (4 + 4 * b + 2 * comb(a + b, 3) + 2 * comb(a + b, 2)) - (11 in Pi and 19 in Pi) * 2 * comb(h, 2) - (17 in Pi and 19 in Pi) * 2 * s3 + 2 * (t and 11 not in Pi)
                        assert cnt == f; nchk += 1
                ncfg += 1
print('Proposition 3\x27: configurations %d, each with 32 sets of primes: %d counts from the description, each equal to the formula (ASSERTED); the pairwise intersections are |Z_11 and Z_13| = 4 + 4b + 2C(a+b,3) + 2C(a+b,2), |Z_11 and Z_19| = 2C(h,2), |Z_17 and Z_19| = 2[S_3 in T_19], all others empty, no signing in three sets, none in W (ASSERTED)' % (ncfg, nchk))
# ---- the arithmetic of the additions
assert 512 + 3432 + 330 + 92 + 8 + 2 == 4376 and 933696 + 4376 == 938072 and 512 + 330 + 92 + 8 + 2 == 944 and 705432 + 55522 + 944 == 761898
assert 933696 + 1968 == 935664 and 933696 + 944 == 934640
assert 906814 + 8206 == 915020 and 906814 + 23504 == 930318 and 8206 <= 40284 and 23504 <= 40284 and 947100 - 906814 == 40286 and 942240 - 906814 == 35426
N = tab23.N23
assert N + 8 * 57898 == 703462 and N + 2 * 220294 == 680866 and sum(tab23.row((18, 3, 2))) == 723222 and sum(tab23.row((18, 5))) == 703462 and sum(tab23.row((20, 3))) == 680866
assert N + 8 * 82546 <= 900650 < N + 8 * 82547 and N + 2 * 330186 <= 900650 < N + 2 * 330187
rows = {s: tab23.row(s) for s in tab23.SPLITS if s != (21, 1, 1)}; assert max(sum(v) for v in rows.values()) == 900650
tab23.NUP[18] += 2; tab23.NU[18] += 2; moved = sorted(s for s in rows if tab23.row(s) != rows[s]); tab23.NUP[18] -= 2; tab23.NU[18] -= 2
print('rows that use the number 2412 for eighteen elements:', moved); assert moved == sorted([(17, 5, 1), (15, 5, 3), (13, 5, 5), (11, 7, 5), (9, 9, 5)])
print('all assertions hold')
