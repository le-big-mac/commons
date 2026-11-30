"""Role T21.  Crude tables by structure for twenty-one elements at divisors prime to 3, and the rows of the first
splits other than (19,1,1).  Numbers of signings.  The functions partitions, allparts, groups5, pure5, level, top,
nonzero are those of the nineteen-element text's tab19.py (copied unchanged; there copied from tables17.py); the
numbers n, omega are extended (see the text, part 2); nosingle7 has one new case, (3,3,3,3,3,3,3); four structures
of a level of 7 get 384 more for one further live level (Lemma L21)."""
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
N5POW = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: 165, 13: 1733, 14: 462, 15: 6503}
OM5POW = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932, 13: 330, 14: 3466}
# at any divisor prime to 3 (levels of 11, 13, 17, 19): n(r) = half of the largest |N| of r+1 elements; om(u) = the largest |N| of u
NANY = {2: 0, 3: 3, 4: 1, 5: 10, 6: 4, 7: 35, 8: 13, 9: 127, 10: 46, 11: 466}
OMANY = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254}
def nosingle7(s):
    """a full group at a level of 7 without a single element (cofactor a power of 5).
    No subclass of two (twenty-one elements: only (3,3,3,3,3,3,3)): two subclasses of three have equal sums of signs
    (six elements, sum 0), so all seven sums are one s: 2 * 3^7 (s = 1, -1) + 2 (s = 3, -3).
    Otherwise (the nineteen-element text's rule): the subclasses of two have one sum (0, 2 or -2); a subclass T of
    r >= 3 elements has, given the signs of one subclass P of two, at most om(r+2)/2 patterns.  Sum 2 or -2: 2 * prod.
    Sum 0: 2^c * prod (c subclasses of two), but none if some subclass has three elements (five equal signs)."""
    assert len(s) == 7 and min(s) >= 2
    c = sum(1 for r in s if r == 2)
    if c == 0:
        assert tuple(s) == (3,) * 7
        return 2 * 3 ** 7 + 2
    w = 1
    for r in s:
        if r >= 3: w *= OM5POW[r + 2] // 2
    if 3 in s: return 2 * w
    return 2 * w + 2 ** c * w
