# plant.py -- the counts copy.  Plants a signing of Z(U) in N'(U): takes a multiset U of sixteen elements on Z_(3^a) (a 3-tree),
# finds a signing of Z(U) with eleven plus and five minus signs (sum 6) that is bad at a power of 3, and gives the eleven
# plus elements eleven different residues modulo 11 (residue 0 modulo 5) and the five minus elements five different residues
# modulo 5 (residue 0 modulo 11): the signing is then bad at 55 too (in N'), and stays in Z(U) by the witness (v, 1).
# usage: plant.py A3 b1,b2,... OUTFILE    (the elements modulo 3^A3; the order given is kept)
import sys
import numpy as np
from zc20 import analyze, show
a3 = int(sys.argv[1]); C0 = [int(x) % 3**a3 for x in sys.argv[2].split(',')]; out = sys.argv[3]
m = len(C0); q3 = 3**a3
r = analyze(q3, C0, want_sets=True)
print('the tree on Z_%d: %s' % (q3, show(r)))
Z = r['_sets']['Z']; idx = np.nonzero(Z)[0]
pc = np.array([bin(int(s)).count('1') for s in idx])
cand = idx[pc == 11]
print('signings of Z with eleven plus signs: %d' % len(cand))
if len(cand) == 0:
    cand = idx[pc == 5]; print('with five plus signs: %d' % len(cand)); flip = True
else: flip = False
s = int(cand[0])
plus = [i for i in range(m) if (s >> i) & 1]; minus = [i for i in range(m) if not (s >> i) & 1]
if flip: plus, minus = minus, plus
n = q3 * 55
def crt3(r3, r5, r11):
    for x in range(r3, n, q3):
        if x % 5 == r5 and x % 11 == r11: return x
C = [None] * m
for t, i in enumerate(plus): C[i] = crt3(C0[i], 0, t)
for t, i in enumerate(minus): C[i] = crt3(C0[i], t, 0)
r2 = analyze(n, C, want_sets=True)
sg = s if not flip else ((1 << m) - 1) ^ s
S = r2['_sets']
print('planted on Z_%d: %s' % (n, C))
print('   the planted signing: in Z: %s, in N\': %s, bad at 55: %s' % (bool(S['Z'][sg]), bool(S['Np'][sg]), bool(S['bad'][55][sg])))
print('   ', show(r2))
open(out, 'w').write(repr((n, C)) + '\n')
