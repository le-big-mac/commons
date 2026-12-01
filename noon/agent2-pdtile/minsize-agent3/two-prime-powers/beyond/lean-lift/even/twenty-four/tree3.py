"""agent3, 1 December 2026.  The part of a count that comes from the powers of 3 alone, for a multiset of pairs whose
classes modulo the powers of 3 form a tree in which one class parts at each level.  A signing is bad at 3^j exactly if
the class that parts there has three equal sums and every other class modulo 3^(j-1) has sum 0; outside "sum 0" these
sets are disjoint for different levels, so the number of signings outside "sum 0" that are bad at a power of 3 is
    sum over the parting classes N of  E(a, b, c) * product over the other classes alive then of C(s, s/2),
E(a, b, c) = sum over s != 0 of C(a, (a+s)/2) C(b, (b+s)/2) C(c, (c+s)/2)   (a class that parts in two gives nothing).
This program finds, for each even m, the largest value of that sum over all trees and all orders of parting (a search
over the multisets of alive class sizes), and prints the order.  It says nothing about the divisors with 5 or 7.
usage: tree3.py M_MAX"""
import sys
from math import comb
from functools import lru_cache
def E(a, b, c):
    return sum(comb(a, (a + s) // 2) * comb(b, (b + s) // 2) * comb(c, (c + s) // 2) for s in range(-min(a, b, c), min(a, b, c) + 1, 2) if s != 0)
def cb(s): return comb(s, s // 2)
def splits(n):
    out = []
    for a in range(n - 4, 1, -2):
        for b in range(min(a, n - a - 2), 1, -2):
            c = n - a - b
            if 2 <= c <= b: out.append((a, b, c))
    return out
@lru_cache(None)
def V(state):
    best = (0, None)
    for i, n in enumerate(state):
        if n < 6 or (i and state[i - 1] == n): continue
        rest = state[:i] + state[i + 1:]; z = 1
        for s in rest: z *= cb(s)
        for sp in splits(n):
            g = E(*sp) * z; new = tuple(sorted(rest + sp, reverse=True)); v = g + V(new)[0]
            if v > best[0]: best = (v, (n, sp, g, new))
    return best
def path(state):
    out = []
    while True:
        v, step = V(state)
        if step is None: return out
        out.append('%d -> %s: %d' % (step[0], step[1], step[2])); state = step[3]
def order_of(m, first=None):
    """the partings in order, as (size, (a, b, c)), of the best tree for m elements; with first=(a, b, c) the best tree that begins with that first split"""
    out = []; state = (m,)
    if first:
        out.append((m, tuple(first))); state = tuple(sorted(first, reverse=True))
    while True:
        v, step = V(state)
        if step is None: return out
        out.append((step[0], step[1])); state = step[3]
def value_of(m, first=None):
    if not first: return V((m,))[0]
    return E(*first) + V(tuple(sorted(first, reverse=True)))[0]
if __name__ == '__main__':
    for m in range(6, int(sys.argv[1]) + 1, 2):
        v, step = V((m,)); c = cb(m)
        print('m = %2d: %12d outside sum 0 (%.5f of C(m, m/2) = %d); %s' % (m, v, v / c, c, '; '.join(path((m,)))))
        # the best with each first split, for the larger m
        if m >= 20:
            alt = sorted(((E(*sp) + V(tuple(sorted(sp, reverse=True)))[0], sp) for sp in splits(m)), reverse=True)[:5]
            print('        by the first split: ' + ', '.join('%s %d' % (sp, val) for val, sp in alt))
