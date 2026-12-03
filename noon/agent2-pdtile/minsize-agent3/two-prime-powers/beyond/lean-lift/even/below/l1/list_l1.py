# list_l1.py : the patterns prime to 3 with kappa+ <= 15, listed from the definitions, in the order of kappa+,
# each with (kappa+, need) and the exact term of U(r)/M(r) at a few sizes.
from fractions import Fraction as Fr
from math import comb
from pat_l1 import primes_upto
T = 16
ps = primes_upto(T + 1)
pats = []
def rec(i, chosen):
    if i == len(ps):
        if chosen:
            q = max(p for p, _ in chosen)
            s = max((j - 1) * (p - 1) for p, j in chosen)
            kap = s + q - 1
            kp = kap if len(chosen) == 1 else kap + 1
            need = q + 2 * s if (len(chosen) == 1 or s > 0) else q + 1
            if kp <= 15:
                name = "·".join("%d" % p if j == 1 else "%d^%d" % (p, j) for p, j in chosen)
                pats.append((kp, need, name))
        return
    p = ps[i]
    rec(i + 1, chosen)
    j = 1
    while j * (p - 1) <= T:
        rec(i + 1, chosen + [(p, j)])
        j += 1
rec(0, [])
pats.sort()
def c(i):
    return Fr(comb(i, i // 2), 2 ** i) if i >= 1 else Fr(1, 2)
byk = {}
for kp, need, name in pats:
    byk.setdefault(kp, []).append("%s (need %d)" % (name, need))
for kp in sorted(byk):
    terms = []
    for r in (2 * kp - 3, 2 * kp - 1, 2 * kp + 1, 201, 2001):
        terms.append("r=%d: %.6f" % (r, float(Fr(2, 2 ** kp) * c(r - 2 * kp + 2) / c(r))))
    print("kappa+ = %2d: %d: %s | 2^(1-k) = %.6f | term of one pattern: %s" % (kp, len(byk[kp]), ", ".join(byk[kp]), float(Fr(2, 2 ** kp)), "; ".join(terms)))
