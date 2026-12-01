"""Role T23.  The count in the setting M at the largest structures, from the description (Propositions M1, M2), for EVERY
way in which the classes of 11, 13, 17, 19 can lie to each other.  No multiset is built: the elements are 0..22,
  S_3 = {0,1}, S_5 = {2..5}, S_7 = {6..11}, y = 12, S^11 = {13..22}   (11: structure ((13,1^10); 0), T_11 = {0..12});
  13: ((11,1^12); 0), T_13 = S_3 + S_5 + five more: a of S_7, b of {y}, c of S^11  (a + b + c = 5);
  17: ((7,1^16); 0),  T_17 = S_3 + S_5 + one more element z (any of the thirteen other elements, by type);
  19: ((5,1^18); 0),  T_19 = any five elements (by type);   23: live or not.
For each: the set of all signings of the sets F_q(P; v, e) is listed (as sets of minus signs), those in W are taken
out, and the count |W| + the rest is compared with the formula of Theorem 2:
  947100 - 4b - 2 C(a+b,3) - 2 C(a+b,2) - 2 C(h,2) - 2 [S_3 in T_19],   h = |T_19 meets (S_7 + {y})|.     ASSERTED.
Also asserted: the same count with and without the prime 23; |Z_11 and Z_13| >= 4 and Z_23 inside Z_11 in every case."""
from itertools import combinations, product
from math import comb
import sys
M = 23
S3, S5, S7 = frozenset({0, 1}), frozenset({2, 3, 4, 5}), frozenset(range(6, 12))
SP = {3: S3, 5: S5, 7: S7}
def mask(s):
    x = 0
    for t in s: x |= 1 << t
    return x
MSK = {p: mask(SP[p]) for p in SP}
def F_all(S, pieces):
    """all signings (masks of the minus signs) of the admissible F_q(P; v, e), P empty or a pair; pieces: list of (elements, isT)"""
    Sset = set(S); res = set()
    def home(p):
        if SP[p] & Sset: return None
        for j, (pc, isT) in enumerate(pieces):
            if SP[p] <= set(pc): return j
        return None
    homes = {p: home(p) for p in SP}
    Ps = [()] + [P for P in ((3, 5), (3, 7), (5, 7)) if all(homes[p] is not None for p in P)]
    sizes = {}
    for P in Ps:
        cnt = 0
        for v in (1, -1):
            for es in product((1, -1), repeat=len(P)):
                fixed = {s: v for s in S}
                for p, e in zip(P, es):
                    for s in SP[p]: fixed[s] = e
                base = mask([t for t, sg in fixed.items() if sg == -1])
                lists = []
                for j, (pc, isT) in enumerate(pieces):
                    target = v * isT + sum(e * p for p, e in zip(P, es) if homes[p] == j)
                    free = [t for t in pc if t not in fixed]; fx = sum(fixed[t] for t in pc if t in fixed)
                    s = target - fx
                    if abs(s) > len(free) or (len(free) - s) % 2: lists = None; break
                    lists.append([mask(c) for c in combinations(free, (len(free) - s) // 2)])
                if lists is None: continue
                for combo in product(*lists):
                    x = base
                    for c in combo: x |= c
                    res.add(x); cnt += 1
        sizes[P] = cnt
    return res, sizes
def inW(x):
    tot = M - 2 * bin(x).count('1'); e = {}
    for p in (3, 5, 7):
        y = x & MSK[p]
        e[p] = 1 if y == 0 else (-1 if y == MSK[p] else 0)
        if e[p] and tot == p * e[p]: return True
    return bool(e[3] and e[5] and e[7] and tot == 3 * e[3] + 5 * e[5] + 7 * e[7])
WSIZE = 2 * comb(21, 11) + 2 * comb(19, 10) + 2 * comb(17, 9) + 2 * comb(11, 7) + 6 * comb(11, 6)
def count(structs, live23):
    """structs: dict q -> (S, pieces); returns (count, dict of the sets)"""
    sets = {}
    for q, (S, pieces) in structs.items(): sets[q] = F_all(S, pieces)[0]
    if live23: sets[23] = {0, (1 << M) - 1}
    allz = set().union(*sets.values())
    return WSIZE + sum(1 for x in allz if not inW(x)), sets
if __name__ == '__main__':
    assert WSIZE == 942240
    y = 12; S11 = list(range(13, 23)); T11 = list(range(0, 13))
    ncfg = 0; worst = {}; byval = {}
    for a in range(0, 6):
        for b in (0, 1):
            c = 5 - a - b
            if c < 0 or c > 10: continue
            T13 = list(S3 | S5) + list(range(6, 6 + a)) + ([y] if b else []) + S11[:c]
            S13 = [t for t in range(M) if t not in T13]
            # the types of the thirteen other elements for z and for T_19
            types = {'S7 in T13': list(range(6, 6 + a)), 'S7 not in T13': list(range(6 + a, 12)), 'y': [y], 'S11 in T13': S11[:c], 'S11 not in T13': S11[c:]}
            for ztype, zl in types.items():
                if not zl: continue
                z = zl[0]
                T17 = list(S3 | S5) + [z]; S17 = [t for t in range(M) if t not in T17]
                base = {11: (S11, [(T11, 1)]), 13: (S13, [(T13, 1)]), 17: (S17, [(T17, 1)])}
                cnt0, sets0 = count(base, False)
                assert len(sets0[11]) == 3774 and len(sets0[13]) == 994 and len(sets0[17]) == 76
                assert len(sets0[11] & sets0[13]) >= 4 and 0 in sets0[11] and (1 << M) - 1 in sets0[11]
                z0 = set().union(*sets0.values()); z0 = {x for x in z0 if not inW(x)}
                # T_19: by type, with z apart
                tl = [('S3', sorted(S3)), ('S5', sorted(S5))] + [(k, [t for t in v if t != z]) for k, v in types.items()] + [('z', [z])]
                tl = [(k, v) for k, v in tl if v]
                def rec(i, left, chosen):
                    if i == len(tl):
                        if left == 0: yield list(chosen)
                        return
                    for k in range(0, min(left, len(tl[i][1])) + 1):
                        yield from rec(i + 1, left - k, chosen + tl[i][1][:k])
                for T19 in rec(0, 5, []):
                    S19 = [t for t in range(M) if t not in T19]
                    f19 = F_all(S19, [(T19, 1)])[0]; assert len(f19) == 20
                    cnt = WSIZE + len(z0) + sum(1 for x in f19 if x not in z0 and not inW(x))
                    h = len(set(T19) & (set(S7) | {y}))
                    formula = 947100 - 4 * b - 2 * comb(a + b, 3) - 2 * comb(a + b, 2) - 2 * comb(h, 2) - 2 * (S3 <= set(T19))
                    assert cnt == formula, (a, b, c, ztype, T19, cnt, formula)
                    ncfg += 1; byval[cnt] = byval.get(cnt, 0) + 1
                    if ncfg % 997 == 1:       # every 997th configuration: the whole count again, with and without 23
                        st = dict(base); st[19] = (S19, [(T19, 1)])
                        c1, _ = count(st, True); c2, _ = count(st, False)
                        assert c1 == c2 == cnt
    print('configurations (a, b, c; type of z; T_19 by type): %d; the formula holds in every one (ASSERTED)' % ncfg)
    print('the counts that occur, from the top:', sorted(byval.items(), reverse=True)[:8], '; the least:', min(byval))
    assert max(byval) == 947100
