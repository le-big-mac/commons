"""Role T19.  Crude tables by structure for nineteen and eighteen elements at divisors prime to 3, and the rows of
the first splits other than (17,1,1).  Numbers of signings.  The functions partitions, pure5, level and row are those
of the seventeen-element text's tables17.py (copied; row with the numbers for nineteen); the rule for a full group
of 7 without a single element (nosingle7) is written here (part 2 of result.md, "the two tools")."""
from math import comb
from functools import lru_cache
def partitions(total, parts, maxpart=None):
    if maxpart is None: maxpart = total
    if parts == 0:
        if total == 0: yield ()
        return
    for first in range(min(maxpart, total - parts + 1), 0, -1):
        for rest in partitions(total - first, parts - 1, first): yield (first,) + rest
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
        if 1 not in s: return nosingle(s)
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
N5POW = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: 165, 13: 1733}
OM5POW = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932}
# at any divisor prime to 3 (levels of 11, 13, 17): n(r) = half of the largest |N| of r+1 elements; om(u) = the largest |N| of u
NANY = {2: 0, 3: 3, 4: 1, 5: 10, 6: 4, 7: 35, 8: 13, 9: 127}
OMANY = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70}
def nosingle7(s, outside_sum0=False):
    """a full group at a level of 7 without a single element.  Its subclasses of two elements have one sum of signs
    (0, 2 or -2).  A subclass T of r >= 3 elements has, given the signs of one subclass P of two, at most om(r+2)/2
    patterns ((eps|T, -eps|P) lies in P5 of r+2 elements, a set closed under negation).  Sum 2 or -2: 2 * prod.
    Sum 0: 2^c * prod (c subclasses of two), but none if some subclass has three elements (five equal signs), and,
    for the table of eighteen elements outside "sum 0" (outside_sum0), none if all sizes are even (then the whole
    signing has sum 0: part 2 of the text)."""
    c = sum(1 for r in s if r == 2); assert c >= 1 and len(s) == 7 and min(s) >= 2
    w = 1
    for r in s:
        if r >= 3: w *= OM5POW[r + 2] // 2
    if 3 in s or (outside_sum0 and all(r % 2 == 0 for r in s)): return 2 * w
    return 2 * w + 2 ** c * w
