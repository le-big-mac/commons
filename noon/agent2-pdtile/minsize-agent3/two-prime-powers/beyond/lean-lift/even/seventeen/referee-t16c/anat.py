# Referee: anatomy of one multiset of sixteen elements (exact): usage anat.py N b1,b2,...
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16c')
import rflib as L, numpy as np
n = int(sys.argv[1]); B = [int(x) for x in sys.argv[2].split(',')]
A = L.analyse(B, n); out = ~A['F0']; S = A['S']
c = lambda m: 2 * int(m.sum())
cs = [S[:, k].sum(axis=1) for k in A['classes']]
eq = np.ones(len(S), dtype=bool)
for k in range(1, len(cs)): eq &= cs[k] == cs[0]
print('Z_%d' % n, sorted(B), 'split', A['sizes'], 'at level', A['j0'], 'classes', [sorted(B[i] for i in k) for k in A['classes']])
print('  bad', c(A['ANY']), 'beyond F_0', c(A['ANY'] & out), "| N'", c(A['N'] & out), '| II', c(A['II'] & out), '(three equal sums', c(A['II'] & out & eq), ', others', c(A['II'] & out & ~eq), ", others outside N'", c(A['II'] & out & ~eq & ~A['N']), ')',
      '| III', c(A['III'] & out), "(outside N'", c(A['III'] & out & ~A['N']), ', outside N\' and II', c(A['III'] & out & ~A['N'] & ~A['II']), ')')
first = {}
seen = np.zeros(len(S), dtype=bool)
for d in sorted(A['bm']):
    new = A['bm'][d] & out & ~seen; seen |= A['bm'][d]
    if new.any(): first[d] = c(new)
print('  beyond F_0 by the least divisor:', first)
for p in (5, 7):
    if n % p == 0:
        from collections import Counter
        print('  classes modulo', p, sorted(Counter(b % p for b in B).values(), reverse=True), end=';')
print()
