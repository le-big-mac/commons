# Referee, second look: the numbers of the statements added after the reports, from the statements.
import itertools
from consts import pure, Q, Li, Lh
from rl import comb_sum as C
six = [(6,4,4,4,4),(8,4,4,4,2),(6,6,4,4,2),(6,6,6,2,2),(8,6,4,2,2),(8,8,2,2,2)]
nu = {(6,4,4,4,4): 8206, (8,4,4,4,2): 7682, (6,6,4,4,2): 7714, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234, (8,8,2,2,2): 6786}
def Lh1(u):
    sevens = [t for t in range(5) if u[t] == 7]
    best = 0
    for asg in itertools.product("hs", repeat=len(sevens)):
        role = dict(zip(sevens, asg)); opts = []
        for t, r in enumerate(u):
            if r == 5: o = [("h", 5, 1), ("h", -5, 1)]
            elif r == 7 and role[t] == "h": o = [("h", 5, 3), ("h", -5, 3)]
            elif r == 7: o = [("s", 7, 1), ("s", -7, 1)]
            elif r % 2 == 0: o = [("e", 0, C(r, 0))]
            else: o = []
            opts.append(o)
        tot = 0
        for ch in itertools.product(*opts):
            if any(c[0] == "h" for c in ch) and sum(c[1] for c in ch) != 0:
                p = 1
                for c in ch: p *= c[2]
                tot += p
        best = max(best, tot)
    return best
III = {}; IIIold = {}; IIIlh = {}
for s in six:
    b1 = b2 = b3 = 0
    for a in range(5):
        for b in range(a + 1, 5):
            u = list(s); u[a] -= 1; u[b] -= 1; u = tuple(sorted(u, reverse=True))
            b1 = max(b1, 128 + 2 * (Li(u) + Lh1(u))); b2 = max(b2, 128 + 2 * (Li(u) + Lh(u))); b3 = max(b3, 2 * (128 + Li(u) + Lh(u)))
    III[s] = b1; IIIlh[s] = b2; IIIold[s] = b3
print("(III+) with Lh1:", [III[s] for s in six], " with Lh:", [IIIlh[s] for s in six], " (III) as returned:", [IIIold[s] for s in six])
print("Lh1:", Lh1((7,5,4,2,2)), Lh1((7,7,2,2,2)), " Lh:", Lh((7,5,4,2,2)), Lh((7,7,2,2,2)))
# (c+): the cases of Lemma S22 / S22+ with x_C: 0 under (6,4,4,4,4), (8,4,4,4,2), (6,6,4,4,2) when P u P' is a class of four; 172 otherwise
M = {}
for s in six:
    best = 0
    for size in sorted(set(x for x in s if x >= 4)):
        a = s.index(size)
        xc = 0 if (size == 4 and s in [(6,4,4,4,4),(8,4,4,4,2),(6,6,4,4,2)]) else 172
        best = max(best, Q(s, a) + 128 + 4 * xc)
    best = max(best, 128 + 688, III[s] + 688)
    M[s] = best
print("(c+):", [M[s] for s in six])
print("Theorem R22 (iii) with them:", [121244 + M[s] + nu[s] for s in six])
print("(vii):", 1792 + 128, 1920 + 688 + 7522, " and ", 1680 + 128, 1808 + 688 + 7134, " pure:", pure((8,4,4,2,2)), pure((8,6,2,2,2)))
print("X146:", 8400 + 170, max(8432 + 96, 8400 + 178, 8400 + 170, 8390 + 136, 8412) - 8432, 121244 + 1154 + 4 * 146 + 8206, 10254 - 4 * 146 - 4356, 10254 - 4 * 146 - 3812)
print("(b+): Z:", 8432 + 0, 8400 + 24, 8400 + 22, 8390 + 32, " list:", 121244 + 1928 + 7714, 121244 + 1088 + 688 + 7714, 121244 + 608 + 688 + 7714)
print("R22-U (b):", 2178 + 688 + 6780, " (c):", [2026 + 688 + x for x in (7522, 7134, 7242, 7144)], " (d):", 121244 + 10236, 121244 + 9646,
      " (e):", 2178 + 688 + 4614, [1932 + 688 + x for x in (7522, 7134, 7242, 7144)], " (f):", 2026 + 688, [10254 - x for x in (7522, 7134, 7242, 7144)], 6780 + 120, 10254 - 688 - 2178, 2178 + 120 + 688 + 6780, 10254 - 688 - 2180, 10254 - 688 - 2048, 10254 - 7128)
