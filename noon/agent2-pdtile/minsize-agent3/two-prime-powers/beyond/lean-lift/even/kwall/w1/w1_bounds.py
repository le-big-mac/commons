"""W1: bounds for one class of n elements (n even) on every odd modulus.

  xbar*(n) >= P(B bad somewhere and sigma(B) != 0)   (so also >= x(B), y(B))
  h*(n)    >= P(B flat at some d with v_3(d) > depth(B), and sigma(B) = 0)
  y*(n)    >= P(B flat at some m > 1 prime to 3, sigma != 0)

Rules (proved in result.md, sections 2 and 3):
  xbar*(n) = xi*(n) + sum over primes q >= 5, q <= n of [ Psi_q(n) + Deep_q(n) ]
  Psi_q(n)  = max over full-group shapes r_1 >= ... >= r_q >= 1 and R = n - sum r of lambda_q(r; R; sigma != 0 used if R = 0)
  Deep_q(n) = (floor((n-1)/(q-1)) - 1) * 2^-(q-1) * Top_q(n - 2(q-1)),  Top_q(k) = max lambda_q over shapes with sum r + R <= k
Exact fractions, except xi(m) for m >= 26, read as decimals from quarter/one/rec3-240.out and rounded up by 1e-8.
"""
import sys
from fractions import Fraction as Fr
from math import comb
from functools import lru_cache
from itertools import combinations

NMAX = int(sys.argv[1]) if __name__ == '__main__' and len(sys.argv) > 1 else 30
REC = '/home/agent3/lean/lift-check/even/quarter/one/rec3-240.out'

