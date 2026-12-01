"""Role T23, after the second looks: the sums of the first referee's argument in Remark X (the two signings of X_13 lie in
no admissible set F_q of 11, 13, 17, 19).  With v = 1.  An admissible F_q(P; w, e) has the sum q*w + sum of e_p*p over P,
P empty or a pair; it needs e_p on S_p and, for a pair, the two sets disjoint.  ASSERTED: for each prime and each sign w
that the signing allows, the solutions (P, e) of the sum are exactly those that the argument names, and each is excluded
by the sign on S_3 or by the number of elements with the sign -1."""
from itertools import product
SOL = {}
for P in ((), (3, 5), (3, 7), (5, 7)):
    for e in product((1, -1), repeat=len(P)): SOL.setdefault(sum(x * p for x, p in zip(e, P)), []).append((P, e))
assert sorted(SOL) == [-12, -10, -8, -4, -2, 0, 2, 4, 8, 10, 12]
def sols(total, q, w): return SOL.get(total - q * w, [])
# (e1): sum 5; sign +1 on S^13 and on S_3; -1 on the nine single elements of 11 (so w = +1 at 13, w = -1 at 11); nine elements have -1
assert sols(5, 13, 1) == [((3, 5), (-1, -1))]            # needs e_3 = -1, but the sign on S_3 is +1
assert sols(5, 11, -1) == []
assert sols(5, 17, 1) == [((5, 7), (-1, -1))] and 4 + 6 > 9   # needs ten elements with -1; there are nine
assert sols(5, 17, -1) == [] and sols(5, 19, 1) == [] and sols(5, 19, -1) == []
# (e2): sum -1; sign +1 on S^13; -1 on S_3 and on the ten single elements of 11
assert sols(-1, 13, 1) == []
assert sols(-1, 11, -1) == [((3, 7), (1, 1))]            # needs e_3 = +1, but the sign on S_3 is -1
assert all(sols(-1, q, w) == [] for q in (17, 19) for w in (1, -1))
assert 5 not in (23, -23) and -1 not in (23, -23)
assert 906814 + 19066 == 925880
print('the sums of the argument in Remark X: (e1): at 13 only (3,5) with e_3 = e_5 = -1; at 11 none; at 17 only (5,7) with e_5 = e_7 = -1, ten elements against nine; at 19 none.  (e2): at 13 none; at 11 only (3,7) with e_3 = e_7 = +1; at 17, 19 none.  All ASSERTED; also 906814 + 19066 = 925880')