def nosingle7_18(s): return nosingle7(s, True)
T5_19 = pure5(19, False); T5_18 = pure5(18, True)
T7_19 = level(7, 19, N5POW, OM5POW, nosingle7); T7_18 = level(7, 18, N5POW, OM5POW, nosingle7_18)
T7_19[((7, 2, 2, 2, 2, 2, 2), 0)] += 128      # the one structure in which a second live level of 7 has signings
T11_19 = level(11, 19, NANY, OMANY, None); T11_18 = level(11, 18, NANY, OMANY, None)
T13_19 = level(13, 19, NANY, OMANY, None); T13_18 = level(13, 18, NANY, OMANY, None)
T17_19 = level(17, 19, NANY, OMANY, None); T17_18 = level(17, 18, NANY, OMANY, None)
T19_19 = level(19, 19, NANY, OMANY, None)
# ---------- the rows by 3-split
BAD = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654, 16: 15218, 17: 17394}
NUP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136}                  # N' of an even number of elements
NU = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1204, 17: 4448}
for r, v in NUP.items(): NU[r] = comb(r, r // 2) + v
MAX5, MAX7, MAX11, MAX13, MAX17, MAX19 = (max(t.values()) for t in (T5_19, T7_19, T11_19, T13_19, T17_19, T19_19))
N19 = MAX5 + MAX7 + MAX11 + MAX13 + MAX17 + MAX19
M = 19
def row(split):
    """(N, II outside N, III) for a 3-split other than (17,1,1); bounds"""
    s = [c for c in split if c > 0]
    if len(s) == 1: return (N19, 0, 0)
    if len(s) == 2:
        a, b = s
        if b == 1: return (N19, 0, 0)
        return (N19, 0, BAD[a] * BAD[b])
    a, b, c = s
    if c == 1: return (N19, 2 * (NU[a + 1] // 2) * (NU[b + 1] // 2), 0)
    III = BAD[a] * BAD[b] * BAD[c]
    if a % 2 and b % 2 and c % 2:
        Msum = 0
        for t in range(-c, c + 1, 2): Msum += comb(a, (a + t) // 2) * comb(b, (b + t) // 2) * comb(c, (c + t) // 2)
        II = Msum + NUP[a + b] * 2 ** c + NUP[a + c] * 2 ** b + NUP[b + c] * 2 ** a
    else:
        odd = [x for x in s if x % 2][0]; ev = [x for x in s if x % 2 == 0]
        II = min(NU[ev[0] + odd] * 2 ** ev[1], NU[ev[1] + odd] * 2 ** ev[0])
    return (N19, II, III)
SPLITS = [(M,)] + [(a, M - a) for a in range(M - 1, M // 2, -1)] + [(a, b, M - a - b) for a in range(M - 2, 0, -1) for b in range(a, 0, -1) if 0 < M - a - b <= b]
if __name__ == '__main__':
    print('nineteen, pure powers of 5:', top(T5_19, 8))
    print('eighteen, pure powers of 5, sum not 0:', top(T5_18, 8))
    print('nineteen, level of 7:', top(T7_19, 10))
    print('nineteen, level of 7, the full groups without a single element:', nonzero({k: v for k, v in T7_19.items() if 1 not in k[0]}))
    print('eighteen, level of 7 (the full groups without a single element: outside sum 0):', top(T7_18, 8))
    print('eighteen, level of 7, the full groups without a single element:', nonzero({k: v for k, v in T7_18.items() if 1 not in k[0]}))
    print('nineteen, level of 11:', top(T11_19, 6)); print('eighteen, level of 11:', top(T11_18, 6))
    print('nineteen, level of 13:', top(T13_19, 5)); print('eighteen, level of 13:', top(T13_18, 5))
    print('nineteen, level of 17:', nonzero(T17_19)); print('eighteen, level of 17:', nonzero(T17_18)); print('nineteen, level of 19:', nonzero(T19_19))
    s5 = sorted(set(T5_19.values())); s7 = sorted(set(T7_19.values()))
    print('largest and second: at 5:', s5[-1], s5[-2], ' at 7:', s7[-1], s7[-2], '; structures with the largest at 5:', [k for k, v in T5_19.items() if v == s5[-1]], 'at 7:', [k for k, v in T7_19.items() if v == s7[-1]])
    print('N19 = %d + %d + %d + %d + %d + %d = %d' % (MAX5, MAX7, MAX11, MAX13, MAX17, MAX19, N19))
    y5 = max(T5_18.values()); y7 = max(T7_18.values()); y11 = max(T11_18.values()); y13 = max(T13_18.values()); y17 = max(T17_18.values())
    print('eighteen elements: at 5 (one level, sum not 0):', y5, ' at 7:', y7, ' at 11:', y11, ' at 13:', y13, ' at 17:', y17)
    X = 2 * comb(17, 9); rest = MAX11 + MAX13 + MAX17 + MAX19
    print('X =', X)
    b1 = X + s5[-2] + MAX7 + rest + 4 * y5 + y7 + y11 + y13 + y17
    print('3-split (17,1,1), not heavy at 5: %d + %d + %d + %d + (4*%d + %d + %d + %d + %d) = %d' % (X, s5[-2], MAX7, rest, y5, y7, y11, y13, y17, b1))
    b2 = X + s5[-1] + s7[-2] + rest + y7 + y11 + y13 + y17
    print('3-split (17,1,1), heavy at 5, not at 7: %d + %d + %d + %d + (%d + %d + %d + %d) = %d' % (X, s5[-1], s7[-2], rest, y7, y11, y13, y17, b2))
    assert b1 < 65526 and b2 < 65526
    print('| 3-split | N | II outside N | III | total |'); print('|---|---|---|---|---|')
    big = (0, None)
    for s in SPLITS:
        if s == (17, 1, 1): print('| (17,1,1) | main case | | | 65526 |'); continue
        N, II, III = row(s); print('|', str(s).replace(' ', '').replace(',)', ')'), '|', N, '|', II, '|', III, '|', N + II + III, '|')
        big = max(big, (N + II + III, s)); assert N + II + III < 65526
    print('number of 3-splits:', len(SPLITS), ' largest row other than (17,1,1):', big)
