# Validation of jeng.py against the definitional engine of copy B (all signings, reduction modulo Phi_d),
# and the hand-built candidates.
import sys, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p2/copyB')
from fractions import Fraction
import jeng, engB
def Z(p, q): return [[0] * q for _ in range(p)]
def T(n): return tuple(tuple(r) for r in n)
assert jeng.W_alpha(5, 7, 1) == Fraction(1, 2048) and jeng.W_alpha57(1) == Fraction(4097, 16777216)
assert jeng.W_alpha57(2) == Fraction(442449, 2147483648) and jeng.W_alpha57(3) == Fraction(294957, 2147483648)
assert jeng.W_alpha(5, 7, 2) == Fraction(3, 4) * Fraction(9, 8) * jeng.W_alpha(5, 7, 1)
def show(name, cells, p, a, q, b, definitional=True):
    P, k, ac, ns, r = jeng.evaluate(cells, p, a, q, b)
    D, d = jeng.decoration({c: n for c, n in cells.items()}, p, a, q, b)
    w, w2 = jeng.bound(p, q, k, ac)
    line = f"{name}: d={d} (p^a,q^b)=({p}^{a},{q}^{b}) r={r} k={k} allconst={ac} NS={ns} P(N+)={P}"
    if ns:
        line += f" bound={w} ratio={float(P / w):.5f}" + (f" ratio'={float(P / w2):.5f}" if w2 else "")
        line += " FAIL" if P > w or (w2 and P > w2) else ""
    if definitional:
        res = engB.analyse(D, d)
        Nd = res['N'][d]
        assert engB.NS(D, d, p, a) == ns, "NS differs"
        line += f" | definitional P(N_d)={Nd}" + (" EQUAL" if Nd == P else (" below" if Nd < P else " ABOVE: ENGINE ERROR"))
        if ns and (Nd > w or (w2 and Nd > w2)): line += " REFUTATION"
    print(line, flush=True); print("   D =", D, flush=True)
    return P
