"""Referee's own recomputation of Theorem 6 of kwall/w1/result.md, written from the rules as the TEXT states
them (not from the author's code).  Exact fractions.
usage: table.py NMAX [variant]
variant: 'text' (default) = rules exactly as the text states them;
"""
import sys, re
from fractions import Fraction as Fr
from math import comb
from functools import lru_cache
from itertools import combinations

NMAX = 30

def c(r):
    return Fr(comb(r, r // 2), 2 ** r)          # largest point probability (text's c_r), c_0 = 1
def Peq(r, w):
    return Fr(comb(r, (r + w) // 2), 2 ** r) if (r + w) % 2 == 0 and abs(w) <= r else Fr(0)

# xi*(m) read from quarter/one/rec3-240.out: exact where it is exact; for 26, 28, 30 from the exact t_m lines
XI = {}; TM = {}
for line in open('/home/agent3/lean/lift-check/even/quarter/one/rec3-240.out'):
    m = re.match(r'm =\s+(\d+)\s+xi =\s+(\d+)(?:/(\d+))? =', line)
    if m:
        XI[int(m.group(1))] = Fr(int(m.group(2)), int(m.group(3) or 1))
    m = re.match(r'\s+m =\s+(\d+)\s+t_m <= (\d+)/(\d+) =', line)
    if m:
        TM[int(m.group(1))] = Fr(int(m.group(2)), int(m.group(3)))
for m_ in TM:
    if m_ not in XI:
        XI[m_] = TM[m_] - (c(m_) if m_ % 2 == 0 else 0)
def xi(m):
    return XI[m]
def t3(r):
    if r == 0: return Fr(1)
    if r == 1: return Fr(0)
    if r % 2 == 1:
        return c(r - 2) / 2
    return c(r) + xi(r)
# consistency of the two lines of the source
for m_ in TM:
    if m_ % 2 == 0 and m_ in XI: assert TM[m_] == c(m_) + XI[m_], m_
    if m_ % 2 == 1 and m_ >= 3: assert TM[m_] == c(m_ - 2) / 2 == XI[m_], m_

XBAR = {}
BBsmall = {0: Fr(1), 1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32),
           8: Fr(39, 128), 9: Fr(55, 256), 11: Fr(105, 512), 13: Fr(831, 4096)}
USED = {}        # n -> set of arguments of bb used while computing xbar*(n)
CUR = [None]
def bb(r):
    if CUR[0] is not None: USED.setdefault(CUR[0], set()).add(r)
    if r in BBsmall: return BBsmall[r]
    if r % 2 == 1: return Fr(1, 4)
    return min(c(r) + XBAR[r], Fr(47, 128))      # KeyError if r is not yet computed: the induction is checked

def bq(q, r):
    return t3(r) if q == 5 else bb(r)

def matchings(items):
    """all maximal sets of disjoint pairs of a tuple of items (one item left over if odd)"""
    items = list(items)
    if len(items) < 2:
        yield []
        return
    if len(items) % 2 == 1:
        for i in range(len(items)):
            rest = items[:i] + items[i + 1:]
            yield from matchings(rest)
        return
    a = items[0]
    for i in range(1, len(items)):
        rest = items[1:i] + items[i + 1:]
        for mt in matchings(rest):
            yield [(a, items[i])] + mt

@lru_cache(maxsize=None)
def pairmin(q, sizes):
    """least over the choices of disjoint pairs of prod bq(r_t + r_u)   (rule (P))"""
    if len(sizes) < 2: return Fr(1)
    best = None
    seen = set()
    for mt in matchings(sizes):
        key = tuple(sorted(tuple(sorted(p)) for p in mt))
        if key in seen: continue
        seen.add(key)
        v = Fr(1)
        for a, b in mt: v *= bq(q, a + b)
        if best is None or v < best: best = v
    return best

def cong3(sizes, nonzero):
    """P(all sigma_t congruent mod 3 [and their sum != 0])  exactly   (rule (M3))"""
    if not nonzero:
        tot = Fr(0)
        for w in range(3):
            p = Fr(1)
            for r in sizes:
                p *= sum(Peq(r, s) for s in range(-r, r + 1) if (s - w) % 3 == 0)
            tot += p
        return tot
    tot = Fr(0)
    for w in range(3):
        # distribution of the sum of the sigma_t given all = w mod 3
        dist = {0: Fr(1)}
        for r in sizes:
            nd = {}
            for s0, p0 in dist.items():
                for s in range(-r, r + 1):
                    if (s - w) % 3 == 0:
                        p = Peq(r, s)
                        if p: nd[s0 + s] = nd.get(s0 + s, 0) + p0 * p
            dist = nd
        tot += sum(p for s, p in dist.items() if s != 0)
    return tot

def phi(q, sizes, R, sig):
    """bound for the event on the signs of the full group; sig: sigma(B) != 0 may be used (only when R == 0)"""
    k = sum(1 for r in sizes if r == 1)
    cands = {}
    if k >= 1:                                               # (S)
        v = Fr(1, 2 ** (k - 1))
        for r in sizes:
            if r >= 2: v *= bq(q, r + 1)
        cands['S'] = v
    else:                                                    # (P)
        cands['P'] = pairmin(q, tuple(sorted(sizes)))
        m2 = sum(1 for r in sizes if r == 2)
        if m2 >= 2:                                          # (E2)
            larger = tuple(sorted(r for r in sizes if r >= 3))
            if m2 == q and R == 0 and sig:
                cands['E2'] = Fr(2, 4 ** q)
            else:
                cands['E2'] = (Fr(1, 2 ** m2) + Fr(2, 4 ** m2)) * pairmin(q, larger)
    if q == 5:                                               # (M3)
        cands['M3'] = cong3(sizes, R == 0 and sig)
    rule = min(cands, key=lambda z: cands[z])
    return cands[rule], rule

def partitions(total, parts, maxpart=None):
    """partitions of total into exactly `parts` parts >= 1, non-increasing"""
    if maxpart is None: maxpart = total
    if parts == 0:
        if total == 0: yield ()
        return
    for first in range(min(maxpart, total - (parts - 1)), 0, -1):
        if first * parts < total: break
        for rest in partitions(total - first, parts - 1, first):
            yield (first,) + rest

def lam_max(q, n, sig):
    """largest lambda_q(sizes; R) over sizes with sum + R == n"""
    best = (Fr(0), None)
    for R in range(0, n - q + 1):
        bR = bb(R)
        if bR == 0: continue
        for sizes in partitions(n - R, q):
            v, rule = phi(q, sizes, R, sig)
            v *= bR
            if v > best[0]: best = (v, (sizes, R, rule))
    return best

TOP = {}
def top(q, k):
    """largest over sum + R <= k, without sigma != 0"""
    if k < q: return (Fr(0), None)
    if (q, k) not in TOP:
        a = lam_max(q, k, False)
        b = top(q, k - 1)
        TOP[(q, k)] = a if a[0] >= b[0] else b
    return TOP[(q, k)]

def primes(lo, hi):
    return [p for p in range(lo, hi + 1) if all(p % d for d in range(2, int(p ** .5) + 1))]

def run(NMAX_, quiet=False):
    out = (lambda *a: None) if quiet else print
    out('n, xbar*(n) = xi*(n) + sum_q [Psi_q + Deep_q]; my own program from the text of Theorem 6')
    for n in range(10, NMAX_ + 1, 2):
        CUR[0] = n
        tot = xi(n)
        parts = ['xi*=%s' % xi(n)]
        for q in primes(5, n):
            psi = lam_max(q, n, True)
            live = (n - 1) // (q - 1)
            tp = top(q, n - 2 * (q - 1))
            deep = (live - 1) * Fr(1, 2 ** (q - 1)) * tp[0]
            tot += psi[0] + deep
            parts.append('q=%d: Psi=%s at %s; live<=%d, Top(%d)=%s at %s, Deep=%s' % (q, psi[0], psi[1], live, n - 2 * (q - 1), tp[0], tp[1], deep))
        XBAR[n] = tot
        CUR[0] = None
        used = sorted(USED.get(n, []))
        assert all(r < n for r in used), (n, used)
        out('n = %2d  xbar* = %s = %.6f   c_n + xbar* = %s = %.6f   bb(n) = %s' % (n, tot, float(tot), c(n) + tot, float(c(n) + tot), min(c(n) + tot, Fr(47, 128))))
        out('     largest bb argument used: %d (< n: %s)' % (max(used), max(used) < n))
        for p in parts: out('     ' + p)
        sys.stdout.flush()

if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 30)
