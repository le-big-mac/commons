"""Tables by structure for seventeen and sixteen elements (role T17).  Numbers of signings.
Adapted from the fifteen-element text's tables15.py (same two tools); the numbers n, om and the groups
without a single element are those of part 2 of result.md."""
from math import comb
from functools import lru_cache
from lib17 import partitions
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
    """dict structure -> bound; structure = (tuple of full groups, R)"""
    gs = groups5(m); out = {}
    def rec(start, chosen, left):
        if chosen:
            R = left
            if R % 2 == 0:
                def sums(k, tot):
                    if k == len(chosen):
                        return 1 if (tot != 0 or not need_nonzero_sum) else 0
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
    """n[r]: patterns of a subclass of r >= 2 elements of a full group with a single element, given the sign v;
    om[u]: patterns of an occupied subclass of u elements in a group that is not full;
    nosingle[s]: patterns of a full group without a single element"""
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
    return out
def top(d, k=8): return sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[:k]
def nonzero(d): return sorted([kv for kv in d.items() if kv[1]], key=lambda kv: (-kv[1], kv[0]))
# at powers of 5 (level of 7): n(r) = half of the largest |P5| of r+1 elements; om(u) = the largest |P5| of u elements
N5POW = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466}
OM5POW = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254}
# at any divisor prime to 3 (levels of 11, 13): n(r) = half of the largest |N| of r+1 elements; om(u) = the largest |N| of u
NANY = {2: 0, 3: 3, 4: 1, 5: 10, 6: 4, 7: 35}
OMANY = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20}
T5_17 = pure5(17, False); T5_16 = pure5(16, True); T5_11 = pure5(11, False); T5_12 = pure5(12, True)
NS17 = {(2,) * 7: 130, (3,) + (2,) * 6: 2, (4,) + (2,) * 6: 392, (3, 3) + (2,) * 5: 2,
        (5,) + (2,) * 6: 192, (4, 3) + (2,) * 5: 8, (3, 3, 3) + (2,) * 4: 2}
