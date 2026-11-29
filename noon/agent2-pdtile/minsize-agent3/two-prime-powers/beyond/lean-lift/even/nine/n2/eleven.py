"""A remark, not a result: the brief's example for eleven elements on Z_1155, counted from the definition by divisor,
with the sums of all signs of the bad signings at each divisor."""
from lib import *
B = [0, 1, 2, 3, 315, 390, 525, 735, 774, 930, 945]; n = 1155; m = len(B); S = signs(m).sum(axis=1)
bd = bad_all(B, n); Bad = union(bd.values(), m)
print('eleven elements', B, 'on Z_%d:' % n, int(Bad.sum()), 'bad signings of', 2 ** m)
for p in (3, 5, 7, 11): print('   class sizes modulo %d:' % p, first_split(B, p, 1)[1])
for d in sorted(bd):
    if bd[d].any(): print('   bad at %d: %d signings, sums of all signs: %s' % (d, int(bd[d].sum()), sorted(set(int(x) for x in S[bd[d]]))))
print('   sum over the divisors:', sum(int(v.sum()) for v in bd.values()), '(equal to the number of bad signings: the events are disjoint)')
