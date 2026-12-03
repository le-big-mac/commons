# Designed multisets on Z_15 (classes modulo 3 = the three classes of the first split; inside each class a structure
# modulo 5), so that signings of II outside "equal sums" exist; exact counts over all signings against the pieces of the
# rules as rulesrun9.py has them (odd rules and rule D included).  A sum of roots of unity vanishes below 1e-7.
import sys
import numpy as np
sys.argv = ['rulesrun9.py', '30', 'nu:0.0116:text+D']
exec(open('rulesrun9.py').read().split('print(f"MODE')[0])
res = lambda i, t: (10 * i + 6 * t) % 15            # i modulo 3, t modulo 5
def build(spec):   # spec: for each class i a list of five multiplicities (t = 0..4)
    return [[res(i, t) for t in range(5) for _ in range(spec[i][t])] for i in range(3)]
designs = {
  "(10,10,2) even": [[2, 2, 2, 2, 2], [2, 0, 0, 0, 0], [2, 2, 2, 2, 2]],
  "(9,10,2) one odd class": [[1, 2, 2, 2, 2], [2, 0, 0, 0, 0], [2, 2, 2, 2, 2]],
  "(9,8,2) one odd class": [[1, 2, 2, 2, 2], [2, 0, 0, 0, 0], [0, 2, 2, 2, 2]],
  "(9,9,1) three odd classes": [[1, 2, 2, 2, 2], [1, 0, 0, 0, 0], [1, 2, 2, 2, 2]],
  "(9,9,3) three odd classes": [[1, 2, 2, 2, 2], [3, 0, 0, 0, 0], [1, 2, 2, 2, 2]],
  "(11,5,5) three odd classes": [[3, 2, 2, 2, 2], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1]],
  "(8,6,5) one odd class": [[0, 2, 2, 2, 2], [2, 1, 1, 1, 1], [1, 1, 1, 1, 1]],
  "(8,8,4) even": [[0, 2, 2, 2, 2], [0, 2, 2, 2, 2], [4, 0, 0, 0, 0]],
}
fails = 0
for name, spec in designs.items():
    parts = build(spec); B = sum(parts, []); m = len(B); arrB = np.array(B)
    idx = []; k = 0
    for p_ in parts: idx.append(np.arange(k, k + len(p_))); k += len(p_)
    order = sorted(range(3), key=lambda i: -len(parts[i])); sizes = [len(parts[i]) for i in order]
    x, y, z = sizes
    cnt = dict(II=0, II_not_eq=0, II_dif=0, eq=0, N=0, bad=0, bad_not3=0)
    CH = 1 << 18
    for start in range(0, 1 << m, CH):
        S = (((np.arange(start, min(start + CH, 1 << m))[:, None] >> np.arange(m)) & 1) * 2 - 1).astype(np.int8)
        Sf = S.astype(np.float64)
        hit = {d: np.abs(Sf @ np.exp(2j * np.pi * arrB / d)) < 1e-7 for d in (1, 3, 5, 15)}
        s = [S[:, idx[i]].sum(axis=1) for i in order]; tot = S.sum(axis=1)
        II = hit[3] | hit[15]; N = hit[1] | hit[5]
        eq = (s[0] == s[1]) & (s[1] == s[2]); dif = (s[0] != s[1]) & (s[1] != s[2]) & (s[0] != s[2])
        cnt["II"] += int(II.sum()); cnt["II_not_eq"] += int((II & ~eq).sum()); cnt["II_dif"] += int((II & dif).sum())
        cnt["eq"] += int(eq.sum()); cnt["N"] += int(N.sum()); cnt["bad"] += int((II | N).sum())
        cnt["bad_not3"] += int(((II | N) & (np.abs(tot) != 3)).sum())
    par = [t % 2 for t in sizes]; lines = []
    def chk(what, actual, bound):
        global fails
        ok = actual <= bound; fails += (not ok)
        lines.append(f"    {what}: {actual} against {bound}{'' if ok else '  FAIL'}")
    if par[0] == par[1] == par[2]:
        chk("II outside equal sums, against S' with rule D", cnt["II_not_eq"], S_prime(x, y, z))
        chk("II with three different sums, against rule D alone", cnt["II_dif"], min(NP[x + y] * 2 ** z, NP[x + z] * 2 ** y, NP[y + z] * 2 ** x))
        if m % 2: chk("equal sums (all in II), against the formula (equality expected)", cnt["eq"], E_sum(x, y, z))
    else:
        o = [i for i in range(3) if par[i] != par[(i + 1) % 3] and par[i] != par[(i + 2) % 3]][0]
        r_ = [i for i in range(3) if i != o]
        chk("II, against (R6), (R6'') with the class of the other parity as X", cnt["II"], R6(sizes[o], sizes[r_[0]], sizes[r_[1]]))
    if z == 1: chk("II, against (R5)", cnt["II"], NU[x + 1] * NU[y + 1] // 2)
    if m % 2:
        chk("N, against NU(m)", cnt["N"], NU[m]); chk("all bad, against b(m)", cnt["bad"], b[m])
        row = [t for t in rows_odd(m) if t[0] == tuple(sizes)][0]
        chk("all bad, against the row of the odd rules", cnt["bad"], NU[m] + row[1] + row[2])
        chk("bad with a sum other than ±3, against the row's os", cnt["bad_not3"], NU[m] + row[3] + row[2])
    print(f"{name}: m = {m}, sizes {sizes}; II {cnt['II']}, of them outside equal sums {cnt['II_not_eq']}, with three different sums {cnt['II_dif']}")
    for l in lines: print(l)
print("failures:", fails)
