# Referee 2: Lemma (patterns)(c),(d) by direct enumeration of the odd numbers t (no use of a(u)):
# the sums of 2^(-mu(t)) and of (mu(t)+5)/2^(mu(t)+1) over the odd t>1 with mu(t) <= 2U, for U <= 5,
# against the paper's W_U (printed) and V_U (formula), and the layer sizes against a(u)-a(u-1).
from fractions import Fraction as Fr
from math import isqrt

N = 500_000          # the largest odd t with mu(t) <= 10 is 3^5 5^2 7 11 = 467775
spf = list(range(N + 1))
for i in range(2, isqrt(N) + 1):
    if spf[i] == i:
        for j in range(i * i, N + 1, i):
            if spf[j] == j:
                spf[j] = i
def mu(t):
    best = 0
    while t > 1:
        p = spf[t]
        v = 0
        while t % p == 0:
            t //= p
            v += 1
        best = max(best, (p - 1) * v)
    return best

layer = {}
for t in range(3, N + 1, 2):
    m = mu(t)
    if m <= 10:
        layer.setdefault(m, []).append(t)
print("layers found (mu: how many odd t>1):", {m: len(v) for m, v in sorted(layer.items())})
print("paper's a(u)-a(u-1), u=1..5, from its table 1,2,6,16,30,72:", [2 - 1, 6 - 2, 16 - 6, 30 - 16, 72 - 30])
print("largest t in each layer:", {m: max(v) for m, v in sorted(layer.items())})
paperW = [Fr(0), Fr(1, 4), Fr(1, 2), Fr(21, 32), Fr(91, 128), Fr(385, 512)]
aa = [1, 2, 6, 16, 30, 72]
for U in range(0, 6):
    w = sum(Fr(len(layer.get(2 * u, [])), 2 ** (2 * u)) for u in range(1, U + 1))
    v = sum(Fr(len(layer.get(2 * u, [])) * (2 * u + 5), 2 ** (2 * u + 1)) for u in range(1, U + 1))
    vform = sum(Fr((aa[u] - aa[u - 1]) * (2 * u + 5), 2 * 4 ** u) for u in range(1, U + 1))
    print("U=%d: direct sum of 2^-mu = %s (paper W_U = %s: %s); direct weighted sum = %s (V_U by the paper's formula = %s: %s)"
          % (U, w, paperW[U], w == paperW[U], v, vform, v == vform))
# the six smallest odd t>1 by mu, as a reader's check of the first layers
print("mu=2:", layer[2], " mu=4:", layer[4], " mu=6:", layer[6])
