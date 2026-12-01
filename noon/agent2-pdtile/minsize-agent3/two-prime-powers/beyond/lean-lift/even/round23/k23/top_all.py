"""Role K23.  The count near the top, for EVERY pattern of overlaps (a check of the count of Theorem 2 and of
Proposition T3 (1) from the description; no multiset is built here: the sets F_q(P; v, e) are listed as sets of
signings and their union is counted).
Elements 0..22; S_3 = {0,1}, S_5 = {2..5}, S_7 = {6..11}, k_0 = 12; T_11 = {0..12} (structure ((13,1^10); 0));
T_13 = S_3 u S_5 u Z, Z any five further elements; T_17 = S_3 u S_5 u {r}; 19 at ((5,1^18); 0) with any class of five
or at ((3,3,1^17); 0) with any two classes of three; 23 live or not.  Up to renaming the elements inside the cells
cut out by S_3, S_5, S_7, {k_0}, Z and {r} these are all the configurations with (iv) to (vii) and one of the two
structures of 19.  A signing is the set (bit mask) of its elements with the sign -1."""
from itertools import combinations, product
from math import comb
M = 23; ALL = (1 << M) - 1
S = {3: frozenset({0, 1}), 5: frozenset(range(2, 6)), 7: frozenset(range(6, 12))}; K0 = 12; KP = list(range(13, 23))
def mk(s):
    r = 0
    for x in s: r |= 1 << x
    return r
SM = {p: mk(S[p]) for p in S}
def in_W(x):
    s = M - 2 * bin(x).count('1')
    sg = {}
    for p in (3, 5, 7):
        y = x & SM[p]
        sg[p] = 1 if y == 0 else (-1 if y == SM[p] else 0)
    for p in (3, 5, 7):
        if sg[p] and s == sg[p] * p: return True
    return all(sg.values()) and s == 3 * sg[3] + 5 * sg[5] + 7 * sg[7]
