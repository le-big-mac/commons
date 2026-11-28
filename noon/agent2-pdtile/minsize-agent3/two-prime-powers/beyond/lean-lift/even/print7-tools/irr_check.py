# Check by exact arithmetic in Z[x]/(x^15-1) reduced mod Phi_15 that
# w + w^2 - t - t^2 - t^3 - t^4 = 0 (w of order 3, t of order 5) and that no proper nonempty subsum vanishes.
from itertools import combinations
from fractions import Fraction
N = 15
# Phi_15 = x^8 - x^7 + x^5 - x^4 + x^3 - x + 1
PHI = [1, -1, 0, 1, -1, 1, 0, -1, 1]  # coefficients low to high
def red(v):
    v = v[:]  # list of length N, low to high
    for i in range(N - 1, 7, -1):
        c = v[i]
        if c:
            for j, a in enumerate(PHI):
                v[i - 8 + j] -= c * a
    return v[:8]
terms = [(5, 1), (10, 1), (3, -1), (6, -1), (9, -1), (12, -1)]  # exponent of a primitive 15th root, sign
def val(sub):
    v = [0] * N
    for e, s in sub: v[e] += s
    return red(v)
print("full sum zero:", not any(val(terms)))
bad = 0
for r in range(1, len(terms)):
    for sub in combinations(terms, r):
        if not any(val(sub)): bad += 1
print("proper nonempty subsums that vanish:", bad, "of", 2 ** len(terms) - 2)
print("terms k =", len(terms), "; (p-1)+(q-1) =", 2 + 4, "; k-1 =", len(terms) - 1)
