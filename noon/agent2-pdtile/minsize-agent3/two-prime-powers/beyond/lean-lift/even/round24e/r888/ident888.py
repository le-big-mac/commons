"""Role R888, revision.  Referee r888b's change 4: S5(k) = Q_1 + Q_2 + Q_3, and S5(k) = 0 unless TWO unions have a large list.
Asserted on all ways k of the thirteen heavy lists (up to the names of the three classes) and on all ways with k_1 + k_2 and
k_1 + k_3 large lists (ordered classes; B heavy or not)."""
import itertools
from s888 import HEAVY, comps, Q, kind, LARGE
from s5max import S5
def qsum(k1, k2, k3): return Q(k1, k2, k3) + Q(k2, k1, k3) + Q(k3, k1, k2)
def nlarge(k1, k2, k3): return [kind(tuple(a + b for a, b in zip(x, y))) for x, y in ((k1, k2), (k1, k3), (k2, k3))].count('L')
n = 0; pos = 0; seen = set(); allways = 0
for L, nb in HEAVY:
    for k1 in comps(8, L):
        r1 = tuple(a - b for a, b in zip(L, k1))
        for k2 in comps(8, r1):
            k3 = tuple(a - b for a, b in zip(r1, k2)); allways += 1; key = tuple(sorted([k1, k2, k3]))
            if key in seen: continue
            seen.add(key); n += 1; v = S5((k1, k2, k3)); assert v == qsum(k1, k2, k3), (k1, k2, k3)
            if v: pos += 1; assert nlarge(k1, k2, k3) >= 2
print('heavy lists:', allways, 'ways,', n, 'up to the names of the classes: S5 = Q_1 + Q_2 + Q_3 on each;', pos, 'of them with S5 > 0, each with two or three large lists (asserted)')
ALL = list(comps(8, (8, 8, 8, 8, 8))); PERMS = {q for s in LARGE for q in itertools.permutations(s)}; n2 = 0; pos2 = 0; mn = None
for k1 in ALL:
    part2 = [tuple(a - b for a, b in zip(s, k1)) for s in PERMS if all(a >= b for a, b in zip(s, k1))]
    for k2 in part2:
        for k3 in part2:
            n2 += 1; v = S5((k1, k2, k3)); assert v == qsum(k1, k2, k3), (k1, k2, k3)
            if v: pos2 += 1
            mn = v if mn is None else min(mn, v)
print('ways with two large unions at one level:', n2, ': S5 = Q_1 + Q_2 + Q_3 on each (asserted);', pos2, 'of them with S5 > 0; the least S5:', mn)
print('ident888: every assertion passed')
