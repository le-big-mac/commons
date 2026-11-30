# Referee's exhaustive check, over abstract 5-trees of sixteen elements, of
#   "at most one level of 5 has a signing outside F_0 bad at its power"  and  "|N_5 \ F_0| <= 128".
# "Bad at 5^i" for a prime power is: in every group at level i (class modulo 5^(i-1)) the five sums of signs over
# its subclasses (classes modulo 5^i) are equal (this is divisibility by Phi_{5^i}(X) = 1 + Y + .. + Y^4, Y = X^(5^(i-1))).
# A LEVEL SHAPE of c elements = a multiset of groups, each group a partition of its size into at most five parts.
# For a pair of levels i < i': the level shape at i is a level shape of 16; every class modulo 5^i (a part of a group)
# carries a level shape at i' (the groups at level i' inside it; any number of them, as i' - i is arbitrary).
# The generating polynomial (by sum of signs) of the signings of a set that are "balanced in every group" is the product
# over groups; so a tree has a signing with sum not 0 bad at 5^i' exactly when every class has a nonzero polynomial at i'
# and some class has a term of nonzero sum.  For every class size c all level shapes are enumerated.
from math import comb
from functools import lru_cache
import sys

def partitions_upto(n, k, hi=None):
    """partitions of n into at most k parts"""
    hi = n if hi is None else hi
    if n == 0:
        yield ()
        return
    if k == 0:
        return
    for a in range(min(hi, n), 0, -1):
        for rest in partitions_upto(n - a, k - 1, a):
            yield (a,) + rest

def gpoly(g):
    """dict: total sum of signs -> number of signings of the group with five equal subclass sums"""
    sizes = list(g) + [0] * (5 - len(g))
    out = {}
    mn = min(sizes)
    for s in range(-mn, mn + 1):
        w = 1
        for r in sizes:
            if (r + s) % 2:
                w = 0; break
            w *= comb(r, (r + s) // 2)
        if w:
            out[5 * s] = out.get(5 * s, 0) + w
    return out

def mul(a, b):
    out = {}
    for x, u in a.items():
        for y, v in b.items():
            out[x + y] = out.get(x + y, 0) + u * v
    return out

GROUPS = {c: [(g, gpoly(g)) for g in partitions_upto(c, 5)] for c in range(1, 17)}

def shapes(c, maxg=None, idx=None):
    """all level shapes of c elements: multisets of groups (ordered by (size, index) non-increasing); yields (list of groups, polynomial)"""
    if c == 0:
        yield [], {0: 1}
        return
    maxg = c if maxg is None else maxg
    for gsize in range(min(maxg, c), 0, -1):
        lst = GROUPS[gsize]
        top = len(lst) if (idx is None or gsize < maxg) else idx + 1
        for j in range(top):
            g, pg = lst[j]
            for rest, pr in shapes(c - gsize, gsize, j):
                yield [g] + rest, (mul(pg, pr) if pg else {})

# per class size: number of shapes, whether some shape has a nonzero polynomial, whether some has a nonzero-sum term
info = {}
for c in range(1, 17):
    nshape = 0; feas = False; nz = False; best = 0; bestshape = None
    for sh, pol in shapes(c):
        nshape += 1
        if pol:
            feas = True
            v = sum(w for s, w in pol.items() if s != 0)
            if v:
                nz = True
                if v > best:
                    best = v; bestshape = sh
    info[c] = (nshape, feas, nz, best, bestshape)
    print('class of', c, 'elements: level shapes', nshape, ' some shape balanced:', feas, ' some with sum not 0:', nz, ' largest count with sum not 0:', best, bestshape)
sys.stdout.flush()

# level shapes of all sixteen elements at level i
ntop = 0; ntop_nz = 0; two = 0; examples = []; hist = {}
for sh, pol in shapes(16):
    ntop += 1
    v = sum(w for s, w in pol.items() if s != 0) if pol else 0
    if not v:
        continue
    ntop_nz += 1
    hist[v] = hist.get(v, 0) + 1
    classes = [r for g in sh for r in g]
    if all(info[c][1] for c in classes) and any(info[c][2] for c in classes):
        two += 1
        if len(examples) < 5:
            examples.append((sh, v))
print('level shapes of sixteen elements:', ntop, '; with a signing of sum not 0 bad at that level:', ntop_nz)
print('of these, shapes whose classes admit a deeper level with a signing of sum not 0:', two, examples)
print('largest number of signings with sum not 0 at one level:', max(hist), ' shapes attaining it:', hist[max(hist)])
print('the five largest values with numbers of shapes:', sorted(hist.items(), reverse=True)[:8])
