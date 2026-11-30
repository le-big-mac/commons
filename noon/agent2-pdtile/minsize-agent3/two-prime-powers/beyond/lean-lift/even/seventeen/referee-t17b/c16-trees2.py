# Referee: the deeper level of 5 for sixteen elements, exhaustively over abstract trees (see c16-trees.py for the conventions).
# For every level shape of sixteen elements that is LIVE (has a full group) and every choice of level shapes inside its classes:
# the number of signings with sum not 0 that are balanced in every deeper group (bad at the deeper power of 5).
# Reported: the largest such number when the upper level itself has NO signing of sum not 0, and when it has one.
from math import comb
import sys

def partitions_upto(n, k, hi=None):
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

# distinct nonzero polynomials of the level shapes of a class of c elements, each with one shape that gives it
PS = {}
for c in range(1, 13):
    d = {}
    for sh, pol in shapes(c):
        if pol:
            key = tuple(sorted(pol.items()))
            if key not in d:
                d[key] = sh
    PS[c] = d
    print('class of', c, ': distinct nonzero polynomials', len(d))
sys.stdout.flush()

best = {False: (0, None), True: (0, None)}
nlive = 0; count_pos = {False: 0, True: 0}
for sh, pol in shapes(16):
    if not any(len(g) == 5 for g in sh):
        continue
    nlive += 1
    upper = sum(w for s, w in pol.items() if s != 0) if pol else 0
    classes = [r for g in sh for r in g]
    if any(c > 12 or not PS[c] for c in classes):
        continue
    # all products of one polynomial per class (deduplicated as they are formed)
    cur = {((0, 1),): []}
    for c in classes:
        nxt = {}
        for key, hist in cur.items():
            a = dict(key)
            for k2, sh2 in PS[c].items():
                p = mul(a, dict(k2))
                kk = tuple(sorted(p.items()))
                if kk not in nxt:
                    nxt[kk] = hist + [(c, sh2)]
        cur = nxt
    for key, hist in cur.items():
        v = sum(w for s, w in key if s != 0)
        if v:
            count_pos[upper > 0] += 1
            if v > best[upper > 0][0]:
                best[upper > 0] = (v, (sh, hist))
print('live level shapes of sixteen elements:', nlive)
print('upper level WITHOUT a signing of sum not 0: distinct deeper polynomials with a term of sum not 0:', count_pos[False], '; largest deeper count:', best[False])
print('upper level WITH a signing of sum not 0: distinct deeper polynomials with a term of sum not 0:', count_pos[True], '; largest deeper count:', best[True])
