"""Role R888.  From below: for a heavy B (one full group at level i of 5, list L) and a way k (the three classes of eight in
the five classes), the EXACT number S5(k) of the signings of S' that are bad at 3^(j_0) 5^i (three equal slices at a root
of order 5^i: for every class c the differences sigma_c(X_1) - sigma_c(X_2) = delta and sigma_c(X_1) - sigma_c(X_3) = delta'
do not depend on c; (delta, delta') != (0, 0); the sum of all signs not 0).  A formula, by going through (delta, delta') and
the sum on X_1.  For each list: the largest S5 and where; beside it N24's numbers of the list (five equal sums; T+)."""
from math import comb
from s888 import HEAVY, comps, p
FIVE = [28872, 28728, 26880, 27000, 26880, 25344, 25200, 24024, 22880, 25200, 25088, 23760, 23520]
TPLUS = [0, 0, 864, 0, 0, 1152, 960, 1536, 2048, 0, 0, 1280, 1120]
def S5(k):
    tot = 0
    for d1 in range(-8, 9):
        for d2 in range(-8, 9):
            if d1 == 0 and d2 == 0: continue
            poly = {0: 1}
            for c in range(5):
                g = {}
                for s in range(-k[0][c], k[0][c] + 1, 2):
                    w = p(k[0][c], s) * p(k[1][c], s - d1) * p(k[2][c], s - d2)
                    if w: g[s] = w
                if not g: poly = {}; break
                new = {}
                for a, wa in poly.items():
                    for s, w in g.items(): new[a + s] = new.get(a + s, 0) + wa * w
                poly = new
            for s1, w in poly.items():
                if 3 * s1 != 5 * (d1 + d2): tot += w
    return tot
if __name__ == '__main__':
    print('list | five equal sums (N24) | T+ at most (N24) | largest S5 over the ways k | where (rows X_1, X_2, X_3) | five + T+ + largest S5 | N24 (b) - 2056 + largest S5')
    rows = []
    for (L, nb), five, tp in zip(HEAVY, FIVE, TPLUS):
        best = (-1, None); seen = set()
        for k1 in comps(8, L):
            r1 = tuple(a - b for a, b in zip(L, k1))
            for k2 in comps(8, r1):
                k3 = tuple(a - b for a, b in zip(r1, k2))
                key = tuple(sorted([k1, k2, k3]))
                if key in seen: continue
                seen.add(key); v = S5((k1, k2, k3))
                if v > best[0]: best = (v, (k1, k2, k3))
        rows.append((five + tp + best[0], L))
        print(f'{L} | {five} | {tp} | {best[0]} | {best[1]} | {five + tp + best[0]} | {nb - 2056 + best[0]}', flush=True)
    print('largest "five + T+ + S5":', max(rows))
