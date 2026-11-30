# Referee's own tables for the part outside the setting M, written from the text's definitions (not from tab19.py).
from math import comb
from itertools import combinations_with_replacement
from functools import lru_cache

# numbers of the two tools, as the text's paragraph "The numbers." gives them
N5 = {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: 165, 13: 1733}
W5 = {0: 1, 1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932}
NA = {2: 0, 3: 3, 4: 1, 5: 10, 6: 4, 7: 35, 8: 13, 9: 127}
WA = {0: 1, 1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70}
NU = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254, 11: 92, 12: 932, 13: 330, 14: 3466,
      15: 1204, 16: 13006, 17: 4448}
NUP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136}
BV = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260, 14: 4046,
      15: 4654, 16: 15218, 17: 17394}


def parts(total, k, lo=1, hi=None):
    """partitions of total into exactly k parts, each >= lo, non-increasing"""
    if hi is None:
        hi = total
    if k == 0:
        if total == 0:
            yield ()
        return
    for a in range(min(hi, total - lo * (k - 1)), lo - 1, -1):
        if a * k < total:
            break
        for rest in parts(total - a, k - 1, lo, a):
            yield (a,) + rest


def allparts(total, lo=1):
    for k in range(0, total // lo + 1):
        yield from parts(total, k, lo)


# ---------- first tool: pure powers of 5
def pure5_value(groups, R, nonzero):
    """groups: list of 5-tuples of sizes; R others.  Sum over common sums s_j of the products."""
    if R % 2:
        return 0
    for g in groups:
        if len({x % 2 for x in g}) > 1:
            return 0
    tot = 0

    def rec(j, ssum, prod):
        nonlocal tot
        if j == len(groups):
            if nonzero and ssum == 0:
                return
            tot += prod
            return
        g = groups[j]
        mn = min(g)
        for s in range(-mn, mn + 1):
            if (s - mn) % 2:
                continue
            pr = 1
            for r in g:
                pr *= comb(r, (r + s) // 2)
            rec(j + 1, ssum + s, prod * pr)
    rec(0, 0, 1)
    return tot * comb(R, R // 2)


def pure5_table(m, nonzero):
    out = []
    # all multisets of full groups (5 positive sizes each) with total <= m
    allg = [g for t in range(5, m + 1) for g in parts(t, 5)]
    def rec(start, left, chosen):
        if chosen:
            out.append((pure5_value(chosen, left, nonzero), tuple(chosen), left))
        for idx in range(start, len(allg)):
            g = allg[idx]
            if sum(g) <= left:
                rec(idx, left - sum(g), chosen + [g])
    rec(0, m, [])
    out.sort(key=lambda t: -t[0])
    return out


# ---------- second tool: a level of q
def nosingle7_value(sizes, eighteen_outside_F0=False):
    """a full group of 7 without a single element: the text's uniform rule (patterns on G)"""
    assert min(sizes) >= 2 and len(sizes) == 7
    c = sum(1 for r in sizes if r == 2)
    big = [r for r in sizes if r >= 3]
    assert c >= 2
    pr = 1
    for r in big:
        pr *= W5[r + 2] // 2
    val = 2 * pr                                  # s = +-2
    s0 = (2 ** c) * pr
    if any(r == 3 for r in big):
        s0 = 0
    if eighteen_outside_F0 and all(r % 2 == 0 for r in sizes):
        s0 = 0
    return val + s0


def make_W(q, n_, w_, m):
    @lru_cache(None)
    def Wf(R):
        """largest product over all ways to put R elements into subclasses of groups that are not full
        (any partition of R into parts u, product of w_[u]) and further full groups with a single element"""
        if R == 0:
            return 1
        best = 0
        # one subclass of u elements in a non-full group
        for u in range(1, R + 1):
            if w_.get(u, None) is None:
                continue
            v = w_[u] * Wf(R - u)
            best = max(best, v)
        # one further full group (needs q elements); with a single element
        for t in range(q, R + 1):
            for g in parts(t, q):
                if g[-1] != 1:
                    continue
                pr = 2
                ok = True
                for r in g:
                    if r >= 2:
                        if r not in n_:
                            ok = False
                            break
                        pr *= n_[r]
                if ok:
                    best = max(best, pr * Wf(R - t))
        return best
    return Wf


def level_table(q, m, n_, w_, eighteen=False):
    Wf = make_W(q, n_, w_, m)
    withs, without = [], []
    for R in range(0, m - q + 1):
        for g in parts(m - R, q):
            if g[-1] == 1:
                pr = 2
                for r in g:
                    if r >= 2:
                        pr *= n_[r]
                withs.append((pr * Wf(R), g, R))
            else:
                assert q == 7
                v = nosingle7_value(g, eighteen_outside_F0=eighteen) * Wf(R)
                if (not eighteen) and g == (7, 2, 2, 2, 2, 2, 2) and R == 0:
                    v += 128
                without.append((v, g, R))
    withs.sort(key=lambda t: -t[0])
    without.sort(key=lambda t: -t[0])
    return withs, without


def tool_bound(q, m, g, R, eighteen=False):
    """bound of the second tool for the full group g (sorted sizes, largest first) with R elements outside it"""
    n_, w_ = (N5, W5) if q == 7 else (NA, WA)
    Wf = make_W(q, n_, w_, m)
    if g[-1] == 1:
        pr = 2
        for r in g:
            if r >= 2:
                pr *= n_[r]
        return pr * Wf(R)
    v = nosingle7_value(g, eighteen_outside_F0=eighteen) * Wf(R)
    if (not eighteen) and g == (7, 2, 2, 2, 2, 2, 2) and R == 0:
        v += 128
    return v


# ---------- rows of Lemma S19
def row(split, N19):
    s = tuple(split)
    if len(s) == 1:
        return (N19, 0, 0)
    if len(s) == 2:
        a, b = s
        if b == 1:
            return (N19, 0, 0)
        return (N19, 0, BV[a] * BV[b])
    a, b, c = s
    if c == 1 and b == 1:
        return None
    if c == 1:
        # the text's rule is 2*(nu(a+1)/2)*(nu(b+1)/2): the halves must be integers
        assert NU[a + 1] % 2 == 0 and NU[b + 1] % 2 == 0
        return (N19, 2 * (NU[a + 1] // 2) * (NU[b + 1] // 2), 0)
    III = BV[a] * BV[b] * BV[c]
    odd = [x for x in s if x % 2]
    if len(odd) == 1:
        o = odd[0]
        ev = [x for x in s if x % 2 == 0]
        II = min(NU[ev[0] + o] * 2 ** ev[1], NU[ev[1] + o] * 2 ** ev[0])
        return (N19, II, III)
    assert len(odd) == 3
    M = 0
    for sg in range(-min(s), min(s) + 1, 2):
        M += comb(a, (a + sg) // 2) * comb(b, (b + sg) // 2) * comb(c, (c + sg) // 2)
    II = M + NUP[a + b] * 2 ** c + NUP[a + c] * 2 ** b + NUP[b + c] * 2 ** a
    return (N19, II, III)


def splits(m):
    out = [(m,)]
    for a in range(m - 1, 0, -1):
        b = m - a
        if a >= b:
            out.append((a, b))
    for a in range(m - 2, 0, -1):
        for b in range(min(a, m - a - 1), 0, -1):
            c = m - a - b
            if 1 <= c <= b:
                out.append((a, b, c))
    return out


if __name__ == "__main__":
    t = pure5_table(19, False)
    print("nineteen, pure powers of 5, top 8:", t[:8])
    vals19 = sorted({v for v, _, _ in t}, reverse=True)
    print("  largest and second value:", vals19[:2], " structures with the largest:", [x for x in t if x[0] == vals19[0]],
          " number of structures:", len(t))
    t18 = pure5_table(18, True)
    print("eighteen, pure powers of 5, sum not 0, top 8:", t18[:8], " number of structures:", len(t18))
    t18all = pure5_table(18, False)
    print("eighteen, pure powers of 5, all signings, top 3:", t18all[:3])
    w, wo = level_table(7, 19, N5, W5)
    print("nineteen, level of 7, with a single element, top 10:", w[:10])
    print("nineteen, level of 7, without a single element:", [x for x in wo if x[0] > 0])
    v7 = sorted({v for v, _, _ in w + wo}, reverse=True)
    print("  largest and second:", v7[:2], [x for x in w + wo if x[0] == v7[0]])
    for q in (11, 13, 17, 19):
        w, wo = level_table(q, 19, NA, WA)
        assert not wo
        print("nineteen, level of", q, ":", [x for x in w if x[0] > 0][:6])
    w, wo = level_table(7, 18, N5, W5, eighteen=True)
    print("eighteen, level of 7, with a single element, top 8:", w[:8])
    print("eighteen, level of 7, without a single element (outside sum 0):", [x for x in wo if x[0] > 0])
    w_, wo_ = level_table(7, 18, N5, W5, eighteen=False)
    print("eighteen, level of 7, without a single element (all signings, the rule without the even clause):",
          [x for x in wo_ if x[0] > 0][:6])
    m18 = {}
    for q in (11, 13, 17):
        w, wo = level_table(q, 18, NA, WA)
        print("eighteen, level of", q, ":", [x for x in w if x[0] > 0][:6])
        m18[q] = max([x[0] for x in w] + [0])
    N19 = 12870 + 3466 + 254 + 70 + 6 + 2
    print("N19 =", N19)
    c1 = 48620 + 10296 + 3466 + 254 + 70 + 6 + 2 + 4 * 512 + 330 + 26 + 8
    c2 = 48620 + 12870 + 2796 + 254 + 70 + 6 + 2 + 330 + 26 + 8
    print("case not heavy at 5:", c1, " case heavy at 5 and not at 7:", c2)
    rows = []
    for s in splits(19):
        r = row(s, N19)
        if r is None:
            print(s, "main case")
            continue
        rows.append((sum(r), s, r))
        print(s, r, sum(r))
    print("number of splits:", len(splits(19)), " rows:", len(rows), " largest:", max(rows))