def F(q, pieces, P):
    """all signings of the admissible sets F_q(P; v, e), every v and e; pieces: the T-pieces (the rest of B: single elements)"""
    out = set(); inpieces = frozenset().union(*pieces); singles = frozenset(range(M)) - inpieces
    assert len(singles) + len(pieces) == q
    home = {}
    for p in P:
        hs = [i for i, pc in enumerate(pieces) if S[p] <= pc]
        if not hs: return out
        home[p] = hs[0]
    for v in (1, -1):
        for es in product((1, -1), repeat=len(P)):
            base = mk(singles) if v == -1 else 0
            for p, e in zip(P, es):
                if e == -1: base |= SM[p]
            choices = []
            for i, pc in enumerate(pieces):
                free = sorted(pc - frozenset().union(*[S[p] for p in P if home[p] == i]) if P else pc)
                target = v + sum(e for p, e in zip(P, es) if home[p] == i)
                if abs(target) > len(free) or (len(free) - target) % 2: choices = None; break
                choices.append([mk(c) for c in combinations(free, (len(free) - target) // 2)])
            if choices is None: continue
            for ch in product(*choices):
                x = base
                for c in ch: x |= c
                out.add(x)
    return out
T11 = frozenset(range(13)); n_cfg = 0; n5 = n33 = 0; pens5 = {}; pens33 = {}; nZr = 0; minpen_seen = {}
Z11 = F(11, [T11], ()) | F(11, [T11], (3, 5)) | F(11, [T11], (3, 7)) | F(11, [T11], (5, 7))
assert len(Z11) == 3774 and not any(in_W(x) for x in Z11)
for a in range(0, 6):
    for kz in (0, 1):
        if a + kz > 5: continue
        Z = frozenset(list(range(6, 6 + a)) + ([K0] if kz else []) + KP[:5 - a - kz]); assert len(Z) == 5
        T13 = S[3] | S[5] | Z
        Z13 = F(13, [T13], ()) | F(13, [T13], (3, 5)); assert len(Z13) == 994
        j = len(Z & (S[7] | {K0}))
        U1113 = Z11 | Z13
        assert len(U1113) == 3774 + 994 - 4 - 2 * (comb(j, 2) + comb(j, 3) + 2 * kz), (a, kz)
        cells0 = [S[7] & Z, S[7] - Z, frozenset({K0}), frozenset(KP) & Z, frozenset(KP) - Z]
        for rc in cells0:
            if not rc: continue
            r = min(rc); T17 = S[3] | S[5] | {r}
            Z17 = F(17, [T17], ()) | F(17, [T17], (3, 5)); assert len(Z17) == 76
            for live23 in (0, 1):
                U0 = U1113 | Z17 | ({0, ALL} if live23 else set())
                assert not any(in_W(x) for x in U0)
                assert len(U0) == 4764 - 2 * (comb(j, 2) + comb(j, 3) + 2 * kz) + 76
                nZr += 1
                atoms = [c for c in [S[3], S[5], (S[7] & Z) - {r}, (S[7] - Z) - {r}, frozenset({K0}) - {r}, (frozenset(KP) & Z) - {r}, (frozenset(KP) - Z) - {r}, frozenset({r})] if c]
                assert sum(len(c) for c in atoms) == M
                Y = S[7] | {K0}
                def picks(total):
                    for cnt in product(*[range(min(len(c), total) + 1) for c in atoms]):
                        if sum(cnt) == total: yield cnt
                def take(cnt, skip=None):
                    out = []
                    for i, (c, k) in enumerate(zip(atoms, cnt)):
                        lst = sorted(c); s0 = skip[i] if skip else 0
                        out += lst[s0:s0 + k]
                    return frozenset(out)
                for cnt in picks(5):
                    T19 = take(cnt); F19 = F(19, [T19], ()); assert len(F19) == 20 and not F(19, [T19], (3, 5))
                    new = sum(1 for x in F19 if x not in U0 and not in_W(x))
                    count = 942240 + len(U0) + new
                    h = len(T19 & Y); pen = comb(j, 2) + comb(j, 3) + 2 * kz + (S[3] <= T19) + comb(h, 2)
                    assert count == 947100 - 2 * pen, ('(5,1^18)', sorted(Z), r, sorted(T19), count)
                    n5 += 1; pens5[pen] = pens5.get(pen, 0) + 1
                for cnt in picks(3):
                    for cnt2 in picks(3):
                        if cnt2 < cnt or any(x + y > len(c) for x, y, c in zip(cnt, cnt2, atoms)): continue
                        Ta = take(cnt); Tb = take(cnt2, skip=cnt); assert len(Ta | Tb) == 6
                        F19 = F(19, [Ta, Tb], ()); assert len(F19) == 18
                        new = sum(1 for x in F19 if x not in U0 and not in_W(x))
                        count = 942240 + len(U0) + new
                        split = len(S[3] & Ta) == 1 and len(S[3] & Tb) == 1
                        pen = comb(j, 2) + comb(j, 3) + 2 * kz + split + len(Ta & Y) * len(Tb & Y)
                        assert count == 947098 - 2 * pen, ('(3,3,1^17)', sorted(Z), r, sorted(Ta), sorted(Tb), count)
                        n33 += 1; pens33[pen] = pens33.get(pen, 0) + 1
print('patterns of (Z, r, 23 live or not): %d; with them, patterns of the class of five of 19: %d; patterns of the two classes of three of 19: %d' % (nZr, n5, n33))
print('ASSERTED in every pattern: |Z_11| = 3774, |Z_13^0| = 994, |Z_17| = 76, none of their signings in W; |Z_11 u Z_13^0| = 4764 - 2 (C(j,2) + C(j,3) + 2 [k_0 in T_13]); with Z_17 and Z_23: that number + 76 (Z_23 inside Z_11);')
print('   19 at ((5,1^18); 0): count = 947100 - 2 (C(j,2) + C(j,3) + 2 [k_0 in T_13] + [S_3 in T_19] + C(h,2)); patterns by the bracket: %s' % sorted(pens5.items()))
print('   19 at ((3,3,1^17); 0): count = 947098 - 2 (C(j,2) + C(j,3) + 2 [k_0 in T_13] + [S_3 split] + h_a h_b); patterns by the bracket: %s' % sorted(pens33.items()))
