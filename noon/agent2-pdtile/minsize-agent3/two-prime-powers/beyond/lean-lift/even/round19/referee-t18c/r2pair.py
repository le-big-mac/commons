# Second look: the author's pair with 864 (classes of ten and six on Z_135), counted with the referee's counter;
# and its type A / type B parts as in the proof of Lemma P106.
import numpy as np
from rcount import Counter, split3

n = 135
C = [34, 34, 45, 45, 76, 76, 77, 77, 118, 118]
K = [5, 5, 50, 50, 95, 95]
c = Counter(n)
sC = c.allsums([1] * len(C)) == 0
sK = c.allsums([1] * len(K)) == 0
tot = np.zeros((len(sC), len(sK)), dtype=bool)
for d in c.divs:
    x = c.bad_at(C, d); y = c.bad_at(K, d)
    if x.any() and y.any():
        tot |= np.outer(x, y)
tot &= ~np.outer(sC, sK)
A = 4 * int(tot[:, ~sK].sum())          # eta' outside F_0(K)
B = 4 * int(tot[:, sK].sum())           # eta' of sum 0, eta outside F_0(C)
print('pairs', 4 * int(tot.sum()), '= type A', A, '+ type B', B)
for name, X in (('C', C), ('K', K)):
    j, cls = split3(X, n)
    bad = None
    for d in c.divs:
        a = c.bad_at(X, d)
        bad = a if bad is None else (bad | a)
    s = sC if name == 'C' else sK
    print(name, 'split level', j, '3-split', tuple(len(t) for t in cls), 'bad signings', 2 * int(bad.sum()), 'outside F_0', 2 * int((bad & ~s).sum()))
