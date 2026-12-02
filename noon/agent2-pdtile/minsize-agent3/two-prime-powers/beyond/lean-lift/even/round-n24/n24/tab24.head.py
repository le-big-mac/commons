"""N24: tables by structure for twenty-four elements at divisors prime to 3 (Lemmas C24, A24, N24 of result.md).
The functions partitions, allparts, pureq, level, top, nonzero, short, line are copied from N22's tab22.py (round23/n22;
there: from T20's tables20.py and T18's tables18.py).  New here: the numbers up to nineteen elements, the general
`nosingle7` (full groups of 7 without a single element, sizes up to twelve, all sizes at least three), the list of
Lemma F24 (`F24B`), `levelone`, rule E for the level of 5 (`ruleE`), the two-level list, eighteen elements at divisors
prime to 15, and the sums.  Every number that result.md quotes is asserted at the end."""
from math import comb
from functools import lru_cache
M = 24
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
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
def pureq(q, m, need_nonzero_sum):
    """dict (tuple of full groups of q with sizes of one parity, R) -> the bound of Tool 1 for one level of q:
    sum over the common sums s_j (sum != 0 if asked) of prod C(r, (r + s_j)/2), times Z(R)"""
    gs = [s for tot in range(q, m + 1) for s in partitions(tot, q) if len({r % 2 for r in s}) == 1]
    out = {}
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
def level(q, m, n, om):
    """Tool B: (sizes of a full group with a single element, R) -> 2 * prod n(r_t) * W(R); W: the R other elements in
    subclasses of groups that are not full (om) and in further full groups WITH a single element"""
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
    return out, W, Omega
def top(d, k=8): return sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))[:k]
def nonzero(d): return sorted([kv for kv in d.items() if kv[1]], key=lambda kv: (-kv[1], kv[0]))
def short(s):
    out = []; s = list(s)
    while s:
        r = s[0]; k = s.count(r); out.append('%d^%d' % (r, k) if k > 2 else ','.join([str(r)] * k)); s = [x for x in s if x != r]
    return '(' + ','.join(out) + ')'
def line(items): return '; '.join('(%s; %d): %d' % (short(k[0]) if isinstance(k[0][0], int) else ' and '.join(short(g) for g in k[0]), k[1], v) for k, v in items)