NS16 = {(2,) * 7: 2, (3,) + (2,) * 6: 2, (4,) + (2,) * 6: 8, (3, 3) + (2,) * 5: 2}   # outside "sum 0"
T7_17 = level(7, 17, N5POW, OM5POW, NS17); T7_16 = level(7, 16, N5POW, OM5POW, NS16)
T11_17 = level(11, 17, NANY, OMANY, {}); T11_16 = level(11, 16, NANY, OMANY, {})
T13_17 = level(13, 17, NANY, OMANY, {}); T13_16 = level(13, 16, NANY, OMANY, {})
T17_17 = level(17, 17, NANY, OMANY, {})
# ---------- the rows by 3-split
BAD = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654}
NUP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34}                  # N' of an even number of elements
NU = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1204}
for r, v in NUP.items(): NU[r] = comb(r, r // 2) + v
N17CRUDE = max(T5_17.values()) + max(T7_17.values()) + max(T11_17.values()) + max(T13_17.values()) + max(T17_17.values())
N17 = max(T5_17.values()) + 924 + max(T11_17.values()) + max(T13_17.values()) + max(T17_17.values())   # Lemma B17, last clause: heavy at 5 gives 924 at 7
N17NOT5 = sorted(set(T5_17.values()))[-2] + max(T7_17.values()) + max(T11_17.values()) + max(T13_17.values()) + max(T17_17.values())
assert N17NOT5 <= N17
def row(split):
    """(N, II outside N, III) for a 3-split other than (15,1,1); bounds"""
    s = [c for c in split if c > 0]
    if len(s) == 1: return (N17, 0, 0)
    if len(s) == 2:
        a, b = s
        if b == 1: return (N17, 0, 0)
        return (N17, 0, BAD[a] * BAD[b])
    a, b, c = s
    if c == 1: return (N17, 2 * (NU[a + 1] // 2) * (NU[b + 1] // 2), 0)
    III = BAD[a] * BAD[b] * BAD[c]
    if a % 2 and b % 2 and c % 2:
        M = 0
        for t in range(-c, c + 1, 2): M += comb(a, (a + t) // 2) * comb(b, (b + t) // 2) * comb(c, (c + t) // 2)
        II = M + NUP[a + b] * 2 ** c + NUP[a + c] * 2 ** b + NUP[b + c] * 2 ** a
    else:
        odd = [x for x in s if x % 2][0]; ev = [x for x in s if x % 2 == 0]
        II = min(NU[ev[0] + odd] * 2 ** ev[1], NU[ev[1] + odd] * 2 ** ev[0])
    return (N17, II, III)
SPLITS = [(17,)] + [(a, 17 - a) for a in range(16, 8, -1)] + [(a, b, 17 - a - b) for a in range(15, 5, -1) for b in range(a, 0, -1) if 0 < 17 - a - b <= b]
ROW = {s: sum(row(s)) for s in SPLITS if s != (15, 1, 1)}
ROW[(15, 1, 1)] = 17394
if __name__ == '__main__':
    print('seventeen, pure powers of 5:', top(T5_17, 10))
    print('sixteen, pure powers of 5, sum not 0:', top(T5_16, 14))
    print('eleven, pure powers of 5:', nonzero(T5_11))
    print('twelve, pure powers of 5, sum not 0:', nonzero(T5_12))
    print('seventeen, level of 7:', top(T7_17, 12))
    print('sixteen, level of 7 (outside sum 0 for the groups without a single element):', nonzero(T7_16))
    print('seventeen, level of 11:', nonzero(T11_17)); print('sixteen, level of 11:', nonzero(T11_16))
    print('seventeen, level of 13:', nonzero(T13_17)); print('sixteen, level of 13:', nonzero(T13_16))
    print('seventeen, level of 17:', nonzero(T17_17))
    print('N17 =', N17, ' (sum of the five largest:', N17CRUDE, '; not heavy at 5:', N17NOT5, ')  number of 3-splits:', len(SPLITS))
    print('| 3-split | N | II outside N | III | total |'); print('|---|---|---|---|---|')
    for s in SPLITS:
        if s == (15, 1, 1): print('| (15,1,1) | main case | | | 17394 |'); continue
        N, II, III = row(s); print('|', str(s).replace(' ', '').replace(',)', ')'), '|', N, '|', II, '|', III, '|', N + II + III, '|')
    big = max((v, s) for s, v in ROW.items() if s != (15, 1, 1)); print('largest row other than (15,1,1):', big)
    s5 = sorted(set(T5_17.values())); s7 = sorted(set(T7_17.values())); s11 = sorted(set(T11_17.values())); s13 = sorted(set(T13_17.values()))
    y5 = max(T5_16.values()); y7 = max(T7_16.values()); y11 = max(T11_16.values()); y13 = max(T13_16.values())
    print('largest and second: at 5:', s5[-1], s5[-2], ' at 7:', s7[-1], s7[-2], ' at 11:', s11[-1], s11[-2], ' at 13:', s13[-1], s13[-2])
    print('sixteen elements outside sum 0: at 5:', y5, ' at 7:', y7, ' at 11:', y11, ' at 13:', y13)
    X = 2 * comb(15, 8)
    print('X =', X)
    print('main case, heavy at 5 and at 7:', X, '+', s5[-1], '+ (924 + 70) + 76 + 20 + 2 =', X + s5[-1] + 924 + 70 + 76 + 20 + 2)
    print('main case, heavy at 5, not at 7:', X, '+', s5[-1], '+', s7[-2], '+', y7, '+', s11[-1] + y11, '+', s13[-1], '+ 2 =', X + s5[-1] + s7[-2] + y7 + s11[-1] + y11 + s13[-1] + 2)
    print('main case, not heavy at 5:', X, '+', s5[-2], '+', y5, '+', s7[-1], '+', y7, '+', s11[-1] + y11, '+', s13[-1] + y13, '+ 2 =', X + s5[-2] + y5 + s7[-1] + y7 + s11[-1] + y11 + s13[-1] + y13 + 2)
