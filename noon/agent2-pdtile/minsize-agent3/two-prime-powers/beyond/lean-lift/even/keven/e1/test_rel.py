"""Lemma 3a (short integer relations among m-th roots of unity, 3 not dividing m): a relation a with
sum |a_y| <= 9 is 0 or +-(the indicator of a coset of a subgroup of prime order).  Exhaustive over the vectors listed
(up to the sign of the whole vector where it says so)."""
import itertools, sys
import numpy as np
from tools import *
def primes(n): return [p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))]
def lines(m):
    out = set()
    for p in primes(m):
        for y0 in range(m // p): out.add(tuple(sorted((y0 + t * (m // p)) % m for t in range(p))))
    return out
tot = dict(vec=0, rel=0, bad=0)
def check(m, A, L):
    R = A.astype(np.int64) @ redmat(m)
    rel = ~np.any(R != 0, axis=1) & np.any(A != 0, axis=1); tot['vec'] += len(A); n = 0
    for a in A[rel]:
        sup = tuple(np.nonzero(a)[0]); vals = set(int(x) for x in a[list(sup)]); n += 1
        if not (sup in L and (vals == {1} or vals == {-1})): tot['bad'] += 1; print("FAIL", m, a)
    tot['rel'] += n; return n
for m in (5, 7):
    A = np.array([a for a in itertools.product(range(-2, 3), repeat=m) if sum(map(abs, a)) <= 9], dtype=np.int8)
    n = check(m, A, lines(m)); print(f"m = {m}: all a with |a_y| <= 2 and sum |a_y| <= 9: {len(A)} vectors, {n} nonzero relations, each +-(a line)", flush=True)
for m, smax in ((25, 5), (35, 5), (49, 4), (55, 4), (65, 4), (175, 3)):
    L = lines(m); cnt = 0; nrel = 0
    for s in range(1, smax + 1):
        SG = np.array([(1,) + sg for sg in itertools.product((1, -1), repeat=s - 1)], dtype=np.int8)   # first sign +
        it = itertools.combinations(range(m), s)
        while True:
            sups = np.array(list(itertools.islice(it, 20000)), dtype=np.int64)
            if len(sups) == 0: break
            A = np.zeros((len(sups) * len(SG), m), dtype=np.int8)
            rows = np.repeat(np.arange(len(sups)), len(SG)) * len(SG) + np.tile(np.arange(len(SG)), len(sups))
            for j in range(s): A[rows, np.repeat(sups[:, j], len(SG))] = np.tile(SG[:, j], len(sups))
            cnt += len(A); nrel += check(m, A, L)
    print(f"m = {m}: all a with entries 0, +-1, at most {smax} nonzero, first nonzero entry +1: {cnt} vectors, {nrel} nonzero relations, each a line ({len(L)} lines in the group)", flush=True)
for m in (35,):
    L = lines(m); cnt = 0; nrel = 0; it = itertools.combinations(range(m), 7)
    while True:
        sups = np.array(list(itertools.islice(it, 200000)), dtype=np.int64)
        if len(sups) == 0: break
        A = np.zeros((len(sups), m), dtype=np.int8); A[np.arange(len(sups))[:, None], sups] = 1
        cnt += len(A); nrel += check(m, A, L)
    print(f"m = {m}: all a with entries 0, 1 and seven nonzero: {cnt} vectors, {nrel} nonzero relations, each a line", flush=True)
print("total", tot)
