# Referee's exhaustive run on a power of 3: every multiset of ten and of six elements of Z_(3^a) up to its tree,
# |T| from the definition for every triple of different tables of counts.   usage: exh3.py a
import sys, time, itertools
from collections import Counter
from functools import lru_cache
from core22 import *
from t_triples import Cl, Tcount

a = int(sys.argv[1])
n = 3 ** a
t0 = time.time()

def parts(m):
    out = []
    for x in range(m, 0, -1):
        for y in range(min(x, m - x), -1, -1):
            z = m - x - y
            if z <= y and z >= 0:
                out.append(tuple(t for t in (x, y, z) if t > 0))
    return out

@lru_cache(None)
def trees(m, depth):
    if depth == 0:
        return (m,)
    res = []
    for p in parts(m):
        groups = []
        for size, mult in sorted(Counter(p).items(), reverse=True):
            groups.append(list(itertools.combinations_with_replacement(trees(size, depth - 1), mult)))
        for combo in itertools.product(*groups):
            res.append(tuple(t for g in combo for t in g))
    return tuple(res)

def residues(tree, depth, base=0):
    if depth == 0:
        return [base] * tree
    out = []
    for k, ch in enumerate(tree):
        out += residues(ch, depth - 1, base + k * 3 ** (a - depth))
    return out

def tables(m):
    tabs = {}
    for tr in trees(m, a):
        A = residues(tr, a)
        c = Cl(A, n)
        key = frozenset(c.grp.items())
        if key not in tabs:
            tabs[key] = (c, set())
        tabs[key][1].add(c.sizes)
    return tabs

tx = tables(10)
ts = tables(6)
print('Z_%d: %d trees of ten elements with %d different tables; %d trees of six elements with %d different tables (%.0f s)' % (
    n, len(trees(10, a)), len(tx), len(trees(6, a)), len(ts), time.time() - t0), flush=True)
divs = divisors(n)
idx = {d: i for i, d in enumerate(divs)}
wit = [(1 << idx[d], 1 << idx[epart(d)]) for d in divs if v3(d) >= 1]
six = [c for c, _ in ts.values()]
best = {}
ntr = 0
over = 0
for cx, splits in tx.values():
    mx = 0
    for iy in range(len(six)):
        for iz in range(iy, len(six)):
            T = sum(Tcount(cx, six[iy], six[iz], n, wit))
            ntr += 1 if iy == iz else 2
            if T > mx:
                mx = T
    if mx > 16992:
        over += 1
    for s in splits:
        best[s] = max(best.get(s, 0), mx)
print('%d triples of tables (ordered); triples above 16992: %d; the largest |T|: %d' % (ntr, over, max(best.values())))
print('largest |T| by the 3-split of X (a table is filed under every 3-split that has it):',
      '; '.join('%s: %d' % (s, v) for s, v in sorted(best.items(), key=lambda t: -t[1])))
print('seconds', round(time.time() - t0))
