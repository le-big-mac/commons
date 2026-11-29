"""agent3, 29 November 2026.  Designs with single elements, for an odd (or even) number of marks.

A design: single elements 0, ..., s-1 and, for each prime p of the design, a set A_p of p - 1 of them.  The multiset:
on Z_L, L the product of the primes, the element i is nonzero modulo p exactly if i is in A_p, the elements of A_p
taking the p - 1 nonzero residues once each; and m - s copies of 0.  (Shared family: the A_p nested.  Unshared
family: the A_p disjoint.)

The rule used here to count (it follows from the slice criterion; it is CHECKED below against two exact counters
that do not use it, not proved in this file): a signing is bad if and only if the signs add up to 0, or there is a
nonempty set F of primes of the design whose sets A_p are pairwise disjoint, each A_p with one sign v_p throughout,
such that all the signs add up to the sum of p * v_p over F."""
import sys
from math import comb, prod
from itertools import product, combinations
from fractions import Fraction as Fr
def crt(res, mods):
    L = prod(mods); x = 0
    for r, m in zip(res, mods):
        M = L // m; x += r * M * pow(M, -1, m)
    return x % L
def multiset(design, s):
    """the single elements of the design as residues modulo L"""
    P = sorted(design); out = []; nxt = {p: 0 for p in P}
    for i in range(s):
        rr = []
        for p in P:
            if i in design[p]: nxt[p] += 1; rr.append(nxt[p])
            else: rr.append(0)
        out.append(crt(rr, P))
    assert all(nxt[p] == p - 1 for p in P)
    return out, prod(P)
def counts(design, s):
    """f[v] = number of signings of the s single elements for which heavy sum v makes the signing bad"""
    P = sorted(design)
    sig = {}
    for i in range(s):
        key = tuple(p for p in P if i in design[p]); sig[key] = sig.get(key, 0) + 1
    atoms = sorted(sig.items())                      # (primes containing the atom, size)
    disjoint = {(p, q): not (design[p] & design[q]) for p in P for q in P if p < q}
    f = {}
    for states in product((1, -1, 0), repeat=len(atoms)):
        if any(st == 0 and k == 1 for st, (key, k) in zip(states, atoms)): continue   # one element is never mixed
        # distribution of the sum of the single elements' signs
        dist = {0: 1}
        for st, (key, k) in zip(states, atoms):
            if st: step = {st * k: 1}
            else: step = {2 * j - k: comb(k, j) for j in range(1, k)}
            nd = {}
            for a, wa in dist.items():
                for b, wb in step.items(): nd[a + b] = nd.get(a + b, 0) + wa * wb
            dist = nd
        mono = {}
        for p in P:
            sg = {st for st, (key, k) in zip(states, atoms) if p in key}
            if len(sg) == 1 and 0 not in sg: mono[p] = sg.pop()
        totals = {0}
        def grow(F, t, start):
            for idx in range(start, len(cand)):
                p = cand[idx]
                if all(disjoint[(min(p, q), max(p, q))] for q in F):
                    t2 = t + p * mono[p]; totals.add(t2); grow(F + [p], t2, idx + 1)
        cand = sorted(mono); grow([], 0, 0)
        for t in totals:
            for sg_sum, w in dist.items(): f[t - sg_sum] = f.get(t - sg_sum, 0) + w
    return f
def P_(k, v):
    if k < 0 or abs(v) > k or (k + v) % 2: return 0
    return Fr(comb(k, (k + v) // 2), 2 ** k)
def share(f, s, m): return sum(Fr(n, 2 ** s) * P_(m - s, v) for v, n in f.items())
def D_shared(P):
    return {p: frozenset(range(p - 1)) for p in P}, max(P) - 1
def D_unshared(P):
    d = {}; c = 0
    for p in P: d[p] = frozenset(range(c, c + p - 1)); c += p - 1
    return d, c
if __name__ == '__main__':
    # checks against eng2.values_w (and eng.values on small moduli): the dictionaries of counts must be equal
    from eng import values
    from eng2 import values_w
    tests = {'shared 3,5,7': D_shared((3, 5, 7)), 'shared 3,5,7,11': D_shared((3, 5, 7, 11)),
             'unshared 3,5': D_unshared((3, 5)), 'unshared 3,5,7': D_unshared((3, 5, 7)),
             '3,5,7 apart; 11, 13 riding': ({3: frozenset((0, 1)), 5: frozenset(range(2, 6)), 7: frozenset(range(6, 12)),
                                             11: frozenset(range(2, 12)), 13: frozenset(range(12))}, 12),
             '3,5 apart; 7 on both': ({3: frozenset((0, 1)), 5: frozenset(range(2, 6)), 7: frozenset(range(6))}, 6),
             '3 inside 7; 5 apart': ({3: frozenset((0, 1)), 7: frozenset(range(6)), 5: frozenset(range(6, 10))}, 10),
             '3,5,11 apart; 7 inside 11': ({3: frozenset((0, 1)), 5: frozenset(range(2, 6)), 11: frozenset(range(6, 16)),
                                            7: frozenset(range(6, 12))}, 16)}
    ok = True
    for name, (d, s) in tests.items():
        B, L = multiset(d, s); f = counts(d, s)
        mult = {}
        for b in B: mult[b] = mult.get(b, 0) + 1
        c, r = values_w(mult, L)
        f0 = {v: n for v, n in f.items() if n}; c0 = {v: n for v, n in c.items() if n}
        same = (f0 == c0 and r == s)
        if L <= 1155:
            c2, r2 = values(B, L); same = same and {v: n for v, n in c2.items() if n} == f0
        ok = ok and same
        print('%-30s s = %2d L = %7d  rule = values_w%s: %s' % (name, s, L, ' = values' if L <= 1155 else '', same), flush=True)
    print('ALL EQUAL' if ok else 'A DIFFERENCE')
