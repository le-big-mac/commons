# Referee: multisets designed by hand from the proofs of the rows (10,4,2), (8,6,2), (8,4,4), to see how much of each row is attained (exact).
import sys, math
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16c')
import rflib as L, numpy as np
from collections import Counter
def crt(res, mods):
    n = math.prod(mods); x = 0
    for r, m in zip(res, mods):
        M = n // m; x += r * M * pow(M, -1, m)
    return x % n
def show(name, comps, mods, row):
    n = math.prod(mods); B = [crt(c, mods) for c in comps]
    A = L.analyse(B, n); out = ~A['F0']; S = A['S']; c = lambda m: 2 * int(m.sum())
    cs = [S[:, k].sum(axis=1) for k in A['classes']]; eq = (cs[0] == cs[1]) & (cs[1] == cs[2])
    first = {}; seen = np.zeros(len(S), dtype=bool)
    for d in sorted(A['bm']):
        new = A['bm'][d] & out & ~seen; seen |= A['bm'][d]
        if new.any(): first[d] = c(new)
    print(name, ': Z_%d' % n, sorted(B), 'split', A['sizes'], '(row at most %d)' % row)
    print('   bad', c(A['ANY']), '| beyond F_0', c(A['ANY'] & out), "| N'", c(A['N'] & out), '| II', c(A['II'] & out), '= three equal sums', c(A['II'] & out & eq), '+ others', c(A['II'] & out & ~eq),
          "(of them outside N'", c(A['II'] & out & ~eq & ~A['N']), ') | III', c(A['III'] & out), "(outside N'", c(A['III'] & out & ~A['N']), ')')
    print('   by the least divisor:', first, '| classes modulo 5:', sorted(Counter(b % 5 for b in B).values(), reverse=True), 'modulo 7:', sorted(Counter(b % 7 for b in B).values(), reverse=True))
m = [27, 5, 7]
# (10,4,2), candidate X: (8,2,2,2,2) modulo 5
X = [(0, 0, 2), (0, 0, 2), (9, 1, 3), (9, 1, 3), (18, 2, 4), (18, 2, 4), (3, 3, 5), (3, 3, 5), (6, 4, 6), (6, 4, 6), (2, 0, 1), (2, 0, 1), (1, 0, 0), (1, 0, 0), (1, 0, 0), (1, 0, 0)]
show('(10,4,2) X', X, m, 2344)
# (10,4,2), candidate Y: (6,4,2,2,2) modulo 5
Y = [(0, 0, 2), (0, 0, 2), (9, 0, 3), (9, 0, 3), (18, 1, 4), (18, 1, 4), (3, 2, 5), (3, 2, 5), (6, 3, 6), (6, 3, 6), (2, 4, 1), (2, 4, 1), (1, 4, 0), (1, 4, 0), (1, 4, 0), (1, 4, 0)]
show('(10,4,2) Y', Y, m, 2344)
# (10,4,2), candidate W: (4,4,4,2,2) modulo 5
W = [(0, 0, 2), (0, 0, 2), (9, 1, 3), (9, 1, 3), (18, 2, 4), (18, 2, 4), (3, 3, 5), (3, 3, 5), (6, 4, 6), (6, 4, 6), (2, 0, 1), (2, 0, 1), (1, 1, 0), (1, 1, 0), (1, 2, 0), (1, 2, 0)]
show('(10,4,2) W', W, m, 2344)
# (8,6,2), candidate Z: (8,2,2,2,2) modulo 5
Z = [(0, 1, 2), (0, 1, 2), (0, 2, 3), (0, 2, 3), (3, 3, 4), (3, 3, 4), (6, 4, 5), (6, 4, 5), (1, 0, 0), (1, 0, 0), (10, 0, 0), (10, 0, 0), (19, 0, 1), (19, 0, 1), (2, 0, 6), (2, 0, 6)]
show('(8,6,2) Z', Z, m, 2304)
# (8,6,2), candidate Z2: (4,4,4,2,2) modulo 5
Z2 = [(0, 0, 2), (0, 0, 2), (0, 1, 3), (0, 1, 3), (3, 2, 4), (3, 2, 4), (6, 3, 5), (6, 3, 5), (1, 0, 0), (1, 0, 0), (10, 1, 0), (10, 1, 0), (19, 2, 1), (19, 2, 1), (2, 4, 6), (2, 4, 6)]
show('(8,6,2) Z2', Z2, m, 2304)
# (8,4,4), candidate A: (8,2,2,2,2) modulo 5
A_ = [(0, 0, 3), (0, 0, 3), (0, 1, 4), (0, 1, 4), (3, 2, 5), (3, 2, 5), (6, 3, 6), (6, 3, 6), (1, 4, 0), (1, 4, 0), (1, 4, 0), (1, 4, 0), (2, 4, 1), (2, 4, 1), (2, 4, 2), (2, 4, 2)]
show('(8,4,4) A', A_, m, 2304)
# (8,4,4), candidate B: (4,4,4,2,2) modulo 5
B_ = [(0, 0, 0), (0, 0, 0), (0, 0, 1), (0, 0, 1), (3, 1, 2), (3, 1, 2), (6, 2, 3), (6, 2, 3), (1, 3, 4), (1, 3, 4), (1, 4, 5), (1, 4, 5), (2, 3, 6), (2, 3, 6), (2, 4, 6), (2, 4, 6)]
show('(8,4,4) B', B_, m, 2304)
