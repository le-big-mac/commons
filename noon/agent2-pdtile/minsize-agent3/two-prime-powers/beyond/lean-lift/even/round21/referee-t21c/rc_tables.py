# Referee's recomputation of the crude tables (Tool A, Tool B, Rule R7, Lemma B21, Lemma S21).
# Written from the text's definitions; the author's programs were not opened.
from math import comb
from functools import lru_cache
from itertools import combinations_with_replacement

M = 21

# quoted bounds, by number of elements
# P5B[u]: bound for the signings of u elements bad at some power of 5 (1 included)
P5B = {1: 0, 2: 2, 3: 0, 4: comb(4, 2), 5: 2, 6: comb(6, 3), 7: 6, 8: comb(8, 4), 9: 20,
       10: comb(10, 5) + 2, 11: 70, 12: comb(12, 6) + 8, 13: 330, 14: comb(14, 7) + 34,
       15: 924, 16: comb(16, 8) + 136}
# NB[u]: bound for N of u elements (bad at some e prime to 3, 1 included)
NB = {1: 0, 2: 2, 3: 0, 4: comb(4, 2), 5: 2, 6: comb(6, 3), 7: 8, 8: comb(8, 4), 9: 26,
      10: comb(10, 5) + 2, 11: 92, 12: comb(12, 6) + 8, 13: 330, 14: comb(14, 7) + 34,
      15: 1204, 16: comb(16, 8) + 136, 17: 4448, 18: comb(18, 9) + 2412, 19: 16668}
NPRIME = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 2412}
BETA = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078,
        13: 1260, 14: 4046, 15: 4654, 16: 15218, 17: 17394, 18: 57604, 19: 65526}


def parts(total, k, lo=1, hi=None):
    """partitions of total into exactly k parts, each >= lo, non-increasing"""
    if hi is None:
        hi = total
    if k == 0:
        if total == 0:
            yield ()
        return
    for first in range(min(hi, total - lo * (k - 1)), lo - 1, -1):
        if first * k < total:
            break
        for rest in parts(total - first, k - 1, lo, first):
            yield (first,) + rest


