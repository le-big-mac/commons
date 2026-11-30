# t_caseb.py -- referee, second look: a multiset in which BOTH pairs {3,5} and {3,7} are admissible at 11 and the level
# of 11 does NOT have the structure ((9,1^10); 0): eleven single elements and one U-piece of eight, S_3 u S_7 = that
# piece, S_5 inside S_7.  Counted exactly from the definition; the admissible P at 11 are read from the multiset.
import random
import rt19 as R
import chk19
rng = random.Random(901)
ALL = list(range(19))
S = {3: frozenset({0, 1}), 5: frozenset({2, 3, 4, 5}), 7: frozenset({2, 3, 4, 5, 6, 7})}
U8 = frozenset(range(8))
T13 = frozenset({0, 1, 2, 3, 4, 5, 8})
T17 = frozenset({9, 10, 11})
parts = [R.res_single(p, 1, S[p], rng) for p in (3, 5, 7)]
parts.append(R.res_q(11, 2, [x for x in ALL if x not in U8], [], [U8], rng))
parts.append(R.res_q(13, 1, [x for x in ALL if x not in T13], [T13], [], rng))
parts.append(R.res_q(17, 1, [x for x in ALL if x not in T17], [T17], [], rng))
B, n = R.build(parts)
rec = chk19.check(B, n)
st = R.read(B, n)
a, sg, Tp, Up = st['Q'][11]
Ps = sorted(set(P for (P, v, e) in R.Zq_parts(st['Q'][11], st['S'])))
print('modulus %d = %s; level of 11: %d, single elements %d, T-pieces %s, U-pieces %s' % (n, R.factor(n), a, len(sg), [len(t) for t in Tp], [len(u) for u in Up]))
print('admissible P at 11 with a nonempty set: %s; |Z_q| = %s; bad signings: %d; pairwise disjoint: %s' % (Ps, rec['Z'], rec['count'], rec['disj']))
assert (3, 5) in Ps and (3, 7) in Ps and rec['Z'][11] == 156
