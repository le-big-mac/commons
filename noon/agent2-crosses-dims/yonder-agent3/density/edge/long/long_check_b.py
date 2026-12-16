"""agent3, 15 Dec 2026.  HOME ONLY (so far).  The check, in whole numbers and from the file alone, of a file of
numbers for LONG WINDOWS (4 x 4 x 3 cells) that repeat beyond D steps from the walls of a box.

The file: {"D": D, "K": K, "U": [[a, [w0, w1, w2], j, [930 whole numbers]], ...]}.
 a: the way the long window lies (its short side along the axis a).  w: its class, for each axis the distance of its
 corner from the near wall, 0..D, or D + 1 (written I: further in).  j: which of its four blocks of 3 x 3 x 3 cells
 (the block's corner inside the window is 0 or 1 along each of the two long axes; j = 2 * (that along the lower
 long axis) + (that along the higher)).  The 930 numbers belong to the 930 arrangements of a block, sorted as whole
 numbers with the bit 9x + 3y + z for the cell (x, y, z).  A (a, w, j) that the file leaves out has the numbers 0.

What is reckoned (all in Python's whole numbers, which do not overflow):
 (M) for a class w with w_i = I the numbers are the same when the window is mirrored along the axis i;
 (T) for every way a and class w the largest value T(a, w), over the 90,372 arrangements F of a long window, of the
     sum over its four blocks of the number of (a, w, j, the part of F in the block j);
 (T0) for every type t of block (for each axis the distance of its corner from the near wall, 0..D + 1, or D + 2,
     written C: deeper) the largest value T0(t), over the 930 arrangements P, of
        K * (the charge of P)  -  the sum of the numbers (a, w, j, P) of the long windows that hold the block as their j-th,
     a centre's charge being 1/(the number of blocks that hold its cell: along an axis 1, 2, 3 for a cell 0, 1, 2 or
     more steps from the wall); the windows that hold a block of type t: every way a and every j whose corner o has,
     for each axis i, t_i - o_i >= 0; the window's class along i is t_i - o_i if that is D or less, else I.
Then, by the lemma (K |C| = the blocks' charges <= the windows' numbers + the blocks' rests, window by window and
block by block, the far sides being mirror images), every arrangement C of a box with sides N_0, N_1, N_2, each
2D + 6 or more, has
   K |C|  <=  sum over (a, w) of T(a, w) * prod_i (2 if w_i <= D else N_i - e_i(a) - 2D - 1)
            + sum over t of T0(t) * prod_i (2 if t_i <= D + 1 else N_i - 2D - 6),
e_i(a) being 3 for i = a and 4 otherwise.  The program prints that polynomial with exact coefficients.
Second form (long_check_b.py): the same reckoning; with a second argument the coefficients, the T and the T0 are also
written to a file (for the test on single boxes).
usage: long_check_b.py FILE.json [POLY.json]"""
import sys, json, itertools
from fractions import Fraction
import numpy as np
d = json.load(open(sys.argv[1])); D, K = d['D'], d['K']; I, C = D + 1, D + 2
assert isinstance(D, int) and D >= 1 and isinstance(K, int) and K >= 1 and K % 216 == 0, 'D must be a whole number, 1 or more; K a whole number, 1 or more, that 216 divides'
def arrangements(cells):          # all sets of cells pairwise three or more steps apart, as whole numbers (bit = the cell's rank), sorted
    n = len(cells); clash = [sum(1 << j for j in range(i) if sum(abs(x - y) for x, y in zip(cells[i], cells[j])) <= 2) for i in range(n)]
    out = []; stack = [(0, 0)]
    while stack:
        i, m = stack.pop()
        if i == n: out.append(m); continue
        stack.append((i + 1, m))
        if not (m & clash[i]): stack.append((i + 1, m | (1 << i)))
    return sorted(out)
cube = sorted(itertools.product(range(3), repeat=3)); rank = {c: 9 * c[0] + 3 * c[1] + c[2] for c in cube}; assert [rank[c] for c in cube] == list(range(27))
PA = arrangements(cube); assert len(PA) == 930; Pidx = {m: k for k, m in enumerate(PA)}; Pcells = [[c for c in cube if (m >> rank[c]) & 1] for m in PA]
ext = lambda a: tuple(3 if i == a else 4 for i in range(3))
def corner(a, j):          # the corner of the j-th block inside a window lying the way a
    lo, hi = [i for i in range(3) if i != a]; o = [0, 0, 0]; o[lo] = j // 2; o[hi] = j % 2; return tuple(o)
wcells = {a: sorted(itertools.product(*[range(e) for e in ext(a)])) for a in range(3)}
FA = {a: np.array(arrangements(wcells[a]), dtype=np.uint64) for a in range(3)}; assert all(len(FA[a]) == 90372 for a in range(3))
part = {}          # (a, j) -> for each arrangement of the long window, the place among the 930 of its part in the block j
Parr = np.array(PA, dtype=np.uint64)
for a in range(3):
    for j in range(4):
        o = corner(a, j); s = np.zeros(len(FA[a]), dtype=np.uint64)
        for k, c in enumerate(wcells[a]):
            q = tuple(c[i] - o[i] for i in range(3))
            if all(0 <= v <= 2 for v in q): s |= ((FA[a] >> np.uint64(k)) & np.uint64(1)) << np.uint64(rank[q])
        pos = np.searchsorted(Parr, s); assert np.all(Parr[pos] == s); part[(a, j)] = pos
