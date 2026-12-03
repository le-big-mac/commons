# Referee sba, second look: (1) the two events of part 0, item 1, by exact counts; (2) an estimate for the lead "P2's weights over the
# group {5, {5,7}}" at the sizes where S1 is open (my own sum, unread; nothing proved).
import sys
sys.argv = [sys.argv[0], "33"]
import ref2
from ref2 import Tmax, T5star, LIST, RHO, c, Fr, S1A
from itertools import product

print()
print("(1) the two events at d = 25")


def rem(coef, phi):
    a = coef[:]
    n = len(phi) - 1
    for i in range(len(a) - 1, n - 1, -1):
        q = a[i]
        if q:
            for j in range(n + 1):
                a[i - n + j] -= q * phi[j]
    return a[:n]


PHI25 = [1 if i % 5 == 0 else 0 for i in range(21)]
PHI5 = [1, 1, 1, 1, 1]


def bad(B, eps, phi):
    co = [0] * 25
    for b, e in zip(B, eps):
        co[b % 25] += e
    return not any(rem(co, phi))


B = [0, 5, 10, 15, 20, 1, 6, 11, 16, 21]
cnt = sum0 = 0
for eps in product((1, -1), repeat=len(B)):
    if bad(B, eps, PHI25) and not bad(B, eps, PHI5):
        cnt += 1
        sum0 += (sum(eps) == 0)
assert (cnt, sum0) == (4, 2)
print("   two cells of five singles on Z_25 (ten elements): signings bad at 25 and not at 5: %d; of them with sum 0: %d" % (cnt, sum0))
B2 = list(range(25)) * 2
eps = (1,) * 50
assert bad(B2, eps, PHI25) and bad(B2, eps, PHI5) and sum(eps) != 0
print("   every residue of Z_25 twice (fifty elements), all signs plus: bad at 25: True; bad at 5: True; sum %d: in the event"
      " 'bad at 25 and not bad at 1', not counted in A_25" % sum(eps))

print("(2) the group {5, {5,7}}: tau*(m) with the two terms replaced by max(T(m;{5,7}), term of 5 + min(T(m;{5,7}), W'_alpha(1)/2))")
P57 = ((5, 1), (7, 1))
BW = Fr(4097, 16777216) / 2
for m in range(26, 41, 2):
    terms = [Tmax(m, p) for p in LIST]
    t5 = T5star(m)
    tst = sum(terms) + RHO - terms[0] + t5
    t57 = terms[LIST.index(P57)]
    grp = max(t57, t5 + min(t57, BW))
    est = tst - t5 - t57 + grp
    print("   m = %d: tau* = %.7f; term of 5 %.7f, of {5,7} %.7f; with the group %.7f (<= 0.0034766: %s); J's 0.0046355"
          % (m, float(tst), float(t5), float(t57), float(est), est <= S1A))
