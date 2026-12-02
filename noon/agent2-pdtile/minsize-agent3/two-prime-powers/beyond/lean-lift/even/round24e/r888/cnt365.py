"""Role R888.  A helper: the number of vectors k_X (eight elements in the five classes of a large list, one order for each
list), which R886's Statement U16 (ii) gives as 365, and the number over all 35 orders (4495 in s888g.py)."""
import itertools
from s888 import comps, LARGE
one = sum(1 for s in LARGE for k in comps(8, s)); allo = sum(1 for s in {q for s in LARGE for q in itertools.permutations(s)} for k in comps(8, s))
print('one order for each list:', one, '; all 35 orders:', allo); assert one == 365 and allo == 4495
from s888 import amax
big = [(k, tuple(a - b for a, b in zip(s, k)), amax(k, tuple(a - b for a, b in zip(s, k)))) for s in LARGE for k in comps(8, s) if amax(k, tuple(a - b for a, b in zip(s, k))) > 30]
print('the pairs (k_X, k_X\') with a > 30, one order for each list (k_X, k_X\', a(k_X, k_X\')):', big)
assert sorted(big) == sorted([((0, 2, 2, 2, 2), (8, 0, 0, 0, 0), 56)] + [tuple(x) for x in [((1, 1, 2, 2, 2), (7, 1, 0, 0, 0), 35), ((1, 2, 1, 2, 2), (7, 0, 1, 0, 0), 35), ((1, 2, 2, 1, 2), (7, 0, 0, 1, 0), 35), ((1, 2, 2, 2, 1), (7, 0, 0, 0, 1), 35)]])
from s888 import amax as _a
assert _a((8, 0, 0, 0, 0), (0, 2, 2, 2, 2)) == 1
print('asserted: a = 56 exactly when X\' is the class of eight (then a(k_X\', k_X) = 1); a = 35 exactly when seven elements of X\' and one of X are in the class of eight')