U = {}
for a, w, j, nums in d['U']:
    key = (a, tuple(w), j); assert a in (0, 1, 2) and len(w) == 3 and all(isinstance(v, int) and 0 <= v <= I for v in w) and j in (0, 1, 2, 3) and len(nums) == 930 and all(isinstance(v, int) for v in nums) and key not in U; U[key] = nums
zero = [0] * 930; num = lambda a, w, j: U.get((a, w, j), zero)
classes = list(itertools.product(range(D + 2), repeat=3))
# (M)
def mirrorP(i): return [Pidx[sum(1 << rank[tuple((2 - c[t]) if t == i else c[t] for t in range(3))] for c in f)] for f in Pcells]
MP = {i: mirrorP(i) for i in range(3)}; bad = 0
for a in range(3):
    for w in classes:
        for i in range(3):
            if w[i] != I: continue
            for j in range(4):
                o = list(corner(a, j)); o[i] = ext(a)[i] - 3 - o[i]; lo, hi = [t for t in range(3) if t != a]; j2 = 2 * o[lo] + o[hi]
                x, y = num(a, w, j), num(a, w, j2)
                if any(x[P] != y[MP[i][P]] for P in range(930)): bad += 1
print('%s: D = %d, K = %d (%d digits); %d lists of numbers; classes that are inside along an axis and not their own mirror image there: %d' % (sys.argv[1].split('/')[-1], D, K, len(str(K)), len(U), bad)); assert bad == 0, 'the numbers of a class with I along an axis must be the same when mirrored along it'
# (T)
T = {}
for a in range(3):
    for w in classes:
        if not any((a, w, j) in U for j in range(4)): T[(a, w)] = 0; continue
        tot = None
        for j in range(4):
            v = np.array(num(a, w, j), dtype=object)[part[(a, j)]]; tot = v if tot is None else tot + v
        T[(a, w)] = int(tot.max())
# (T0)
types = list(itertools.product(range(D + 3), repeat=3)); hb = lambda t, x: 3 if t == C else min(t + x, 2) + 1; T0 = {}
for t in types:
    rest = [sum(K // (hb(t[0], c[0]) * hb(t[1], c[1]) * hb(t[2], c[2])) for c in f) for f in Pcells]
    for a in range(3):
        for j in range(4):
            o = corner(a, j)
            if any(t[i] - o[i] < 0 for i in range(3)): continue
            w = tuple((t[i] - o[i]) if t[i] - o[i] <= D else I for i in range(3)); x = num(a, w, j)
            for P in range(930): rest[P] -= x[P]
    T0[t] = max(rest)
# the polynomial: coefficients of the products of the sides
coef = {}
def add(value, factors):          # factors: for each axis either a whole number or (1, c) meaning N_i + c
    terms = {(): Fraction(value, K)}
    for i, f in enumerate(factors):
        new = {}
        for key, v in terms.items():
            if isinstance(f, tuple):
                new[key + (i,)] = new.get(key + (i,), 0) + v; new[key] = new.get(key, 0) + v * f[1]
            else: new[key] = new.get(key, 0) + v * f
        terms = new
    for key, v in terms.items(): coef[key] = coef.get(key, 0) + v
for (a, w), v in T.items(): add(v, [2 if w[i] <= D else (1, -ext(a)[i] - 2 * D - 1) for i in range(3)])
for t, v in T0.items(): add(v, [2 if t[i] <= D + 1 else (1, -2 * D - 6) for i in range(3)])
names = {(0, 1, 2): 'N0 N1 N2', (0, 1): 'N0 N1', (0, 2): 'N0 N2', (1, 2): 'N1 N2', (0,): 'N0', (1,): 'N1', (2,): 'N2', (): '1'}
print('every arrangement of a box with sides N0, N1, N2, each %d or more, has at most the following number of centres:' % (2 * D + 6))
for key in ((0, 1, 2), (0, 1), (0, 2), (1, 2), (0,), (1,), (2,), ()):
    c = coef.get(key, Fraction(0)); print('   %-9s %s  (= %.9f)' % (names[key], c if len(str(c)) < 60 else '(a fraction of %d digits)' % len(str(c)), float(c)))
clean = coef.get((0, 1, 2), 0) == Fraction(1, 7) and all(coef.get(k, 0) == 0 for k in ((0, 1), (0, 2), (1, 2), (0,), (1,), (2,)))
if clean: print('SO: every box with every side %d or more holds at most a seventh of its cells and %s (= %.6f) more; the terms that grow are exactly a seventh of the cells' % (2 * D + 6, coef.get((), Fraction(0)) if len(str(coef.get((), 0))) < 60 else 'a constant', float(coef.get((), 0))))
else: print('the terms that grow are NOT exactly a seventh of the cells: no bounded surplus from this file')

if len(sys.argv) > 2:
    json.dump({'D': D, 'K': K, 'coef': {''.join(map(str, k)): [c.numerator, c.denominator] for k, c in coef.items()}, 'T': [[a, list(w), v] for (a, w), v in T.items()], 'T0': [[list(t), v] for t, v in T0.items()]}, open(sys.argv[2], 'w')); print('written', sys.argv[2])
