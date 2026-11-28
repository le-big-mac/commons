# Referee: chain-like decorations of one prime p with any even class sizes at each level.
# A level with class sizes n_1..n_(p-1) (even) gives a new value with probability g = sum_(u != 0) prod P_(n_x)(u) and lets the
# next level through with probability z = prod P_(n_x)(0).  Supremum of the total over infinite chains: max g/(1-z)
# (a stationary choice is optimal for W = max(g + z W)).
import itertools, math
from fractions import Fraction as Fr
def Pn(n, s):
    return Fr(math.comb(n, (n + s) // 2), 2 ** n) if (n + s) % 2 == 0 and abs(s) <= n else Fr(0)
for p, top in ((3, 16), (5, 10), (7, 6)):
    res = []
    for ns in itertools.combinations_with_replacement(range(2, top + 1, 2), p - 1):
        g = sum(math.prod(Pn(n, u) for n in ns) for u in range(-top, top + 1) if u)
        z = math.prod(Pn(n, 0) for n in ns)
        res.append((g / (1 - z), ns, g, z))
    res.sort(reverse=True)
    kap = Fr(2, 4 ** (p - 1)) / (1 - Fr(1, 2 ** (p - 1)))
    print("p =", p, "even class sizes up to", top, ": best three g/(1-z):", [(str(a), b) for a, b, _, _ in res[:3]], " kappa_p =", kap, " best is the pairs:", res[0][0] == kap)
    # value iteration with the best type at each step, to confirm the stationary optimum
    W = Fr(0)
    for _ in range(60):
        W = max(g + z * W for _, _, g, z in res)
    print("   value iteration, 60 levels:", float(W), " kappa_p:", float(kap))
