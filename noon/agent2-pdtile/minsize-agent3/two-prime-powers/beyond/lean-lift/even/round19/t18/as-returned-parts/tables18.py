"""T18: tables by structure for eighteen elements at divisors prime to 3, and the rows by 3-split.
The two counting tools are those of the seventeen-element text (its tables17.py, there copied from the
fifteen-element text): `pure5` (signings bad at 5^i, by the structure of level i) and `level` (a level of q >= 7, by
its structure).  Written again here with my own partition routine; the numbers n, om and the groups without a
single element are those of part 2 of result.md; the row rules are the Rules R1 to R6 of part 2."""
from math import comb
from functools import lru_cache
def partitions(total, k, cap=None):
    """partitions of total into exactly k parts >= 1, as non-increasing tuples"""
    cap = total if cap is None else cap
    if k == 0:
        if total == 0: yield ()
        return
    for first in range(min(cap, total - (k - 1)), 0, -1):
        if first * k < total: break
        for rest in partitions(total - first, k - 1, first): yield (first,) + rest
def allparts(total):
    out = []
    for k in range(1, total + 1): out += list(partitions(total, k))
    return out
def groups5(maxsize):
    gs = []
    for tot in range(5, maxsize + 1):
        for s in partitions(tot, 5):
            if len({r % 2 for r in s}) == 1: gs.append(s)
    return gs
def pure5(m, need_nonzero_sum):
    """dict (tuple of full groups with sizes of one parity, R) -> the bound of the first tool"""
    gs = groups5(m); out = {}
    def rec(start, chosen, left):
        if chosen:
            R = left
            if R % 2 == 0:
                def sums(k, tot):
                    if k == len(chosen): return 1 if (tot != 0 or not need_nonzero_sum) else 0
                    g = chosen[k]; acc = 0
                    for s in range(-min(g), min(g) + 1):
                        if (s - g[0]) % 2: continue
                        w = 1
                        for r in g: w *= comb(r, (r + s) // 2)
                        acc += w * sums(k + 1, tot + s)
                    return acc
                out[(tuple(chosen), R)] = sums(0, 0) * comb(R, R // 2)
            else: out[(tuple(chosen), R)] = 0
        for t in range(start, len(gs)):
            if sum(gs[t]) <= left: rec(t, chosen + [gs[t]], left - sum(gs[t]))
    rec(0, [], m)
    return out
def level(q, m, n, om, nosingle):
    @lru_cache(maxsize=None)
    def Omega(R):
        if R == 0: return 1
        best = 0
        for p in allparts(R):
            w = 1
            for u in p: w *= om[u]
            best = max(best, w)
        return best
    def full(s):
        if 1 not in s: return nosingle[s]
        w = 2
        for r in s:
            if r >= 2: w *= n[r]
        return w
    @lru_cache(maxsize=None)
    def W(R):
        best = Omega(R)
        for tot in range(q, R + 1):
            for s in partitions(tot, q): best = max(best, full(s) * W(R - tot))
        return best
    out = {}
    for tot in range(q, m + 1):
        for s in partitions(tot, q): out[(s, m - tot)] = full(s) * W(m - tot)
    return out, W
def top(d, k=8): return sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[:k]
def nonzero(d): return sorted([kv for kv in d.items() if kv[1]], key=lambda kv: (-kv[1], kv[0]))
T5_13 = pure5(13, False)
A13 = max(T5_13.values())                       # Lemma A13: |P5| of thirteen elements
# at powers of 5 (level of 7): n(r) = half of the largest |P5| of r+1 elements; om(u) = the largest |P5| of u elements
N5POW = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: A13 // 2}
OM5POW = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70}
# at any divisor prime to 3 (levels of 11, 13, 17)
NANY = {2: 0, 3: 3, 4: 1, 5: 10, 6: 4, 7: 35, 8: 13}
OMANY = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8}
T5_18 = pure5(18, True)
# full groups of 7 without a single element, eighteen elements: patterns on the group (outside "sum 0" for the
# groups with even sizes; all patterns for the others); part 2, proof of Lemma C18, q = 7
NS18 = {(2,) * 7: 2, (4,) + (2,) * 6: 8, (4, 4) + (2,) * 5: 32, (6,) + (2,) * 6: 30,
        (3,) + (2,) * 6: 2, (3, 3) + (2,) * 5: 2, (5,) + (2,) * 6: 192, (4, 3) + (2,) * 5: 8, (3, 3, 3) + (2,) * 4: 2,
        (5, 3) + (2,) * 5: 6, (4, 3, 3) + (2,) * 4: 8, (3, 3, 3, 3) + (2,) * 3: 2}
