# Referee: for every placement of every heavy list, the exact number of signings outside F_0 with class sums not all
# equal whose three slices at the level i of 5 are equal (the part of S' at 3^(j_0) 5^i), by the formula
# sigma_c(X) - sigma_c(Z) = 2a, sigma_c(Y) - sigma_c(Z) = 2b for all c; and the largest of it plus N24's number.
from math import comb
import placeref as pr
p = pr.p
def s5(kX, kY, kZ):
    tot = 0
    for a in range(-5, 6):
        for b in range(-4, 5):
            if a == 0 and b == 0: continue      # then the three class sums are equal
            dist = {0: 1}
            for x, y, z in zip(kX, kY, kZ):
                nd = {}
                for zc in range(-z, z + 1):
                    w = p(z, zc) * p(x, zc + 2 * a) * p(y, zc + 2 * b)
                    if w:
                        for s, c in dist.items(): nd[s + zc] = nd.get(s + zc, 0) + c * w
                dist = nd
                if not dist: break
            for s, c in dist.items():
                if 3 * s + 10 * a + 10 * b != 0: tot += c
    return tot
best = []
for L, nb in zip(pr.LISTS, pr.N24B):
    top = (-1,)
    for kZ in pr.vecs(6, L):
        rest = tuple(u - v for u, v in zip(L, kZ))
        for kY in pr.vecs(8, rest):
            kX = tuple(u - v for u, v in zip(rest, kY))
            v = s5(kX, kY, kZ)
            if v > top[0]: top = (v, kX, kY, kZ)
    print(L, "largest part of S' at 5^i over the placements:", top[0], 'at', top[1:], " with N24's number:", top[0] + nb)
    best.append((top[0] + nb, L))
print('largest sum:', max(best))
