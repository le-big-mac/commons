# Hand-built cases with cells that are NOT constant (case (beta) of Lemma J (ii)), structural and definitional.
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p2/copyB')
from fractions import Fraction
import jeng, engB
def Z(p, q): return [[0] * q for _ in range(p)]
def T(n): return tuple(tuple(r) for r in n)
def row0class(c, p, a, q, b):
    """the row of the cell c that lies in the class of 0 modulo p (for a = 1)"""
    d0 = p ** (a - 1) * q ** (b - 1)
    for i in range(p):
        y = next(y for y in range(p * q) if y % p == i and y % q == 0)
        if (c + d0 * y) % p == 0: return i
def show(name, cells, p, a, q, b, definitional=True):
    P, k, ac, ns, r = jeng.evaluate(cells, p, a, q, b)
    D, d = jeng.decoration(cells, p, a, q, b)
    w, w2 = jeng.bound(p, q, k, ac)
    line = f"{name}: d={d} (p^a,q^b)=({p}^{a},{q}^{b}) r={r} k={k} allconst={ac} NS={ns} P(N+)={P}"
    if ns:
        line += f" bound={w} ratio={float(P / w):.5f}" + (f" ratio'={float(P / w2):.5f}" if w2 else "")
        line += " FAIL" if P > w or (w2 and P > w2) else ""
    if definitional:
        res = engB.analyse(D, d); Nd = res['N'][d]
        assert engB.NS(D, d, p, a) == ns, "NS differs"
        line += f" | definitional P(N_d)={Nd}" + (" EQUAL" if Nd == P else (" below" if Nd < P else " ABOVE: ENGINE ERROR"))
        if ns and (Nd > w or (w2 and Nd > w2)): line += " REFUTATION"
    print(line, flush=True); print("   D =", D, flush=True)
p, a, q, b = 5, 1, 7, 2
# zero cell: ten singles (row 0 without the place 0, column 0 without it)
n0 = Z(5, 7)
for x in range(1, 7): n0[0][x] = 1
for i in range(1, 5): n0[i][0] = 1
# cell 1: ten singles, its row of six in the class of 0 modulo 5
ir = row0class(1, p, a, q, b)
n1 = Z(5, 7)
for x in range(1, 7): n1[ir][x] = 1
for i in range(5):
    if i != ir: n1[i][0] = 1
show("C1 Z_245 two cells of ten singles (not constant)", {0: T(n0), 1: T(n1)}, p, a, q, b)
# with a third cell: one pair
n2 = Z(5, 7); n2[0][0] = 2
show("C2 C1 and a cell with one pair", {0: T(n0), 1: T(n1), 2: T(n2)}, p, a, q, b, definitional=False)
# zero cell: six singles in row 0, pairs in column 0; cell 1: a row of seven singles in the class of 0
m0 = Z(5, 7)
for x in range(1, 7): m0[0][x] = 1
for i in range(1, 5): m0[i][0] = 2
m1 = Z(5, 7)
for x in range(7): m1[ir][x] = 1
show("C3 Z_245 row of singles + column of pairs; a row of seven singles", {0: T(m0), 1: T(m1)}, p, a, q, b)
# the same with the primes exchanged: p = 7, q = 5 on Z_175 = 7 * 25
p, a, q, b = 7, 1, 5, 2
n0 = Z(7, 5)
for x in range(1, 5): n0[0][x] = 1
for i in range(1, 7): n0[i][0] = 1
ir = row0class(1, p, a, q, b)
n1 = Z(7, 5)
for x in range(1, 5): n1[ir][x] = 1
for i in range(7):
    if i != ir: n1[i][0] = 1
show("C4 Z_175 (p = 7, q = 5) two cells of ten singles", {0: T(n0), 1: T(n1)}, p, a, q, b)
# p = 5, q = 11 on Z_605 = 5 * 121: two cells of fourteen singles
p, a, q, b = 5, 1, 11, 2
n0 = Z(5, 11)
for x in range(1, 11): n0[0][x] = 1
for i in range(1, 5): n0[i][0] = 1
ir = row0class(1, p, a, q, b)
n1 = Z(5, 11)
for x in range(1, 11): n1[ir][x] = 1
for i in range(5):
    if i != ir: n1[i][0] = 1
show("C5 Z_605 (p = 5, q = 11) two cells of fourteen singles", {0: T(n0), 1: T(n1)}, p, a, q, b, definitional=False)
# one cell on Z_55 and Z_77
for (p, q) in ((5, 11), (11, 5), (7, 11)):
    n = Z(p, q)
    for x in range(1, q): n[1][x] = 2
    for j in range(2, p): n[j][0] = 2
    show(f"A6 one cell ({p},{q}): row of pairs + pairs in column 0", {0: T(n)}, p, 1, q, 1, definitional=False)
