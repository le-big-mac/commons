"""T20: tables by structure for twenty elements at divisors prime to 3 (Lemmas C20 and N20), and the rows by 3-split.
The two counting tools are T18's Tools 1 and 2 (there: T15's and T17's), and the functions `partitions`, `allparts`,
`groups5`, `pure5`, `level` are copied from T18's tables18.py (round19/t18), with twenty for eighteen; the numbers n, om
are those of part 2 of result.md.  New here: `nosingle7` (the full groups of 7 without a single element, twenty
elements), `pure7_20`, the list T of Lemma C20 (5), and the rows for twenty."""
from math import comb
from functools import lru_cache
import itertools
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
    """dict (tuple of full groups with sizes of one parity, R) -> the bound of Tool 1"""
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
    """Tool 2: (sizes of a full group with a single element, R) -> 2 * prod n(r_t) * W(R)"""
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
            for s in partitions(tot, q):
                if 1 in s: best = max(best, full(s) * W(R - tot))
        return best
    out = {}
    for tot in range(q, m + 1):
        for s in partitions(tot, q):
            if 1 in s: out[(s, m - tot)] = full(s) * W(m - tot)
    return out, W
def top(d, k=8): return sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[:k]
def nonzero(d): return sorted([kv for kv in d.items() if kv[1]], key=lambda kv: (-kv[1], kv[0]))
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
# ---------- powers of 5 for thirteen and fifteen elements (Lemma A13 is T18's; Lemma A15 is proved in part 2)
T5_13 = pure5(13, False); A13 = max(T5_13.values()); assert A13 == 252
T5_15 = pure5(15, False); A15 = max(T5_15.values())
# ---------- Tool 2 numbers.  n(r): half of the largest number of signings of r+1 elements bad at a member of D;
# om(u): the largest number of signings of u elements bad at a member of D.
# D = the powers of 5 (1 included): for the level of 7
N5POW = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: A13 // 2, 13: (3432 + 34) // 2, 14: A15 // 2}
OM5POW = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932, 13: A13}
# D = all positive integers prime to 3: for the levels of 11, 13, 17, 19
NANY = {2: 0, 3: 3, 4: 1, 5: 10, 6: 4, 7: 35, 8: 13, 9: 127, 10: 46}
OMANY = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26}
# D = the powers of 7 (1 included), which serves for the numbers prime to 15 as well (part 2): Lemma N20 (a)
N15 = {2: 0, 3: 3, 4: 0, 5: 10, 6: 1, 7: 35, 8: 3, 9: 126, 10: 10}
OM15 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 0, 6: 20, 7: 2, 8: 70, 9: 6}
T5_20 = pure5(20, True)
T7_20, W7 = level(7, 20, N5POW, OM5POW, {})
T11_20, W11 = level(11, 20, NANY, OMANY, {})
T13_20, W13 = level(13, 20, NANY, OMANY, {})
T17_20, W17 = level(17, 20, NANY, OMANY, {})
T19_20, W19 = level(19, 20, NANY, OMANY, {})
T11_15, _w = level(11, 20, N15, OM15, {}); T13_15, _w = level(13, 20, N15, OM15, {}); T17_15, _w = level(17, 20, N15, OM15, {})
# ---------- the full groups of 7 without a single element (twenty elements), signings OUTSIDE F_0 bad at 7^l 5^k
def nosingle7(s, R):
    """s: seven sizes >= 2 (non-increasing), R = 20 - sum(s).  Bound of part 2 (proof of Lemma C20, q = 7)."""
    WR = {0: 1, 1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20}[R]
    if WR == 0: return 0
    assert s[-1] == 2 and max(s) <= 8
    rest = list(s[:-1])                       # the subclasses other than one pair P
    tot = 0
    for sigma in (2, 0):                      # sigma(P) = +-2 (2 patterns of P) or 0 (2 patterns of P)
        w = 2
        for r in rest:
            if r == 2: w *= 1 if sigma else 2
            elif r == 3: w *= 1 if sigma else 0
            elif r in (4, 6): w *= comb(r, r // 2 + 1) if sigma else comb(r, r // 2)
            elif r == 5: w *= 3
            elif r == 7: w *= 10
            elif r == 8: w *= comb(8, 5) if sigma else comb(8, 4)
        allzero = sigma == 0 and all(r % 2 == 0 for r in s) and R != 5
        tot += 0 if allzero else w * WR
    if 8 in s: tot += 2 * 2 ** (len([r for r in rest if r == 2])) * WR     # (eps|T_8, -eps|P) in N'(ten elements): at most 2
    return tot
NS20 = {}
for tot in range(14, 21):
    for s in partitions(tot, 7):
        if min(s) >= 2: NS20[(s, 20 - tot)] = nosingle7(s, 20 - tot)
def pure7_20():
    """signings of twenty elements outside sum 0 bad at 7^l, by the structure of level l (Tool 1's argument for 7)"""
    out = {}
    for tot in range(14, 21):
        for s in partitions(tot, 7):
            if all(r % 2 == 0 for r in s):
                w = 2
                for r in s: w *= comb(r, (r + 2) // 2)
                R = 20 - tot; out[((s,), R)] = w * Z(R)
    odd = [s for tot in range(7, 14) for s in partitions(tot, 7) if all(r % 2 for r in s)]
    for a in range(len(odd)):
        for b in range(a, len(odd)):
            R = 20 - sum(odd[a]) - sum(odd[b])
            if R < 0 or R % 2: continue
            w = 2
            for r in odd[a] + odd[b]: w *= comb(r, (r + 1) // 2)
            out[((odd[a], odd[b]), R)] = w * Z(R)
    return out
T7PURE = pure7_20(); A7 = max(T7PURE.values())
M5, M7S, M7N, M11, M13, M17, M19 = max(T5_20.values()), max(T7_20.values()), max(NS20.values()), max(T11_20.values()), max(T13_20.values()), max(T17_20.values()), max(T19_20.values())
M7 = max(M7S, M7N)
A11, A13P, A17P = max(T11_15.values()), max(T13_15.values()), max(T17_15.values())
HEAVY = {k: v for k, v in T5_20.items() if v > 1024}
SECOND5 = max(v for v in T5_20.values() if v <= 1024)
if __name__ == '__main__':
    print('thirteen, pure powers of 5:', top(T5_13, 4), ' A13 =', A13)
    print('fifteen, pure powers of 5:', top(T5_15, 8), ' A15 =', A15)
    print('twenty, pure powers of 5, sum not 0:', top(T5_20, 24))
    print('twenty, level of 7, a full group with a single element:', top(T7_20, 16))
    print('twenty, level of 7, the full groups without a single element:', sorted(NS20.items(), key=lambda kv: -kv[1]))
    print('W7:', [W7(r) for r in range(14)])
    print('twenty, level of 11:', nonzero(T11_20)[:12], ' number of structures with a number:', len(nonzero(T11_20)))
    print('twenty, level of 13:', nonzero(T13_20)); print('twenty, level of 17:', nonzero(T17_20)); print('twenty, level of 19:', nonzero(T19_20))
    print('twenty, pure powers of 7, sum not 0:', top(T7PURE, 12))
    print('twenty, level of 11 at divisors prime to 15:', nonzero(T11_15)); print('twenty, level of 13 at divisors prime to 15:', nonzero(T13_15)); print('twenty, level of 17 at divisors prime to 15:', nonzero(T17_15))
    print('M5, M7 (single; no single), M11, M13, M17, M19 =', M5, M7S, M7N, M11, M13, M17, M19, ' A7, A11, A13P, A17P =', A7, A11, A13P, A17P)
    print('heavy structures of 5 (more than 1024):', sorted(HEAVY.items(), key=lambda kv: -kv[1]), ' the next:', SECOND5)
    print('not heavy: at most', SECOND5, '+', M7, '+', M11, '+', M13, '+', M17, '=', SECOND5 + M7 + M11 + M13 + M17)
# ====================== the rows by 3-split (Rules R0 to R6 for twenty elements; part 2 of result.md)
M = lambda r: comb(r, r // 2)
BADO = {1: 0, 2: 0, 3: 2, 4: 0, 5: 8, 6: 2, 7: 28, 8: 8, 9: 96, 10: 40, 11: 344, 12: 154, 13: 1260, 14: 614, 15: 4654, 16: 2348, 17: 17394, 18: 8984, 19: 65526}
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544}
NUODD = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1202, 17: 4448, 19: 16668}
NU = lambda r: NUODD[r] if r % 2 else Z(r) + NP[r]
OS = {1: 0, 3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 4384, 17: 17394}     # os(17): no lemma; the trivial number (it enters the row (17,3) only, which goes by Lemma L173)
BADALL = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078}      # all bad signings: beta(r) 2^r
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
    us = []; ts = []
    for i in range(3):
        x = s[i]; y, z = [s[j] for j in range(3) if j != i]
        t = min(NP[x + y] * (NP[x + z] // 2), NP[x + z] * (NP[x + y] // 2)); ts.append(t)
        us.append(min(t, NP[x + y] * M(z), NP[x + z] * M(y)))
    return min(sum(ts), sum(us) + min(ts))
# ---- Lemma L173 (the row (17,3)), statements only
L17S = 4448 + 136                                   # seventeen elements, 3-split (15,1,1): bad signings with a sum other than +-3
L173 = max(17394 + L17S, 2 * 15344); assert L173 == 30688
# ---- Lemma L155 (the row (15,5)), by the level; II(C) <= 2796 and III(C) <= 2520 for a class of fifteen that is not (13,1,1)
L155CASES = {'K (3,1,1), j_K < j_C': 8 * 1202, 'K (3,1,1), j_K = j_C, C (13,1,1)': 2 * 1202 + 3 * 3432 + 6 * 34,
             'K (3,1,1), j_K = j_C, C other': 2 * 1202 + 6 * 2796, 'K (3,1,1), j_K > j_C': 2 * 4654 + 6 * 2520,
             'K (3,2), j_K >= j_C': 2 * 4654 + 4 * 2520, 'K (3,2), j_K < j_C': 2 * 1202 + 4 * 4654, 'K other': 2 * 4654}
L155 = max(L155CASES.values()); assert L155 == 24428
# ---- Lemma P108 (a class of ten and a class of eight bad at one divisor)
BAD10 = {(6, 2, 2): 40, (7, 3): 38, (4, 4, 2): 34, (5, 5): 34, (4, 3, 3): 38, (8, 2): 18, (5, 3, 2): 30, (6, 4): 14, (9, 1): 2, (8, 1, 1): 28, (7, 2, 1): 2, (6, 3, 1): 26, (5, 4, 1): 22, (10,): 2}   # N1's Theorem 5 (as T18's Lemma P106 quotes it)
S8 = {(6, 2): (4, 40), (5, 3): (8, 6), (4, 3, 1): (6, 0), (4, 2, 2): (8, 24), (3, 3, 2): (6, 4)}     # T16's Lemma S8: (|O| at most, M at most)
def mprod(sp):
    w = 1
    for r in sp: w *= BADALL[r]
    return w
def _p108():
    out = {'O_K empty': 70 * 40}
    for sp, (o, m) in S8.items(): out[('K', sp, 'j_K <= j_C')] = o * 292 + m * 40 + (70 - m) * 2
    out[('K', (6, 1, 1), 'j_K <= j_C')] = max(o * 292 + (8 - o) * 40 + (70 - (8 - o)) * 2 for o in range(1, 9))
    for sp, o in BAD10.items():
        if sp != (10,): out[('C', sp, 'j_K > j_C')] = 8 * mprod(sp) + 70 * o
    return out
P108CASES = _p108(); P108 = max(P108CASES.values()); assert P108 == 3504 and P108CASES[('C', (6, 2, 2), 'j_K > j_C')] == 3504
# ---- Lemma P126 (a class of twelve and a class of six bad at one divisor)
def _p126():
    out = {'O_K empty': 20 * 154, 'j_K <= j_C': 2 * 1078 + 8 * 154 + 12 * 8}
    two = {(10, 2): 8 + 292 * 2 - 252 * 2, (8, 4): 8 + 78 * 6 - 70 * 6, (6, 6): 8 + 22 * 22 - 20 * 20}
    for k in range(2, 4):
        for sp in partitions(12, k):
            o = two.get(sp, 154); out[sp] = 2 * mprod(sp) + 20 * o
    return out, two
P126CASES, P126TWO = _p126(); P126 = max(P126CASES.values()); assert P126 == 3704 and P126CASES[(8, 2, 2)] == 3704 and P126TWO == {(10, 2): 88, (8, 4): 56, (6, 6): 92}
# ---- Lemma P866 (a class of eight and two classes of six bad at one divisor): the largest value of
# sum over nonempty S of prod_{t in S} |O_t| * prod_{t not in S} (z_t if j_t <= max_{u in S} j_u else Z_t)
def _formula(O, z, Zf, j):
    tot = 0; k = len(O)
    for S in itertools.product((0, 1), repeat=k):
        if not any(S): continue
        js = max(j[t] for t in range(k) if S[t]); w = 1
        for t in range(k): w *= O[t] if S[t] else (z[t] if j[t] <= js else Zf[t])
        tot += w
    return tot
def _p866():
    copt = [(o, m) for o, m in S8.values()] + [(o, 8 - o) for o in range(1, 9)] + [(0, 70)]
    sopt = [(2, 8), (0, 20)]
    best = (0, None)
    for (oc, mc) in copt:
        for (o1, z1) in sopt:
            for (o2, z2) in sopt:
                for j in itertools.product(range(3), repeat=3):
                    v = _formula((oc, o1, o2), (mc, z1, z2), (70, 20, 20), j)
                    if v > best[0]: best = (v, ((oc, mc), (o1, z1), (o2, z2), j))
    return best
P866, P866AT = _p866()
assert _formula((8, 2), (24, 8), (70, 20), (0, 1)) == 224          # the same sum for a class of eight and one of six is T16's 224 (Lemma P86)
def row(split):
    """(equal sums, II other, III) outside F_0; the row is their sum + |N'(B)| <= NSTAR"""
    s = [c for c in split if c > 0]
    if len(s) == 1: return (0, 0, 0)
    if len(s) == 2:
        a, b = s
        if b == 1: return (0, 0, 0)
        if (a, b) == (17, 3): return (0, 0, L173)
        if (a, b) == (15, 5): return (0, 0, L155)
        if a % 2 == 0: return (0, 0, (Z(a) + BADO[a]) * (Z(b) + BADO[b]) - Z(a) * Z(b))          # R2
        return (0, 0, PP(a, b))                                                                # R3
    a, b, c = s
    if c == 1: return (0, 2 * (NU(a + 1) // 2) * (NU(b + 1) // 2), 0)                           # R5
    if a % 2 == 0 and b % 2 == 0 and c % 2 == 0:
        III = (Z(a) + BADO[a]) * (Z(b) + BADO[b]) * (Z(c) + BADO[c]) - Z(a) * Z(b) * Z(c)        # R2
        if tuple(s) == (12, 6, 2): III = 2 * P126
        if tuple(s) == (10, 8, 2): III = 2 * P108
        if tuple(s) == (10, 6, 4): III = 6 * 976             # T18's Lemma P106
        if tuple(s) == (8, 8, 4): III = 6 * 816              # T18's Lemma P88
        if tuple(s) == (8, 6, 6): III = P866
        return (equal_sums(s), sprime(s), III)                                                 # R4
    x = [r for r in s if r % 2 == 0][0]; y, z = [r for r in s if r % 2]
    II = min(NU(x + y) * min(NU(x + z) // 2, M(z) + NP[y + z] // 2, 2 ** z), NU(x + z) * min(NU(x + y) // 2, M(y) + NP[y + z] // 2, 2 ** y))
    III = Z(x) * PP(y, z) + BADO[x] * BADO[y] * BADO[z]                                        # R6
    return (0, II, III)
def row_rules_only(split):
    s = tuple(c for c in split if c > 0)
    if s == (17, 3): return (0, 0, PP(17, 3))
    if s == (15, 5): return (0, 0, PP(15, 5))
    if len(s) == 3 and all(r % 2 == 0 for r in s):
        a, b, c = s; return (equal_sums(list(s)), sprime(list(s)), (Z(a) + BADO[a]) * (Z(b) + BADO[b]) * (Z(c) + BADO[c]) - Z(a) * Z(b) * Z(c))
    return row(split)
NSTAR = 2178; LIMIT = 219190 - 184756; assert LIMIT == 34434 and comb(20, 10) == 184756
assert NSTAR == max(v for v in HEAVY.values()) + A7 and SECOND5 + M7 + M11 + M13 + M17 == 2076
SPLITS = [(20,)] + [(a, 20 - a) for a in range(19, 9, -1)] + [(a, b, 20 - a - b) for a in range(18, 6, -1) for b in range(a, 0, -1) if 0 < 20 - a - b <= b]
assert len(SPLITS) == 44
ROW = {s: sum(row(s)) + NSTAR for s in SPLITS}; ROWOLD = {s: sum(row_rules_only(s)) + NSTAR for s in SPLITS}
if __name__ == '__main__':
    print('Lemma L173:', L173, ' Lemma L155 by case:', L155CASES)
    print('Lemma P108 by case:', P108CASES); print('Lemma P126 by case:', P126CASES)
    print('Lemma P866:', P866, 'at (|O|, z) of the eight and the two sixes and the order of the levels:', P866AT)
    print('| 3-split | equal sums | II other | III | N′ | row | row + 184756 | |'); print('|---|---|---|---|---|---|---|---|')
    for s in SPLITS:
        e, ii, iii = row(s); t = ROW[s]; o = row_rules_only(s)[2]
        print('|', str(s).replace(' ', '').replace(',)', ')'), '|', e, '|', ii, '|', iii if o == iii else '%d; %d †' % (o, iii), '|', NSTAR, '|', t if o == iii else '%d; %d †' % (ROWOLD[s], t), '|', t + 184756, '|', 'closed' if t <= LIMIT else '**open** (%d above)' % (t - LIMIT), '|')
    order = sorted(ROW.items(), key=lambda kv: -kv[1])
    print('rows at most 34434:', sum(1 for v in ROW.values() if v <= LIMIT), 'of', len(ROW), ' by the Rules alone:', sum(1 for v in ROWOLD.values() if v <= LIMIT))
    print('open rows:', [(k, v) for k, v in order if v > LIMIT]); print('open by the Rules alone:', [(k, v) for k, v in sorted(ROWOLD.items(), key=lambda kv: -kv[1]) if v > LIMIT])
    print('closed rows with the least room:', [(k, LIMIT - v) for k, v in sorted(ROW.items(), key=lambda kv: -kv[1]) if v <= LIMIT][:6])
    print('upper end: 184756 +', order[0][1], '=', 184756 + order[0][1], 'of', 2 ** 20)
# ====================== ADDED AFTER THE REFEREES' REPORTS (30 November 2026): the referees' statements, as numbers
# ---- Remark R1 (the first referee's): not one heavy group of 5  =>  |N'| <= 1906
_t7 = sorted(T7_20.items(), key=lambda kv: -kv[1])
assert [k for k, v in _t7 if v > 762] == [((11, 4, 1, 1, 1, 1, 1), 0), ((14, 1, 1, 1, 1, 1, 1), 0)] and _t7[2][1] == 762 and M7N == 306
assert [k for k, v in T5_15.items() if v > 762] == [(((11, 1, 1, 1, 1),), 0)] and sorted(T5_15.values())[-2] == 756
T5_12 = pure5(12, False); TWELVE_FULL = max(T5_12.values())        # twelve elements bad at 5^k, a group at level k full
assert TWELVE_FULL == 104 and Z(10) * Z(2) == 504 and Z(12) == 924
R1A = SECOND5 + 762 + M11 + M13 + M17; R1B = M7 + M11 + M13 + M17; R1 = max(R1A, R1B)
assert (R1A, R1B, R1) == (1906, 1052, 1906)
R2A, R2B = 1584 + 128 + 128, 1584 + 112 + 128 + 2; R2 = max(R2A, R2B); assert (R2A, R2B) == (1840, 1826)
_p7 = sorted(set(T7PURE.values()), reverse=True); assert _p7[:3] == [128, 120, 112]
NOT444 = max(1920 + 128, 1800 + 128, 1792 + 128, 1680 + 128, 1680 + 128 + 96, R2, R1); assert NOT444 == 2048
UNDER444_SECOND = 2050 + max(_p7[1], A11 + A13P); assert UNDER444_SECOND == 2170 and A11 + A13P == 26
# ---- Remark R4' (the third referee's 5.1): |S'| <= min over C of t_C + u_A + u_B
def sprime2(s):
    us = []; ts = []
    for i in range(3):
        x = s[i]; y, z = [s[j] for j in range(3) if j != i]
        t = min(NP[x + y] * (NP[x + z] // 2), NP[x + z] * (NP[x + y] // 2)); ts.append(t)
        us.append(min(t, NP[x + y] * M(z), NP[x + z] * M(y)))
    return min(sum(ts), min(ts[c] + sum(us) - us[c] for c in range(3)))
EVEN3 = [s for s in SPLITS if len(s) == 3 and all(r % 2 == 0 for r in s)]
SP2 = {s: sprime2(list(s)) for s in EVEN3}
assert {s: (sprime(list(s)), SP2[s]) for s in EVEN3 if SP2[s] != sprime(list(s))} == {(10, 8, 2): (1080, 1072), (10, 6, 4): (884, 850)}
# ---- Lemma P88' (the second referee's E1 (a)): two classes of eight, at most 752 pairs
S8ALL = dict(S8); S8ALL.update({(4, 4): (0, 36), (7, 1): (0, 70), (5, 2, 1): (0, 70), (8,): (0, 70)})
def _p88():
    out = {}
    for sp in [(4, 2, 2), (5, 3), (6, 2), (3, 3, 2), (4, 3, 1), (4, 4), (7, 1), (5, 2, 1)]: out[('j_C < j_K', sp)] = 8 * mprod(sp) + 70 * S8ALL[sp][0]
    out[('j_C < j_K', (6, 1, 1))] = 8 * 0 + 70 * 8
    opts = list(S8.values()) + [(o, 8 - o) for o in range(1, 9)]
    out['j_C = j_K, both O not empty'] = max(a * c + b * c + a * d for a, b in opts for c, d in opts)
    out['j_C = j_K, one O empty'] = 8 * 70
    return out
P88CASES = _p88(); P88S = max(P88CASES.values()); assert P88S == 752 and P88CASES[('j_C < j_K', (4, 2, 2))] == 752 and P88CASES['j_C = j_K, both O not empty'] == 448
# ---- Lemma P106' (the second referee's E2): ten and six, at most 928 pairs
P106CASES = {'O_K empty': 40 * 20, 'j_K <= j_C': 2 * 292 + 8 * 40 + 12 * 2}
for sp, o in BAD10.items():
    if sp not in ((10,), (6, 2, 2)): P106CASES[sp] = 2 * mprod(sp) + 20 * o
P106CASES[((6, 2, 2), 'j_6 > j_K')] = 2 * 4 * 22 + 32 * 20 + 8 * 8
P106CASES[((6, 2, 2), 'j_6 = j_K')] = max(2 * 4 * 10 + 32 * 20 + 8 * 8, 2 * 4 * 20 + 32 * 20)
P106CASES[((6, 2, 2), 'j_6 < j_K')] = max(2 * 4 * 10 + 32 * 20 + 8 * 20, 2 * 4 * 20 + 32 * 20)
P106S = max(P106CASES.values()); assert P106S == 928 and max(v for k, v in P106CASES.items() if isinstance(k, tuple) and k[0] == (6, 2, 2)) == 880
# ---- the row (8,8,4) (the second referee's E1 (b), (c)) and the table after the reports
S884H = max((128 * 8 + 128 * 8 + 8 * 8) // 2, 136 * 6 // 2 + 136 * 6 // 2 + 32); assert S884H == 1056 and 136 * 6 // 2 == 408 and 2 * 136 == 272
ROW884 = max(26656 + S884H + 6 * P88S + 2178, 26656 + 1120 + 6 * P88S + NOT444); ROW884_NO_R1 = max(26656 + S884H + 6 * P88S + 2178, 26656 + 1120 + 6 * P88S + 2076)
assert (ROW884, ROW884_NO_R1) == (34402, 34402) and 26656 + 1120 + 6 * P88S + NOT444 == 34336 and 26656 + 1120 + 6 * P88S + 2076 == 34364
def row2(split):
    """the columns after the reports: (equal sums, II other, III); (8,8,4) is not a plain sum (ROW884)"""
    e, ii, iii = row(split); s = tuple(c for c in split if c > 0)
    if s in SP2: ii = SP2[s]
    if s == (10, 6, 4): iii = 6 * P106S
    if s == (8, 8, 4): iii = 6 * P88S
    return (e, ii, iii)
ROW2 = {s: sum(row2(s)) + NSTAR for s in SPLITS}; ROW2[(8, 8, 4)] = ROW884
assert ROW2[(10, 6, 4)] == 26640 + 850 + 6 * 928 + 2178 == 35236 and ROW2[(10, 8, 2)] == 33778 and sum(row2((10, 6, 4))) + NSTAR - 6 * 928 + 6 * 976 == 35524 and 26640 + 884 + 6 * 928 + 2178 == 35270
ROW182_T18 = 2 * 9278 + NSTAR; assert ROW182_T18 == 20734 and (34434 - 2178) // 2 == 16128
E5 = (6272 + 274 + 2 * P88S + 544, 6300 + 160 + 2 * P106S + 544); assert E5 == (8594, 8860)
if __name__ == '__main__':
    print('AFTER THE REPORTS. R1:', R1A, R1B, ' R2:', R2A, R2B, ' largest outside (4,4,4,4,4):', NOT444, ' under it the second value:', UNDER444_SECOND)
    print('P88 by case:', P88CASES); print('P106 by case:', P106CASES)
    print('rows after the reports that differ:', {s: (ROW[s], ROW2[s]) for s in SPLITS if ROW[s] != ROW2[s]})
    o2 = sorted(ROW2.items(), key=lambda kv: -kv[1])
    print('closed:', sum(1 for v in ROW2.values() if v <= LIMIT), ' open:', [(k, v) for k, v in o2 if v > LIMIT], ' upper end:', 184756 + o2[0][1], ' the row (18,2) with O(18) <= 9278:', ROW182_T18, ' at eighteen (8,8,2), (10,6,2):', E5)
