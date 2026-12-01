# Referee t23a, second look: the multiset of case (D) (S_5 meets S_7 only) with the largest count of my run
# "second.py dp 2 230", found again by replaying the same random sequence; printed with its structures.
import random, sys
from pred23 import compare3, single_structure
from second import fam_dp
rng = random.Random(2*7919 + sum(map(ord, 'dp')))
n = 0
while True:
    try:
        B, kind, par = fam_dp(rng)
    except AssertionError:
        continue
    if any(single_structure(B, p) is None for p in (3, 5, 7)): continue
    n += 1
    if n > 1300: print('not found'); break
    if tuple(sorted(par['meet'])) != ((5, 7),): continue
    D, X, fails, other, ex = compare3(B)
    if len(X['Bad']) == 943668:
        nn, els = B.integers()
        print('multiset number', n, 'of the run; modulus', nn, 'elements', els)
        print('S', D['S'], '; structures', D['info'])
        print('exact bad signings', len(X['Bad']), '; W', len(X['W']), '; Z', {q: len(v) for q, v in X['Z'].items()}, '; failures', fails, other)
        break