def P(n, w):
    return Fr(comb(n, (n + w) // 2), 2 ** n) if (n + w) % 2 == 0 and abs(w) <= n else Fr(0)
def c(n):  # largest point probability of a sum of n signs
    return Fr(comb(n, n // 2), 2 ** n)

# xi(m) of quarter/one (largest share "bad at some 3^i, i >= 1, not at 1" on powers of 3), read from its output
XI = {}
for line in open(REC):
    t = line.split()
    if len(t) > 4 and t[0] == 'm' and t[1] == '=' and t[3] == 'xi':
        m = int(t[2]); v = t[5]
        if '/' in v or v == '0':
            XI[m] = Fr(v)
        else:
            XI[m] = Fr(v) + Fr(1, 10 ** 8)
def xi(m):
    if m in XI: return XI[m]
    # not listed in the file: quarter/one's C1 (odd m: c_(m-2)/2) and C2, C3 with its Proposition T (even m: at most 309/8192 and c_m/2)
    return c(m - 2) / 2 if m % 2 else min(c(m) / 2, Fr(309, 8192))
def t3(r):  # largest bad share of r elements on powers of 3 (quarter/one Theorems A, B)
    if r == 1: return Fr(0)
    return xi(r) if r % 2 else c(r) + xi(r)

# bb(r): a bound for the bad share of r elements on every odd modulus
BB = {0: Fr(1), 1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128),
      9: Fr(55, 256), 11: Fr(105, 512), 13: Fr(831, 4096)}     # 9, 11, 13: b(m) of quarter/one's table
XBAR = {}
def bb(r):
    if r in BB: return BB[r]
    if r % 2: return Fr(1, 4)               # quarter/one, Theorem Q: beta(m) <= 1/4 for odd m >= 5
    if r in XBAR: return min(c(r) + XBAR[r], Fr(47, 128))
    return Fr(47, 128)                      # quarter/one, Theorem Q: beta(m) <= 47/128 for even m >= 8

@lru_cache(None)
def parts(total, k, mx):
    """partitions of total into exactly k parts, each between 1 and mx, nonincreasing"""
    if k == 0: return ((),) if total == 0 else ()
    out = []
    for a in range(min(mx, total - (k - 1)), 0, -1):
        if a * k < total: break
        for rest in parts(total - a, k - 1, a):
            out.append((a,) + rest)
    return tuple(out)

@lru_cache(None)
def res3(r):
    """distribution of the sum of r signs: dict sum -> prob"""
    return {w: P(r, w) for w in range(-r, r + 1, 2)}

def R3(shape, nonzero_total):
    """P(all subclass sums congruent mod 3 [and total sum != 0 if nonzero_total])"""
    tot = Fr(0)
    for w in range(3):
        # distribution of the total over the subclasses, each restricted to sums = w mod 3
        dist = {0: Fr(1)}
        for r in shape:
            nd = {}
            for s, p in res3(r).items():
                if (s - w) % 3 == 0:
                    for s0, p0 in dist.items():
                        nd[s0 + s] = nd.get(s0 + s, 0) + p0 * p
            dist = nd
            if not dist: break
        for s, p in dist.items():
            if not (nonzero_total and s == 0):
                tot += p
    return tot

def matchings(lst):
    """all ways to pair up the list into floor(len/2) disjoint pairs (one element left if odd)"""
    if len(lst) < 2:
        yield []
        return
    if len(lst) % 2 == 1:
        for i in range(len(lst)):
            yield from matchings(lst[:i] + lst[i + 1:])
        return
    a = lst[0]
    for i in range(1, len(lst)):
        for m in matchings(lst[1:i] + lst[i + 1:]):
            yield [(a, lst[i])] + m

@lru_cache(None)
def best_pairing(big, q):
    bq = t3 if q == 5 else bb
    best = Fr(1)
    seen = set()
    for m in matchings(list(big)):
        key = tuple(sorted(m))
        if key in seen: continue
        seen.add(key)
        v = Fr(1)
        for a, b in m: v *= bq(a + b)
        if v < best: best = v
    return best

def e2(m2):
    return Fr(1) if m2 < 2 else Fr(1, 2 ** m2) + 2 * Fr(1, 4 ** m2)

@lru_cache(None)
def phi(shape, q, R0):
    """bound for the event on the signs of a full group G with these subclass sizes; R0: all of B is in G and sigma(B) != 0"""
    bq = t3 if q == 5 else bb
    k = sum(1 for r in shape if r == 1)
    cands = []
    if k >= 1:                                   # rule (S)
        v = Fr(1, 2 ** (k - 1))
        for r in shape:
            if r >= 2: v *= bq(r + 1)
        cands.append(v)
    else:
        m2 = sum(1 for r in shape if r == 2)
        big = tuple(r for r in shape if r >= 3)
        if m2 == q:                              # rule (E2), all subclasses of two
            cands.append(2 * Fr(1, 4 ** q) if R0 else e2(q))
        elif m2 >= 2:                            # rule (E2) with a pairing of the others
            cands.append(e2(m2) * best_pairing(big, q))
        cands.append(best_pairing(tuple(shape), q))   # rule (P): Proposition 5's pairing
    if q == 5:                                   # rule (M3)
        cands.append(R3(shape, R0))
    return min(cands)

def lam(shape, q, R, use_sigma):
    if R == 1: return Fr(0)
    if R == 0: return phi(shape, q, use_sigma)
    return phi(shape, q, False) * bb(R)

def psi(q, n):
    best = (Fr(0), None)
    for tot in range(q, n + 1):
        R = n - tot
        if R == 1: continue
        for shape in parts(tot, q, tot):
            v = lam(shape, q, R, True)
            if v > best[0]: best = (v, (shape, R))
    return best

@lru_cache(None)
def top(q, k):
    best = Fr(0)
    for tot in range(q, k + 1):
        for R in range(0, k - tot + 1):
            if R == 1: continue
            for shape in parts(tot, q, tot):
                v = lam(shape, q, R, False)
                if v > best: best = v
    return best

def primes_upto(n):
    return [p for p in range(5, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]

def hstar(n):
    """Lemma C: max over the class sizes (r0 >= r1 >= r2 >= 0, r1 >= 1) of min over u of bb(n - r_u) * c(r_u)"""
    best = (Fr(0), None)
    for r0 in range(n, 0, -1):
        for r1 in range(min(r0, n - r0), 0, -1):
            r2 = n - r0 - r1
            if r2 > r1 or r2 < 0: continue
            v = min(bb(n - ru) * c(ru) for ru in (r0, r1, r2) if n - ru >= 1)
            if v > best[0]: best = (v, (r0, r1, r2))
    return best

if __name__ == '__main__':
    print('xbar*(n) = xi*(n) + sum_q [Psi_q(n) + Deep_q(n)];  NMAX =', NMAX)
    XBAR[2] = Fr(0); XBAR[4] = Fr(0); XBAR[6] = Fr(1, 32); XBAR[8] = Fr(1, 32)
    table = {}
    for n in range(10, NMAX + 1, 2):
        terms = []
        tot = xi(n)
        for q in primes_upto(n):
            pv, where = psi(q, n)
            lev = (n - 1) // (q - 1)
            dv = (lev - 1) * Fr(1, 2 ** (q - 1)) * top(q, n - 2 * (q - 1)) if lev >= 2 and n - 2 * (q - 1) >= q else Fr(0)
            tot += pv + dv
            terms.append((q, pv, where, dv))
        old = xi(n) + Fr(118569, 1000000)
        XBAR[n] = min(tot, old)
        table[n] = tot
        print('n = %2d  xi = %-14s Psi/Deep: %s' % (n, xi(n) if xi(n).denominator < 10 ** 7 else '%.8f' % float(xi(n)),
              '; '.join('q=%d: %s at %s%s' % (q, pv if pv.denominator < 10 ** 6 else '%.6f' % float(pv), w,
                                                 (' + deep %.6f' % float(dv)) if dv else '') for q, pv, w, dv in terms)))
        print('        xbar*(%d) = %s = %.6f   (c_n = %.6f, ratio %.4f; the chain of quarter/one gives xi + W\' ; xi + 0.118569 = %.6f)'
              % (n, tot if tot.denominator < 10 ** 9 else 'frac', float(tot), float(c(n)), float(tot / c(n)), float(old)))
    print()
    print('h*(n) (Lemma C), with the class sizes where the bound is largest, and c_n, c_(n-2)/2:')
    for n in range(2, NMAX + 1, 2):
        hv, where = hstar(n)
        print('n = %2d  h* = %-12s = %.6f at %s   c_n = %.6f  c_(n-2)/2 = %.6f' % (n, hv if hv.denominator < 10 ** 7 else 'frac', float(hv), where, float(c(n)), float(c(n - 2) / 2)))
