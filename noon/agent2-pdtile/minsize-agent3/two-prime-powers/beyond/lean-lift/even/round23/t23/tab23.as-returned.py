"""Role T23.  Crude tables by structure for twenty-three elements at divisors prime to 3, the further live level of 7
(Lemma L23), the rows of the first splits other than (21,1,1), and the thresholds for the number X = a bound for N' of
twenty-two elements.  Numbers of signings.  The functions partitions, allparts, groups5, pure5, level, top, nonzero are
the twenty-one-element text's (tab21.py, lines 6 to its "def nonzero", copied unchanged by a command; there from tab19.py);
everything after them is written for this text."""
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
# ---------------------------------------------------------------- the numbers (valid in the sense of Tool B)
# at powers of 5 (level of 7): n(r) = half of a bound for |P5| of r+1 elements; om(u) = a bound for |P5| of u elements
# new against the twenty-one-element text: n(16) = 4448/2 (seventeen elements: |N| <= 4448), n(17) = (48620 + 2412)/2
# (eighteen: sum 0, or N' <= 2412), om(15) = 924 (fifteen: |P5| <= 924), om(16) = 12870 + 136 (sixteen)
N5POW = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: 165, 13: 1733, 14: 462, 15: 6503, 16: 2224, 17: 25516}
OM5POW = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932, 13: 330, 14: 3466, 15: 924, 16: 13006}
# at any divisor prime to 3 (levels of 11, 13, 17, 19, 23); new: n(12) = 330/2, n(13) = (3432 + 34)/2, om(11) = 92, om(12) = 924 + 8
NANY = {2: 0, 3: 3, 4: 1, 5: 10, 6: 4, 7: 35, 8: 13, 9: 127, 10: 46, 11: 466, 12: 165, 13: 1733}
OMANY = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254, 11: 92, 12: 932}
def nosingle7(s):
    """a full group at a level of 7 without a single element (cofactor a power of 5): Rule R7 of the text.
    c = the number of subclasses of two.  c >= 1: the twenty-one-element text's rule.  c = 0 (new cases at twenty-two and
    twenty-three elements): (3^7): 2*3^7 + 2;  (4,3^6): 6 * 3^5;  (5,3^6): 2*10*3^6 + 2*5;  (4,4,3^5): 6 * 6 * 3^4."""
    assert len(s) == 7 and min(s) >= 2
    s = tuple(sorted(s, reverse=True)); c = sum(1 for r in s if r == 2)
    if c == 0:
        return {(3,) * 7: 2 * 3 ** 7 + 2, (4,) + (3,) * 6: 6 * 3 ** 5, (5,) + (3,) * 6: 2 * 10 * 3 ** 6 + 2 * 5, (4, 4) + (3,) * 5: 6 * 6 * 3 ** 4}[s]
    w = 1
    for r in s:
        if r >= 3: w *= OM5POW[r + 2] // 2
    if 3 in s: return 2 * w
    return 2 * w + 2 ** c * w
def nosingle11(s):
    """a full group at a level of 11 without a single element (cofactor prime to 3): (2^11): 2^11 + 2; (3,2^10): 2"""
    s = tuple(sorted(s, reverse=True))
    return {(2,) * 11: 2 ** 11 + 2, (3,) + (2,) * 10: 2}[s]
M = 23
def Omega5(R):
    best = 1 if R == 0 else 0
    for p in allparts(R) if R else []:
        w = 1
        for u in p: w *= OM5POW[u]
        best = max(best, w)
    return best
def PK(kappa):
    """the patterns on the class K (kappa elements) that holds the full group of the further level: Tool B inside K"""
    best = 0
    for tot in range(7, kappa + 1):
        for sp in partitions(tot, 7):
            assert 1 in sp
            w = 2
            for r in sp:
                if r >= 2: w *= N5POW[r]
            best = max(best, w * Omega5(kappa - tot))
    return best