# hand-built, one cell on Z_35, (p, q) = (5, 7)
n = Z(5, 7)
for x in range(1, 7): n[1][x] = 2
for j in (2, 3, 4): n[j][0] = 2
show("A1 row of pairs + three pairs in column 0", {0: T(n)}, 5, 1, 7, 1)
n = Z(5, 7)
for x in range(1, 7): n[0][x] = 2
for j in (1, 2, 3, 4): n[j][0] = 2
show("A2 product of chains (20)", {0: T(n)}, 5, 1, 7, 1)
n = Z(5, 7)
for x in range(1, 7): n[1][x] = 4
for j in (2, 3, 4): n[j][0] = 4
show("A3 as A1 with fours (36 elements)", {0: T(n)}, 5, 1, 7, 1, definitional=False)
n = Z(5, 7)
for x in range(1, 7): n[1][x] = 2
for j in (1, 2, 3, 4): n[j][0] = 1
show("A4 odd rows: row of pairs + column of singles (NS must fail)", {0: T(n)}, 5, 1, 7, 1)
# the same with the roles of the primes exchanged (p, q) = (7, 5)
n = Z(7, 5)
for x in range(1, 5): n[1][x] = 2
for j in range(2, 7): n[j][0] = 2
show("A5 (7,5): row of pairs + five pairs in column 0", {0: T(n)}, 7, 1, 5, 1)
# two cells on Z_175 = 5^2*7: zero cell with odd rows (A4) and a column of five singles in another block
n0 = Z(5, 7)
for x in range(1, 7): n0[1][x] = 2
for j in (1, 2, 3, 4): n0[j][0] = 1
n1 = Z(5, 7)
for i in range(5): n1[i][0] = 1
show("B1 Z_175 two cells: A4 + column of singles", {0: T(n0), 1: T(n1)}, 5, 2, 7, 1)
show("B2 Z_245 two cells: A4 + column of singles", {0: T(n0), 1: T(n1)}, 5, 1, 7, 2)
# cell c* != 0 doing both, zero cell a column of four singles
n1 = Z(5, 7)
for x in range(1, 7): n1[1][x] = 2
for i in range(5): n1[i][0] = 1
n0 = Z(5, 7)
for j in (1, 2, 3, 4): n0[j][0] = 1
show("B3 Z_245 two cells: other cell does both, zero cell four singles", {0: T(n0), 1: T(n1)}, 5, 1, 7, 2)
show("B4 Z_175 the same", {0: T(n0), 1: T(n1)}, 5, 2, 7, 1)
# zero cell: six pairs in row 0 (f not constant, g constant); another cell: two columns of singles
n0 = Z(5, 7)
for x in range(1, 7): n0[0][x] = 2
n1 = Z(5, 7)
for i in range(5): n1[i][0] = 1; n1[i][1] = 1
show("B5 Z_245: chain of 7 in the zero cell + two columns of singles", {0: T(n0), 1: T(n1)}, 5, 1, 7, 2)
n1 = Z(5, 7)
for i in range(5): n1[i][0] = 1
show("B6 Z_245 three cells: chain of 7 + two cells with a column of singles", {0: T(n0), 1: T(n1), 2: T(n1)}, 5, 1, 7, 2)
show("B7 Z_175 three cells: the same", {0: T(n0), 1: T(n1), 2: T(n1)}, 5, 2, 7, 1)
# random validation: small decorations, structural N+ against definitional N_d
rnd = random.Random(1)
stats = {}
for trial in range(int(sys.argv[1]) if len(sys.argv) > 1 else 60):
    p, a, q, b = rnd.choice([(5, 1, 7, 1), (7, 1, 5, 1), (5, 2, 7, 1), (5, 1, 7, 2), (7, 1, 5, 2), (7, 2, 5, 1), (5, 1, 11, 1)])
    d0 = p ** (a - 1) * q ** (b - 1)
    cells = {}
    ncell = rnd.choice([1, 2, 3]) if d0 > 1 else 1
    for c in [0] + rnd.sample(range(1, d0), min(ncell - 1, d0 - 1)) if d0 > 1 else [0]:
        n = Z(p, q)
        kind = rnd.choice(['row', 'col', 'rowcol', 'sparse'])
        if kind in ('row', 'rowcol'):
            i = rnd.randrange(p); m = rnd.choice([1, 2])
            for x in range(q): n[i][x] = m
        if kind in ('col', 'rowcol'):
            x = rnd.randrange(q); m = rnd.choice([1, 2])
            for i in range(p): n[i][x] = max(n[i][x], m) if kind == 'col' else m
        if kind == 'sparse':
            for _ in range(rnd.randrange(1, 4)): n[rnd.randrange(p)][rnd.randrange(q)] += rnd.choice([1, 2])
        if rnd.random() < 0.5: n[rnd.randrange(p)][rnd.randrange(q)] = rnd.choice([0, 0, 1, 2])
        cells[c] = T(n)
    P, k, ac, ns, r = jeng.evaluate(cells, p, a, q, b)
    D, d = jeng.decoration(cells, p, a, q, b)
    states = 1
    for e in set(D): states *= D.count(e) + 1
    if states > 3_000_000: continue
    res = engB.analyse(D, d); Nd = res['N'][d]
    key = ('k=1' if k == 1 else 'k>=2', 'NS' if ns else 'not NS', 'N+>0' if P > 0 else 'N+=0', 'equal' if Nd == P else ('below' if Nd < P else 'ABOVE'))
    stats[key] = stats.get(key, 0) + 1
    if Nd > P: print("ENGINE ERROR", (p, a, q, b), D, P, Nd)
    if ns:
        w, w2 = jeng.bound(p, q, k, ac)
        if Nd > w or (w2 and Nd > w2) or P > w or (w2 and P > w2): print("FAIL", (p, a, q, b), D, P, Nd, w, w2)
for key in sorted(stats): print(key, stats[key])