# ---------------- Tool A: a level of 5 ----------------
def groupsum5(sizes):
    par = {r % 2 for r in sizes}
    if len(par) > 1:
        return 0
    p = sizes[0] % 2
    mn = min(sizes)
    tot = 0
    for s in range(-mn, mn + 1):
        if (s - p) % 2:
            continue
        pr = 1
        for r in sizes:
            pr *= comb(r, (r + s) // 2)
        tot += pr
    return tot


def toolA_table(m):
    allg = []
    for g in range(5, m + 1):
        for sz in parts(g, 5):
            allg.append(sz)
    out = []

    def rec(start, left, gs):
        if gs:
            R = left
            val = 1
            for g in gs:
                val *= groupsum5(g)
            val *= comb(R, R // 2) if R % 2 == 0 else 0
            out.append((val, tuple(gs), R))
        for i in range(start, len(allg)):
            g = allg[i]
            if sum(g) <= left:
                rec(i, left - sum(g), gs + [g])

    rec(0, m, [])
    out.sort(key=lambda t: -t[0])
    return out


# ---------------- Tool B and Rule R7: a level of 7 ----------------
def n5(r):
    return P5B[r + 1] // 2


def w5(u):
    return P5B[u]


def f7(sizes):
    """bound for the patterns on a full group of 7 (cofactor a power of 5)"""
    if min(sizes) == 1:
        pr = 2
        for r in sizes:
            if r >= 2:
                pr *= n5(r)
        return pr
    c = sum(1 for r in sizes if r == 2)
    if c == 0:
        assert sizes == (3,) * 7, sizes
        return 2 * 3 ** 7 + 2
    pr = 1
    for r in sizes:
        if r >= 3:
            pr *= w5(r + 2) // 2
    if any(r == 3 for r in sizes):
        return 2 * pr
    return (2 + 2 ** c) * pr


@lru_cache(None)
def W7(R):
    if R == 0:
        return 1
    best = 0
    for u in range(1, R + 1):
        best = max(best, w5(u) * W7(R - u))
    for g in range(7, R + 1):
        for sz in parts(g, 7):
            best = max(best, f7(sz) * W7(R - g))
    return best


def level7_table(m):
    out = []
    for g in range(7, m + 1):
        for sz in parts(g, 7):
            out.append((f7(sz) * W7(m - g), sz, m - g))
    out.sort(key=lambda t: -t[0])
    return out


L21 = {((7, 2, 2, 2, 2, 2, 2), 2): 256, ((9, 2, 2, 2, 2, 2, 2), 0): 384,
       ((7, 4, 2, 2, 2, 2, 2), 0): 384, ((2, 2, 2, 2, 2, 2, 2), 7): 256}


# ---------------- Tool B: levels of 11, 13, 17, 19 ----------------
def nN(r):
    return NB[r + 1] // 2


@lru_cache(None)
def WN(R):
    if R == 0:
        return 1
    return max(NB[u] * WN(R - u) for u in range(1, R + 1))


def levelq_table(q, m):
    out = []
    for g in range(q, m + 1):
        for sz in parts(g, q):
            assert min(sz) == 1
            pr = 2
            for r in sz:
                if r >= 2:
                    pr *= nN(r)
            out.append((pr * WN(m - g), sz, m - g))
    out.sort(key=lambda t: -t[0])
    return out


# ---------------- Lemma S21: the rows ----------------
def row(split, NALL):
    """returns (II outside N, III) by the text's rules"""
    c = [x for x in split if x > 0]
    if len(c) == 1:
        return 0, 0
    if len(c) == 2:
        a, b = c
        if b == 1:
            return 0, 0
        return 0, BETA[a] * BETA[b]
    a, b, cc = c
    III = BETA[a] * BETA[b] * BETA[cc]
    if cc == 1:
        assert b >= 2  # (19,1,1) is not a row
        return 2 * NB[a + 1] * NB[b + 1] // 4, 0
    odd = [x for x in c if x % 2]
    if len(odd) == 1:
        o = odd[0]
        ev = [x for x in c if x % 2 == 0]
        e1, e2 = ev
        return min(NB[e1 + o] * 2 ** e2, NB[e2 + o] * 2 ** e1), III
    assert len(odd) == 3
    Mv = 0
    for s in range(-min(c), min(c) + 1, 2):
        pr = 1
        for x in c:
            pr *= comb(x, (x + s) // 2)
        Mv += pr
    II = Mv
    for i in range(3):
        s_, t_ = [c[j] for j in range(3) if j != i]
        II += NPRIME[s_ + t_] * 2 ** c[i]
    return II, III


def splits(m):
    out = [(m,)]
    for a in range(m - 1, 0, -1):
        b = m - a
        if a >= b:
            out.append((a, b))
    out += list(parts(m, 3))
    return out


def sname(sz, R):
    from collections import Counter
    return "((" + ",".join(str(x) for x in sz) + "); %d)" % R


if __name__ == "__main__":
    print("numbers for the powers of 5: n(2..15) =", [n5(r) for r in range(2, 16)])
    print("   omega(1..14) =", [w5(u) for u in range(1, 15)])
    print("numbers prime to 3: n(2..11) =", [nN(r) for r in range(2, 12)])
    print("   omega(1..10) =", [NB[u] for u in range(1, 11)])
    ta = toolA_table(M)
    print("Tool A, twenty-one: structures", len(ta), "; top 6:")
    for v, gs, R in ta[:6]:
        print("   ", v, gs, R)
    heavy5 = [t for t in ta if t[1] == ((17, 1, 1, 1, 1),) and t[2] == 0]
    assert len(heavy5) == 1 and heavy5[0][0] == 48620 == 2 * comb(17, 9)
    rest5 = max(t[0] for t in ta if not (t[1] == ((17, 1, 1, 1, 1),) and t[2] == 0))
    print("   heavy at 5:", heavy5[0][0], "; the largest other structure:", rest5)
    t7 = level7_table(M)
    print("level of 7, twenty-one: structures", len(t7), "; top 6:")
    for v, sz, R in t7[:6]:
        print("   ", v, sname(sz, R))
    with384 = sorted(((v + L21.get((sz, R), 0), sz, R) for v, sz, R in t7), key=lambda t: -t[0])
    with_l21 = sorted(((v + (384 if (sz, R) in L21 else 0), sz, R) for v, sz, R in t7), key=lambda t: -t[0])
    heavy7 = [t for t in t7 if t[1] == (15, 1, 1, 1, 1, 1, 1) and t[2] == 0]
    rest7 = max(t[0] for t in with_l21 if not (t[1] == (15, 1, 1, 1, 1, 1, 1) and t[2] == 0))
    print("   heavy at 7:", heavy7[0][0], "; the largest other structure, 384 added in the four:", rest7)
    nos = [(v, sz, R) for v, sz, R in t7 if min(sz) >= 2]
    print("   without a single element, top 6:", [(v, sname(sz, R)) for v, sz, R in nos[:6]])
    print("   the four structures of Lemma L21:", [(sname(sz, R), v) for v, sz, R in t7 if (sz, R) in L21])
    print("   W7(R), R = 0..14:", [W7(R) for R in range(0, 15)])
    tot = 48620 + heavy7[0][0]
    for q in (11, 13, 17, 19):
        tq = levelq_table(q, M)
        print("level of", q, ": structures", len(tq), "; top 4:", [(v, sname(sz, R)) for v, sz, R in tq[:4]])
        tot += tq[0][0]
    print("the sum:", tot)
    sp = splits(M)
    print("first splits:", len(sp))
    best = None
    for s in sp:
        if s == (19, 1, 1):
            print("  ", s, "main case")
            continue
        II, III = row(s, tot)
        t = tot + II + III
        print("  ", s, II, III, t)
        if best is None or t > best[0]:
            best = (t, s)
    print("largest row other than (19,1,1):", best)
    # second
    rows = sorted(((tot + sum(row(s, tot)), s) for s in sp if s != (19, 1, 1)), reverse=True)
    print("rows from the top:", rows[:6])
    b18 = 89204
    print("row (18,3) with 89204:", tot + b18 * BETA[3])
    print("cases: not heavy at 5:", 184756 + (rest5 + heavy7[0][0] + 932 + 254 + 20 + 6) + 2178,
          "; heavy at 5, not at 7:", 184756 + (48620 + rest7 + 932 + 254 + 20 + 6) + 1052,
          "; with 2178:", 184756 + (48620 + rest7 + 932 + 254 + 20 + 6) + 2178)
