"""Referee n24a, 1 December 2026: Lemma F24 (a), the structures whose number the author's counts do not meet:
((7,5,4,2^4); 0) (384) on Z_245 with first live level 1, and the five structures with other elements (256 each) on
Z_1715 = Z_(343*5) with first live level 2 and the further live level 3.  Built so that the count of the proof is reached
if it can be; L'(B) = all signings (sum 0 included) bad at a divisor in which the exponent of 7 is the further live level.
ASSERTED: live levels as intended, the structure of the first live level, |L'(B)| at most the number of the list."""
import numpy as np
from cntref import bad_set, union, crt, structure, live_levels, divisors, factor

def run(name, n, elems, first, further, want_structure, bound):
    # elems: list of (residue modulo the power of 7, residue modulo 5)
    q7 = n // 5; B = [crt([a, b], [q7, 5]) for a, b in elems]; assert len(B) == 24, len(B)
    live = live_levels(B, n)[7]; assert live == [first, further], (name, live)
    st = structure(B, 7, first); assert st == want_structure, (name, st)
    ds = [d for d in divisors(n) if d % 7 == 0 and factor(d)[7] == further]
    sets = {d: bad_set(B, d, outside_f0=False) for d in ds}; L = union(list(sets.values()))
    out = union([bad_set(B, d, outside_f0=True) for d in ds])
    print('%s on Z_%d: live levels of 7 %s; |L\'| = %d (%d outside sum 0), by divisor %s; the number of the list: %d' % (name, n, live, len(L), len(out), {d: len(s) for d, s in sets.items()}, bound))
    print('     B =', sorted(B))
    assert len(L) <= bound, name
    return len(L)

met = {}
# ((7,5,4,2^4); 0), first live level 1, Z_245: K = class 0 modulo 7, (1^7) modulo 49, all 0 modulo 5
E = [(0 + 7 * d, 0) for d in range(7)] + [(1, r) for r in range(5)] + [(2, 0)] * 4
for c in (3, 4, 5, 6): E += [(c, 0), (c, 0)]
met['((7,5,4,2^4); 0)'] = run('((7,5,4,2^4); 0)', 245, E, 1, 2, (((7, 5, 4, 2, 2, 2, 2),), 0), 384)

# first live level 2 on Z_1715: G in the class 0 modulo 7, the others in the class 1 modulo 7
def pair(j): return [(0 + 7 * j, 0), (0 + 7 * j, 0)]
# ((2^7); 10): K = the ten others, one class modulo 49, (4,1^6) modulo 343, the four with one single element (1^5) modulo 5
E = []
for j in range(7): E += pair(j)
E += [(1 + 49 * 0, r) for r in (1, 2, 3, 4)] + [(1 + 49 * d, 0) for d in range(1, 7)]
met['((2^7); 10)'] = run('((2^7); 10)', 1715, E, 2, 3, (((2,) * 7,), 10), 256)
# ((5,2^6); 7): the class of five of G one class modulo 343, (1^5) modulo 5; K = seven others, (1^7) modulo 343
E = [(0, r) for r in range(5)]
for j in range(1, 7): E += pair(j)
E += [(1 + 49 * d, 0) for d in range(7)]
met['((5,2^6); 7)'] = run('((5,2^6); 7)', 1715, E, 2, 3, (((5, 2, 2, 2, 2, 2, 2),), 7), 256)
# ((7,2^6); 5): K = the class of seven of G, (1^7) modulo 343; five others in one class modulo 343, (1^5) modulo 5
E = [(0 + 49 * d, 0) for d in range(7)]
for j in range(1, 7): E += pair(j)
E += [(1, r) for r in range(5)]
met['((7,2^6); 5)'] = run('((7,2^6); 5)', 1715, E, 2, 3, (((7, 2, 2, 2, 2, 2, 2),), 5), 256)
# ((7,5,2^5); 2)
E = [(0 + 49 * d, 0) for d in range(7)] + [(7, r) for r in range(5)]
for j in range(2, 7): E += pair(j)
E += [(1, 0), (1, 0)]
met['((7,5,2^5); 2)'] = run('((7,5,2^5); 2)', 1715, E, 2, 3, (((7, 5, 2, 2, 2, 2, 2),), 2), 256)
# ((10,2^6); 2): K = the class of ten of G, (4,1^6) modulo 343
E = [(0, r) for r in (1, 2, 3, 4)] + [(0 + 49 * d, 0) for d in range(1, 7)]
for j in range(1, 7): E += pair(j)
E += [(1, 0), (1, 0)]
met['((10,2^6); 2)'] = run('((10,2^6); 2)', 1715, E, 2, 3, (((10, 2, 2, 2, 2, 2, 2),), 2), 256)
print('met:', met)
print('all assertions hold')
