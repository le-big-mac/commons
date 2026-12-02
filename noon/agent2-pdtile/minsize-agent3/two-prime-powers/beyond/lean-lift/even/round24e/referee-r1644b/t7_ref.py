# Referee: the count behind Remark T7, for every list of seven even sizes of B at a level of 7 and every way to lay Y and Z
# on the seven classes: W = number of pairs (eta, eps|Z) with: eta has seven equal sums 2u (u = +-1) on A = B minus Z,
# |Y n g| + |Z n g| even for every class g, rho_g = sigma_eps(Y n g) = sigma(Z n g), the rho_g not all 0 (Lemma E7 (iv), (v), (vi)).
# |R| <= W when the signings of R have eta of the kind 7 (A one full group at the level of B). The same from the side of A'.
import itertools
from math import comb
def C(n, k2):
    if k2 % 2: return 0
    k = k2 // 2
    return comb(n, k) if 0 <= k <= n else 0
def W(L, y, z):
    # eta on A n g: C-part (c elements, sum p) and Y-part (y elements, eta-sum q), p + q = 2u; rho = -q; weight C(z, (z+rho)/2)
    tot = 0
    for u in (1, -1):
        allp = 1; zerop = 1
        for g in range(7):
            c = L[g] - y[g] - z[g]
            if c < 0: return None
            if (y[g] + z[g]) % 2: return 0
            if (L[g] - z[g]) % 2 or L[g] - z[g] < 2: return 0
            sall = 0; szero = 0
            for q in range(-y[g], y[g]+1):
                ways = C(y[g], y[g]+q) * C(c, c + 2*u - q)
                if ways == 0: continue
                rho = -q
                w = C(z[g], z[g]+rho)
                sall += ways * w
                if rho == 0: szero += ways * w
            allp *= sall; zerop *= szero
        tot += allp - zerop
    return tot
comps = [c for c in itertools.product(range(5), repeat=7) if sum(c) == 4]
LISTS7 = [(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2)]
A7 = {(4,4,4,4,4,2,2): 2048, (6,4,4,4,2,2,2): 1920, (6,6,4,2,2,2,2): 1800, (8,4,4,2,2,2,2): 1792, (8,6,2,2,2,2,2): 1680, (10,4,2,2,2,2,2): 1680, (12,2,2,2,2,2,2): 1584}
for L in LISTS7:
    best = (-1, None); bestA = (-1, None); byz = {}
    for z in comps:
        for y in comps:
            if any(y[g] + z[g] > L[g] for g in range(7)): continue
            w1 = W(L, y, z); w2 = W(L, z, y)      # from the side of A (Z laid off) and of A' (Y laid off)
            m = min(w1, w2)
            if m > best[0]: best = (m, (y, z, w1, w2))
            if w1 > bestA[0]: bestA = (w1, (y, z))
            zk = tuple(sorted((v for v in z if v), reverse=True))
            byz[zk] = max(byz.get(zk, 0), w1)
    # the number of eta with seven equal sums +-2 on the list of B
    print(L, '|A_7| =', A7[L], '| largest W from the side of A:', bestA, '| largest min(W, W\'):', best, '| largest W by the way Z is laid:', byz)
