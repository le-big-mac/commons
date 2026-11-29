#!/usr/bin/env python3
"""Two more trials of statements of arXiv:2611.00307 on small cases (not proofs).
(1) Theorems 4.7(a), 4.9: for integer vectors v of five positive lengths, the pinned
    ratios and k0(v) = lcm of their denominators; the paper says k0 <= 10, denominators
    in {2,3,4,5,7,8,9}, and names the vectors with k0 = 7, 8, 9, 10.
(2) Corollary 9.2 in the form of Lemma 5.1(c) (twelve.tex:67): every primitive S' in Z_N
    with at most eleven elements, sum of zeta^s = 0 and a spectrum in Z_N is periodic.
Usage: python -I check_more.py MAXENTRY MAXN
"""
import itertools
import math
import sys
import time
from fractions import Fraction

import numpy as np

TOL = 1e-8


def in_span_ones(rows, n):
    """Is the all-ones vector in the rational span of the 0/1 rows? Exact."""
    M = [[Fraction(x) for x in r] for r in rows]
    target = [Fraction(1)] * n
    # Gaussian elimination on columns: solve sum c_i rows_i = ones  <=> rank test
    A = [list(col) for col in zip(*M)]  # n x t
    aug = [A[i] + [target[i]] for i in range(n)]
    t = len(rows)
    r = 0
    for c in range(t):
        piv = next((i for i in range(r, n) if aug[i][c] != 0), None)
        if piv is None:
            continue
        aug[r], aug[piv] = aug[piv], aug[r]
        pv = aug[r][c]
        aug[r] = [x / pv for x in aug[r]]
        for i in range(n):
            if i != r and aug[i][c] != 0:
                f = aug[i][c]
                aug[i] = [x - f * y for x, y in zip(aug[i], aug[r])]
        r += 1
    return all(not (all(x == 0 for x in row[:-1]) and row[-1] != 0) for row in aug)


def pinned(v):
    n = len(v)
    L = sum(v)
    by = {}
    for mask in range(1, 2 ** n - 1):
        row = [(mask >> j) & 1 for j in range(n)]
        by.setdefault(sum(x * y for x, y in zip(row, v)), []).append(row)
    out = set()
    for alpha, rows in by.items():
        if in_span_ones(rows, n):
            out.add(Fraction(alpha, L))
    return out


maxe = int(sys.argv[1]) if len(sys.argv) > 1 else 10
maxN = int(sys.argv[2]) if len(sys.argv) > 2 else 20

R = {Fraction(a, b) for a, b in [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (4, 5), (2, 7), (3, 7),
                                 (4, 7), (5, 7), (3, 8), (5, 8), (4, 9), (5, 9)]}
named = {7: [(1, 1, 1, 1, 3), (1, 1, 1, 2, 2)], 8: [(1, 1, 1, 2, 3)], 9: [(1, 1, 2, 2, 3)],
         10: [(1, 2, 2, 2, 3), (1, 1, 2, 2, 4)]}
seen_ratios = set()
count = {}
bad = 0
nvec = 0
t0 = time.time()
for v in itertools.combinations_with_replacement(range(1, maxe + 1), 5):
    if math.gcd(*v) != 1:
        continue
    nvec += 1
    P = pinned(v)
    seen_ratios |= P
    k0 = math.lcm(*[p.denominator for p in P]) if P else 1
    count[k0] = count.get(k0, 0) + 1
    if not P <= R or k0 > 10:
        bad += 1
        print("  AGAINST Theorem 4.7/4.9:", v, sorted(P), k0)
    if k0 in named and tuple(sorted(v)) not in named[k0]:
        bad += 1
        print("  k0 =", k0, "at a vector the paper does not name:", v)
print(f"(1) five lengths: {nvec} primitive integer vectors with entries <= {maxe}; "
      f"k0 counts {dict(sorted(count.items()))}; ratios seen {len(seen_ratios)} of the paper's 17; "
      f"missing {sorted(R - seen_ratios)}; against the paper: {bad}; {time.time() - t0:.0f} s")


def spectral_sets(N, k, deadline):
    W = np.exp(2j * np.pi * np.outer(np.arange(N), np.arange(N)) / N)
    it = itertools.combinations(range(1, N), k - 1)
    while True:
        chunk = list(itertools.islice(it, 30000))
        if not chunk:
            return
        if time.time() > deadline:
            raise TimeoutError
        C = np.array(chunk, dtype=np.int64)
        vals = np.ones((len(chunk), N), dtype=complex)
        for j in range(k - 1):
            vals += W[C[:, j], :]
        Zm = np.abs(vals) < TOL
        Zm[:, 0] = False
        rows = np.nonzero(Zm[:, 1] & (Zm.sum(axis=1) >= k - 1))[0]   # 1 in Z(S'): the roots sum to zero
        for r in rows:
            S = (0,) + tuple(int(x) for x in C[r])
            if math.gcd(N, *S[1:]) != 1:
                continue
            Z = set(int(t) for t in np.nonzero(Zm[r])[0])
            cand = sorted(Z)

            def grow(cur, start):
                if len(cur) == k - 1:
                    return True
                for i in range(start, len(cand)):
                    c = cand[i]
                    if all(((c - d) % N) in Z for d in cur):
                        cur.append(c)
                        if grow(cur, i + 1):
                            return True
                        cur.pop()
                return False

            if grow([], 0):
                yield S


deadline = time.time() + 200
print("(2) k, N range done, primitive vanishing sets with a spectrum, of them aperiodic (the paper: none for k <= 11)")
for k in range(2, 12):
    n_with = n_aper = 0
    done = None
    try:
        for N in range(k, maxN + 1):
            for S in spectral_sets(N, k, deadline):
                n_with += 1
                Sset = set(S)
                if not any({(s + t) % N for s in Sset} == Sset for t in range(1, N)):
                    n_aper += 1
                    print("   APERIODIC:", N, S)
            done = N
    except TimeoutError:
        print(f"   k={k}: time limit reached after N={done}")
    print(f"  k={k:2d}  N<= {done}  with spectrum={n_with:6d}  aperiodic={n_aper}")