M = 21
T5 = pure5(M, False)
T7 = level(7, M, N5POW, OM5POW, nosingle7)
FURTHER = [((7, 2, 2, 2, 2, 2, 2), 2), ((9, 2, 2, 2, 2, 2, 2), 0), ((7, 4, 2, 2, 2, 2, 2), 0), ((2, 2, 2, 2, 2, 2, 2), 7)]
T7_first = dict(T7)
for key in FURTHER: T7[key] += 384      # the four structures in which one further live level of 7 has signings (Lemma L21)
T11 = level(11, M, NANY, OMANY, None); T13 = level(13, M, NANY, OMANY, None)
T17 = level(17, M, NANY, OMANY, None); T19 = level(19, M, NANY, OMANY, None)
# ---------- the rows by 3-split
BAD = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654, 16: 15218, 17: 17394, 18: 57604, 19: 65526}
NUP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 2412}       # N' of an even number of elements
NU = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1204, 17: 4448, 19: 16668}
for r, v in NUP.items(): NU[r] = comb(r, r // 2) + v
MAX5, MAX7, MAX11, MAX13, MAX17, MAX19 = (max(t.values()) for t in (T5, T7, T11, T13, T17, T19))
N21 = MAX5 + MAX7 + MAX11 + MAX13 + MAX17 + MAX19
TARGET = 248462
def row(split):
    """(N, II outside N, III) for a 3-split other than (19,1,1); bounds"""
    s = [c for c in split if c > 0]
    if len(s) == 1: return (N21, 0, 0)
    if len(s) == 2:
        a, b = s
        if b == 1: return (N21, 0, 0)
        return (N21, 0, BAD[a] * BAD[b])
    a, b, c = s
    if c == 1: return (N21, 2 * (NU[a + 1] // 2) * (NU[b + 1] // 2), 0)
    III = BAD[a] * BAD[b] * BAD[c]
    if a % 2 and b % 2 and c % 2:
        Msum = 0
        for t in range(-c, c + 1, 2): Msum += comb(a, (a + t) // 2) * comb(b, (b + t) // 2) * comb(c, (c + t) // 2)
        II = Msum + NUP[a + b] * 2 ** c + NUP[a + c] * 2 ** b + NUP[b + c] * 2 ** a
    else:
        odd = [x for x in s if x % 2][0]; ev = [x for x in s if x % 2 == 0]
        II = min(NU[ev[0] + odd] * 2 ** ev[1], NU[ev[1] + odd] * 2 ** ev[0])
    return (N21, II, III)
SPLITS = [(M,)] + [(a, M - a) for a in range(M - 1, M // 2, -1)] + [(a, b, M - a - b) for a in range(M - 2, 0, -1) for b in range(a, 0, -1) if 0 < M - a - b <= b]
if __name__ == '__main__':
    print('twenty-one, pure powers of 5:', top(T5, 8))
    print('twenty-one, level of 7:', top(T7, 10))
    print('twenty-one, level of 7, the full groups without a single element (with the 384 where it applies):', nonzero({k: v for k, v in T7.items() if 1 not in k[0]}))
    print('twenty-one, level of 7, the four structures with a further level, first level alone:', [(k, T7_first[k]) for k in FURTHER])
    print('twenty-one, level of 11:', top(T11, 6)); print('twenty-one, level of 13:', top(T13, 6))
    print('twenty-one, level of 17:', nonzero(T17)); print('twenty-one, level of 19:', nonzero(T19))
    s5 = sorted(set(T5.values())); s7 = sorted(set(T7.values()))
    print('largest and second: at 5:', s5[-1], s5[-2], ' at 7:', s7[-1], s7[-2], '; structures with the largest at 5:', [k for k, v in T5.items() if v == s5[-1]], 'at 7:', [k for k, v in T7.items() if v == s7[-1]])
    assert [k for k, v in T5.items() if v == s5[-1]] == [(((17, 1, 1, 1, 1),), 0)] and [k for k, v in T7.items() if v == s7[-1]] == [((15, 1, 1, 1, 1, 1, 1), 0)]
    print('N21 = %d + %d + %d + %d + %d + %d = %d' % (MAX5, MAX7, MAX11, MAX13, MAX17, MAX19, N21))
    X = 2 * comb(19, 10); rest = MAX11 + MAX13 + MAX17 + MAX19
    print('X =', X)
    b1 = X + s5[-2] + MAX7 + rest + 2178
    print('3-split (19,1,1), not heavy at 5: %d + %d + %d + %d + 2178 = %d' % (X, s5[-2], MAX7, rest, b1))
    y = 932 + 92 + 26 + 2
    b2 = X + s5[-1] + s7[-2] + rest + y
    print('3-split (19,1,1), heavy at 5, not at 7: %d + %d + %d + %d + (932 + 92 + 26 + 2 = %d) = %d' % (X, s5[-1], s7[-2], rest, y, b2))
    assert b1 < TARGET and b2 < TARGET
    print('to spare: %d and %d' % (TARGET - b1, TARGET - b2))
    print('| 3-split | N | II outside N | III | total |'); print('|---|---|---|---|---|')
    big = (0, None)
    for s in SPLITS:
        if s == (19, 1, 1): print('| (19,1,1) | main case | | | 248462 |'); continue
        N, II, III = row(s); print('|', str(s).replace(' ', '').replace(',)', ')'), '|', N, '|', II, '|', III, '|', N + II + III, '|')
        big = max(big, (N + II + III, s)); assert N + II + III < TARGET
    print('number of 3-splits:', len(SPLITS), ' largest row other than (19,1,1):', big, ' to spare:', TARGET - big[0])
    NUP[18] = 544; NU[18] = comb(18, 9) + 544
    big2 = max((sum(row(s)), s) for s in SPLITS if s != (19, 1, 1))
    print('with 544 for 2412 (eighteen elements, the eighteen-element text\'s Lemma N18): largest row', big2)