def further7(s, R):
    """Lemma L23: a bound for the signings bad at 7^(l').5^k, l' above the first live level, when that level has the one
    full group s (no single element) and R elements outside"""
    if 1 in s: return 0
    best = 0
    for i, kappa in enumerate(s):
        if kappa >= 7:
            w = PK(kappa) * Omega5(R)
            for j, r in enumerate(s):
                if j != i: w *= Omega5(r)
            best = max(best, w)
    for kappa in range(7, R + 1):
        w = PK(kappa) * Omega5(R - kappa)
        for r in s: w *= Omega5(r)
        best = max(best, w)
    return best
T5 = pure5(M, False)
T7_first = level(7, M, N5POW, OM5POW, nosingle7)
T7 = {k: v + further7(*k) for k, v in T7_first.items()}
T11 = level(11, M, NANY, OMANY, nosingle11); T13 = level(13, M, NANY, OMANY, None)
T17 = level(17, M, NANY, OMANY, None); T19 = level(19, M, NANY, OMANY, None); T23 = level(23, M, NANY, OMANY, None)
# ---------- the rows by 3-split
BAD = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046, 15: 4654, 16: 15218, 17: 17394, 18: 57604, 19: 65526, 20: 219190, 21: 248462}
NUP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 2412, 20: 2178}       # N' of an even number of elements
NU = {1: 0, 3: 0, 5: 2, 7: 8, 9: 26, 11: 92, 13: 330, 15: 1204, 17: 4448, 19: 16668, 21: 62838}
for r, v in NUP.items(): NU[r] = comb(r, r // 2) + v
MAX5, MAX7, MAX11, MAX13, MAX17, MAX19, MAX23 = (max(t.values()) for t in (T5, T7, T11, T13, T17, T19, T23))
N23 = MAX5 + MAX7 + MAX11 + MAX13 + MAX17 + MAX19 + MAX23
TARGET = 947100
def row(split, bad=BAD):
    """(N, II outside N, III) for a 3-split other than (21,1,1); bounds; the rules of the nineteen-element text's Lemma S19"""
    s = [c for c in split if c > 0]
    if len(s) == 1: return (N23, 0, 0)
    if len(s) == 2:
        a, b = s
        if b == 1: return (N23, 0, 0)
        return (N23, 0, bad[a] * bad[b])
    a, b, c = s
    if c == 1: return (N23, 2 * (NU[a + 1] // 2) * (NU[b + 1] // 2), 0)
    III = bad[a] * bad[b] * bad[c]
    if a % 2 and b % 2 and c % 2:
        Msum = 0
        for t in range(-c, c + 1, 2): Msum += comb(a, (a + t) // 2) * comb(b, (b + t) // 2) * comb(c, (c + t) // 2)
        II = Msum + NUP[a + b] * 2 ** c + NUP[a + c] * 2 ** b + NUP[b + c] * 2 ** a
    else:
        odd = [x for x in s if x % 2][0]; ev = [x for x in s if x % 2 == 0]
        II = min(NU[ev[0] + odd] * 2 ** ev[1], NU[ev[1] + odd] * 2 ** ev[0])
    return (N23, II, III)
SPLITS = [(M,)] + [(a, M - a) for a in range(M - 1, M // 2, -1)] + [(a, b, M - a - b) for a in range(M - 2, 0, -1) for b in range(a, 0, -1) if 0 < M - a - b <= b]
def st(k): return '((%s); %d)' % (','.join(map(str, k[0])), k[1]) if not isinstance(k[0][0], tuple) else '(%s; %d)' % (' and '.join('(' + ','.join(map(str, g)) + ')' for g in k[0]), k[1])
if __name__ == '__main__':
    print('twenty-three, pure powers of 5, from the top:', '; '.join('%s: %d' % (st(k), v) for k, v in top(T5, 5)))
    print('twenty-three, level of 7, from the top:', '; '.join('%s: %d' % (st(k), v) for k, v in top(T7, 6)))
    ns = {k: v for k, v in T7_first.items() if 1 not in k[0]}
    print('level of 7, the full groups without a single element, first level alone, from the top:', '; '.join('%s: %d' % (st(k), v) for k, v in top(ns, 6)))
    fu = {k: further7(*k) for k in T7_first if further7(*k)}
    print('level of 7, the further level (Lemma L23): structures with a nonzero bound: %d; from the top:' % len(fu), '; '.join('%s: %d' % (st(k), v) for k, v in top(fu, 9)))
    print('   the patterns on K by its number of elements:', {k: PK(k) for k in range(7, 12)})
    ns2 = {k: T7[k] for k in ns}
    print('level of 7, without a single element, both levels together, from the top:', '; '.join('%s: %d' % (st(k), v) for k, v in top(ns2, 4)))
    print('twenty-three, level of 11, from the top:', '; '.join('%s: %d' % (st(k), v) for k, v in top(T11, 5)))
    print('   level of 11 without a single element or with two full groups:', '; '.join('%s: %d' % (st(k), v) for k, v in nonzero({k: v for k, v in T11.items() if 1 not in k[0] or k[1] >= 11})[:6]))
    print('twenty-three, level of 13, from the top:', '; '.join('%s: %d' % (st(k), v) for k, v in top(T13, 4)))
    print('twenty-three, level of 17, from the top:', '; '.join('%s: %d' % (st(k), v) for k, v in top(T17, 4)))
    print('twenty-three, level of 19, from the top:', '; '.join('%s: %d' % (st(k), v) for k, v in top(T19, 4)))
    print('twenty-three, level of 23:', '; '.join('%s: %d' % (st(k), v) for k, v in nonzero(T23)))
    s5 = sorted(set(T5.values())); s7 = sorted(set(T7.values()))
    assert [k for k, v in T5.items() if v == s5[-1]] == [(((19, 1, 1, 1, 1),), 0)] and [k for k, v in T7.items() if v == s7[-1]] == [((17, 1, 1, 1, 1, 1, 1), 0)]
    print('largest and second: at 5:', s5[-1], s5[-2], ' at 7:', s7[-1], s7[-2])
    print('N23 = %d + %d + %d + %d + %d + %d + %d = %d' % (MAX5, MAX7, MAX11, MAX13, MAX17, MAX19, MAX23, N23))
    X = 2 * comb(21, 11); rest = MAX11 + MAX13 + MAX17 + MAX19 + MAX23
    b1 = X + s5[-2] + MAX7 + rest; b2 = X + s5[-1] + s7[-2] + rest
    print('3-split (21,1,1), not heavy at 5: %d + %d + %d + %d = %d, + X;  at most 947100 for X <= %d, at most 947098 for X <= %d' % (X, s5[-2], MAX7, rest, b1, TARGET - b1, TARGET - 2 - b1))
    print('3-split (21,1,1), heavy at 5, not at 7: %d + %d + %d + %d = %d, + X;  at most 947100 for X <= %d, at most 947098 for X <= %d' % (X, s5[-1], s7[-2], rest, b2, TARGET - b2, TARGET - 2 - b2))
    print('| 3-split | N | II outside N | III | total |'); print('|---|---|---|---|---|')
    big = (0, None); rows = []
    for s in SPLITS:
        if s == (21, 1, 1): continue
        N, II, III = row(s); rows.append('%s: %d + %d, %d' % (str(s).replace(' ', '').replace(',)', ')'), II, III, N + II + III))
        big = max(big, (N + II + III, s)); assert N + II + III < TARGET - 2
    print('; '.join(rows))
    print('number of 3-splits:', len(SPLITS), '((21,1,1) among them); largest row other than (21,1,1):', big, ' to spare below 947100:', TARGET - big[0])
    # the rows without the values for eighteen, twenty and twenty-one elements (Theorem Q of the first text of section 17 in their place)
    Q = dict(BAD); Q.update({18: 89204, 20: 339800, 21: 424774})
    print('note: the table b(m) of the first text of section 17 is NOT used; the rows use the values beta(18), beta(20), beta(21)')
    big3 = max((sum(row(s)), s) for s in SPLITS if s != (21, 1, 1) and 1 not in s[1:] and len(s) == 2)
    print('the largest row with two classes:', big3)
