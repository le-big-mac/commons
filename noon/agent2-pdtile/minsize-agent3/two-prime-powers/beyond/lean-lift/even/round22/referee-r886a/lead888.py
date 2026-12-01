# Referee's own: the same count with other class sizes (a lead, not a statement of the text):
# three classes of eight (a first split (8,8,8) of twenty-four elements), and the arithmetic of the row by modulus.
import itertools
import numpy as np


def configs(Zt, ob, zb, L):
    out = [([0] * L, [Zt] * L)]
    for m in range(L):
        k = L - m
        for o in itertools.product(range(ob + 1), repeat=k):
            if sum(o) <= ob:
                out.append(([0] * m + list(o), [Zt] * m + [zb] * k))
    return out


def best(par, L):
    cf = [configs(*p, L) for p in par]
    o = [np.array([c[0] for c in x]) for x in cf]
    z = [np.array([c[1] for c in x]) for x in cf]
    bst = 0
    for i in range(len(cf[2])):
        M = ((o[0] + z[0]) * (o[2][i] + z[2][i])) @ (o[1] + z[1]).T - (z[0] * z[2][i]) @ z[1].T
        bst = max(bst, int(M.max()))
    return bst, len(cf[0]) * len(cf[1]) * len(cf[2])


for L in (1, 2, 3, 4):
    print("three classes of eight (70, 8, 24), all distributions on %d levels:" % L, best([(70, 8, 24)] * 3, L))
print("8*70*70 + 8*24*70 + 8*24*24 =", 8 * 70 * 70 + 8 * 24 * 70 + 8 * 24 * 24)
print("the Rules' (R2) for (8,8,8): 78^3 - 70^3 =", 78 ** 3 - 70 ** 3)
# the row (8,8,6) by modulus, with the text's other pieces (E, Lemma S886 (f), N22's 8206)
E, S, N = 103616, 2690, 8206
for iii in (16192, 15040, 11200):
    print("row with |III minus F_0| <= %d: %d outside F_0, %d in all" % (iii, E + iii + S + N, 705432 + E + iii + S + N))
print("without both remarks (V3: 4118 for S'), two exponents:", E + 15040 + 4118 + N, " room:", 131498 - (E + 15040 + 4118 + N))
print("without both remarks, three exponents:", E + 16192 + 4118 + N, " over by:", (E + 16192 + 4118 + N) - 131498)
print("without both remarks, |III| <= 16096:", E + 16096 + 4118 + N, " over by:", (E + 16096 + 4118 + N) - 131498)
print("(R2):", 78 * 78 * 22 - 70 * 70 * 20, " plan's line:", 752 * 22 + 2 * 4900)
print("the text's lower end 128524 against 125712:", 128524 - (E + 11200 + S + N))
