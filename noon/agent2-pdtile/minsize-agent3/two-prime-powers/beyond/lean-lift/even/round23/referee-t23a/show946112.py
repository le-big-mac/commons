# Referee t23a, second look: a multiset of case (E) with (v), with X_13 not empty, and exactly 946112 bad signings
# (the second number of T23's Proposition E' is attained).  Built by plan, counted exactly.
import random
from ex23 import MS
from pred23 import compare3
from gen23 import build, p_spec, ALL, M
from second import single_spec

rng = random.Random(5)
S3 = [0, 1]; S5 = [2, 3, 4, 5]; S7 = [6, 7, 8, 9, 10, 11]; y = 12; rest = list(range(13, 23))
S = {3: S3, 5: S5, 7: S7}
sp = {p: p_spec(p, S[p], rng) for p in (3, 5, 7)}
sp[11] = single_spec(S3 + S5 + S7 + [y])                                  # (v): ((13,1^10); 0), T_11 = S_3 + S_5 + S_7 + y
sp[13] = ('s', [list(rest), list(S3)] + [[b] for b in S5 + S7 + [y]])      # ((10,2,1^11); 0), class of two S_3: (e2)
sp[17] = single_spec(S3 + S5 + [13])                                      # ((7,1^16); 0) with S_3, S_5
sp[19] = single_spec([14, 15, 16, 17, 18])                                # ((5,1^18); 0)
B = build(sp, rng)
D, X, fails, other, ex = compare3(B)
n, els = B.integers()
print('modulus', n, 'elements', els)
print('exact bad signings', len(X['Bad']), '; W', len(X['W']), '; Z', {q: len(v) for q, v in X['Z'].items()},
      '; X_13', len(D['X'][13]), '; |Z°_13|', len(D['Zo'][13]), '; situations', D['notes'], '; failures', fails, other)
assert len(X['Bad']) == 946112 and not fails and not other
print('946112 = 942240 + 3774 + 2 + 76 + 20 is attained')
