"""agent3, 29 November 2026.  The search's sixteen on Z_135 (eight pairs, 15210 bad signings) lifted to Z_945: every
placement of its eight pairs into the classes modulo 7 with sizes (4,2,2,2,2,2,2) (two pairs share a class; one
placement from each orbit of the maps x -> ux + t modulo 7), counted exactly: the signings bad at a divisor of 135 are
those of the multiset on Z_135 (the same for every lift), and to them come the signings bad at a divisor of 945 that
7 divides.  Integer arithmetic of recount16.py.  usage: lift7.py PART OF   (PART of OF: every OF-th placement)"""
import sys, itertools, numpy as np
from recount16 import reduced, divisors
part, of = int(sys.argv[1]), int(sys.argv[2])
BASE = [1, 25, 48, 49, 62, 80, 98, 102]          # each twice, on Z_135
m = 16; idx = np.arange(1 << (m - 1), dtype=np.int64)
A = np.ones((len(idx), m), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
def mask(B, ds):
    out = np.zeros(len(idx), dtype=bool)
    for d in ds: out |= ~np.any((A @ RED[d][np.array(B) % d]) != 0, axis=1)
    return out
D135 = divisors(135); D7 = [d for d in divisors(945) if d % 7 == 0]
RED = {d: reduced(d) for d in D135 + D7}
base = mask([b for b in BASE for _ in range(2)], D135); nbase = 2 * int(base.sum()); assert nbase == 15210, nbase
def canon(lab):
    return min(tuple((u * x + t) % 7 for x in lab) for u in range(1, 7) for t in range(7))
seen = set(); todo = []
for pair in itertools.combinations(range(8), 2):
    rest = [i for i in range(8) if i != pair[1]]
    for perm in itertools.permutations(range(7)):
        lab = [0] * 8
        for i, c in zip(rest, perm): lab[i] = c
        lab[pair[1]] = lab[pair[0]]
        c = canon(lab)
        if c not in seen: seen.add(c); todo.append(c)
todo.sort()
if part == 0: print('placements up to the maps x -> ux + t: %d' % len(todo), flush=True)
best = 0; hist = {}
for k, lab in enumerate(todo):
    if k % of != part: continue
    # the element congruent to b modulo 135 and to lab modulo 7
    B = []
    for b, c in zip(BASE, lab):
        x = next(x for x in range(b, 945, 135) if x % 7 == c); B += [x, x]
    tot = 2 * int((base | mask(B, D7)).sum()); hist[tot] = hist.get(tot, 0) + 1
    if tot > best:
        best = tot; print('placement %d: %d on Z_945: %s' % (k, tot, sorted(B)), flush=True)
print('part %d of %d: counts met: %s' % (part, of, ', '.join('%d: %d placements' % (v, c) for v, c in sorted(hist.items()))))