T7_18, W7 = level(7, 18, N5POW, OM5POW, NS18)
T11_18, W11 = level(11, 18, NANY, OMANY, {})
T13_18, W13 = level(13, 18, NANY, OMANY, {})
T17_18, W17 = level(17, 18, NANY, OMANY, {})
M5, M7, M11, M13, M17 = (max(t.values()) for t in (T5_18, T7_18, T11_18, T13_18, T17_18))
TWO5 = 420 + 32                                  # two levels of 5 with signings outside sum 0: Lemma C18 (5)
assert M5 == 512 and TWO5 <= M5 and M17 == 0
# at divisors prime to 15 (Lemma N18, part (a)): n(r) = half of the signings of r+1 elements bad at some e'' prime to 15
N15 = {2: 0, 3: 3, 4: 0, 5: 10, 6: 1, 7: 35, 8: 3}
OM15 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 0, 6: 20, 7: 2}
T11_15, _w = level(11, 18, N15, OM15, {}); T13_15, _w = level(13, 18, N15, OM15, {})
A11, A13P = max(T11_15.values()), max(T13_15.values())
def pure7_18():
    """signings of eighteen elements outside sum 0 bad at 7^l, by the structure of level l (first tool's argument for 7)"""
    out = {}
    for tot in range(14, 19):                       # one full group with even sizes
        for s in partitions(tot, 7):
            if all(r % 2 == 0 for r in s):
                w = 2
                for r in s: w *= comb(r, (r + 2) // 2)
                R = 18 - tot; out[((s,), R)] = w * comb(R, R // 2)
    odd = [s for tot in range(7, 12) for s in partitions(tot, 7) if all(r % 2 for r in s)]
    for a in range(len(odd)):                       # two full groups with odd sizes and one common sum +-1
        for b in range(a, len(odd)):
            R = 18 - sum(odd[a]) - sum(odd[b])
            if R < 0 or R % 2: continue
            w = 2
            for r in odd[a] + odd[b]: w *= comb(r, (r + 1) // 2)
            out[((odd[a], odd[b]), R)] = w * comb(R, R // 2)
    return out
T7PURE = pure7_18(); A7 = max(T7PURE.values())
assert (A7, A11, A13P) == (32, 6, 2)
APART = max(A7, A11 + A13P)                        # Lemma N18 (a): at most 32 signings outside sum 0 at divisors prime to 15
BIG = {k: v for k, v in T5_18.items() if v > 256}
assert sorted(BIG.values()) == [420, 448, 450, 480, 512] and all(k[1] == 0 and len(k[0]) == 1 for k in BIG)
SECOND5 = max(v for v in T5_18.values() if v <= 256); assert SECOND5 == 256
N18BIG = {k[0][0]: (v + APART if k[0][0] != (10, 2, 2, 2, 2) else v + 32 + APART) for k, v in BIG.items()}
E666S = {(4, 4, 4, 4, 2): 8, (6, 4, 4, 2, 2): 32, (6, 6, 2, 2, 2): 66, (8, 4, 2, 2, 2): 66, (10, 2, 2, 2, 2): 66}     # Lemma E666 (2) to (6)
assert max(N18BIG[g] + E666S[g] for g in E666S) == 552 and 7184 + 1248 + 552 == 8984
NCRUDE = M5 + M7 + M11 + M13
# Lemma N18 (d): the structures of one level of 5 whose first-tool number is in (168, 256]
MID = {k: v for k, v in T5_18.items() if 168 < v <= 256}
for (groups, R), v in MID.items():
    assert R <= 4 and len(groups) <= 2 and 1 + len(groups) + R // 2 - 1 <= 4          # at most four classes modulo 5^(i-1)
    assert all(sorted(g)[-1] + sorted(g)[-2] <= 12 for g in groups)                 # two subclasses of a full group: at most twelve elements
    assert any(1 in g for g in groups) or (len(groups) == 1 and max(groups[0]) <= 8) # a class of one element, or one even group with classes of at most eight
assert 168 + M7 + M11 + M13 + 96 == 552 and SECOND5 + APART + 96 <= 552            # Lemma E666, the cases of at most 256
NSTAR = max(max(N18BIG.values()), SECOND5 + M7 + M11 + M13)      # Lemma N18
assert NSTAR == 544
# ---------- the rows by 3-split (Rules R1 to R6)
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
M = lambda r: comb(r, r // 2)                      # the largest number of signings of r elements with one given sum
BADO = {1: 0, 2: 0, 3: 2, 4: 0, 5: 8, 6: 2, 7: 28, 8: 8, 9: 96, 10: 40, 11: 344, 12: 154, 13: 1260, 14: 614, 15: 4654, 16: 2348, 17: 17394}
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136}
NUODD = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1202, 17: 4448}
NU = lambda r: NUODD[r] if r % 2 else Z(r) + NP[r]
OS = {1: 0, 3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 4384}       # bad signings with a sum other than +-3
def PP(a, b):
    v = 2 * BADO[a] * BADO[b] - (BADO[a] - OS[a]) * (BADO[b] - OS[b]); assert v % 2 == 0; return v // 2
def equal_sums(s):
    tot = 0
    for t in range(-min(s), min(s) + 1):
        if t == 0 or any((r - t) % 2 for r in s): continue
        w = 1
        for r in s: w *= comb(r, (r + t) // 2)
        tot += w
    return tot
def sprime(s):
    """Rule R4: three even classes, signings of II outside F_0 whose three sums are not all equal"""
    best1 = 0; us = []; ts = []
    for i in range(3):
        x = s[i]; y, z = [s[j] for j in range(3) if j != i]
        t = min(NP[x + y] * (NP[x + z] // 2), NP[x + z] * (NP[x + y] // 2)); ts.append(t)
        us.append(min(t, NP[x + y] * M(z), NP[x + z] * M(y)))
    alld = min(ts)
    return min(sum(ts), sum(us) + alld)
def row(split):
    """(equal sums, II other, III) outside F_0 and outside N'(B) where the rule says so; the row is their sum + NSTAR"""
    s = [c for c in split if c > 0]
    if len(s) == 1: return (0, 0, 0)
    if len(s) == 2:
        a, b = s
        if b == 1: return (0, 0, 0)
        if a % 2 == 0: return (0, 0, (Z(a) + BADO[a]) * (Z(b) + BADO[b]) - Z(a) * Z(b))          # R2
        return (0, 0, PP(a, b))                                                                # R3
    a, b, c = s
    if c == 1: return (0, 2 * (NU(a + 1) // 2) * (NU(b + 1) // 2), 0)                           # R5
    if a % 2 == 0 and b % 2 == 0 and c % 2 == 0:
        III = (Z(a) + BADO[a]) * (Z(b) + BADO[b]) * (Z(c) + BADO[c]) - Z(a) * Z(b) * Z(c)
        if tuple(s) == (6, 6, 6): III = 1248                 # Lemma 666
        if tuple(s) == (8, 6, 4): III = 6 * 224              # the sixteen-element text's Lemma P86
        return (equal_sums(s), sprime(s), III)                                                 # R4, R2, Lemma 666
    x = [r for r in s if r % 2 == 0][0]; y, z = [r for r in s if r % 2]
    II = min(NU(x + y) * min(NU(x + z) // 2, M(z) + NP[y + z] // 2, 2 ** z), NU(x + z) * min(NU(x + y) // 2, M(y) + NP[y + z] // 2, 2 ** y))
    III = Z(x) * PP(y, z) + BADO[x] * BADO[y] * BADO[z]                                        # R6
    return (0, II, III)
SPLITS = [(18,)] + [(a, 18 - a) for a in range(17, 8, -1)] + [(a, b, 18 - a - b) for a in range(16, 5, -1) for b in range(a, 0, -1) if 0 < 18 - a - b <= b]
ROW = {s: sum(row(s)) + NSTAR for s in SPLITS}
ROW[(6, 6, 6)] = 7184 + 1248 + 552                    # Lemma E666: |S'| + |N'(B)| <= 552 in the row (6,6,6)
assert ROW[(6, 6, 6)] == 8984
if __name__ == '__main__':
    print('thirteen, pure powers of 5:', top(T5_13, 6)); print('A13 =', A13)
    print('eighteen, pure powers of 5, sum not 0:', top(T5_18, 16))
    print('eighteen, level of 7:', top(T7_18, 14))
    print('eighteen, level of 7, the groups without a single element:', [(k, v) for k, v in nonzero(T7_18) if 1 not in k[0]])
    print('W7:', [W7(r) for r in range(12)])
    print('eighteen, level of 11:', nonzero(T11_18)); print('eighteen, level of 13:', nonzero(T13_18)); print('eighteen, level of 17:', nonzero(T17_18))
    print('eighteen, pure powers of 7, sum not 0:', top(T7PURE, 12))
    print('eighteen, level of 11 at divisors prime to 15:', nonzero(T11_15)); print('eighteen, level of 13 at divisors prime to 15:', nonzero(T13_15))
    print('Lemma N18 (d), the structures of one level of 5 with a number in (168, 256]:', sorted(MID.items(), key=lambda kv: -kv[1]))
    print('Lemma N18, the five structures of 5 with more than 256:', sorted(N18BIG.items(), key=lambda kv: -kv[1]), ' otherwise at most', SECOND5, '+', M7, '+', M11, '+', M13, '=', SECOND5 + M7 + M11 + M13)
    print('M5, M7, M11, M13, M17 =', M5, M7, M11, M13, M17, ' their sum (Lemma C18):', NCRUDE, ' NSTAR (Lemma N18) =', NSTAR, ' number of 3-splits:', len(SPLITS))
    print('| 3-split | equal sums | II other | III | N′ | row | row + 48620 |'); print('|---|---|---|---|---|---|---|')
    for s in SPLITS:
        e, ii, iii = row(s); t = ROW[s]
        if s == (6, 6, 6): print('| (6,6,6) | 7184 | 96 ‡ | 1248 | 544 ‡ | **8984** ‡ | **57604** |'); continue
        print('|', str(s).replace(' ', '').replace(',)', ')'), '|', e, '|', ii, '|', iii, '|', NSTAR, '|', t, '|', t + 48620, '|')
    order = sorted(ROW.items(), key=lambda kv: -kv[1])
    print('largest rows:', order[:8]); print('rows at most 8984:', sum(1 for v in ROW.values() if v <= 8984), 'of', len(ROW))
    print('rows above 8984 (open):', [(k, v) for k, v in order if v > 8984])
