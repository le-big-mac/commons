# plant2.py -- the counts copy.  As plant.py, for m elements and two primes P > Q with P + Q = m: a signing of Z(K) with P plus
# and Q minus signs (bad at a power of 3 on the tree; for twenty elements a signing of Z_III) gets P different residues
# modulo P on its plus elements (residue 0 modulo Q) and Q different residues modulo Q on its minus elements (residue 0
# modulo P): it is bad at PQ too, so in N'(K), and stays in Z(K) by its witness (v, 1).
# usage: plant2.py A3 P Q b1,b2,... OUTFILE [TRIES]   (elements taken modulo 3^A3, order kept; TRIES candidate signings are
# tried, default 40; the planted multiset with the largest (|Z|, |Z in N'|) is written)
import sys
import numpy as np
from zc20 import analyze, show
a3 = int(sys.argv[1]); P = int(sys.argv[2]); Q = int(sys.argv[3]); C0 = [int(x) % 3**a3 for x in sys.argv[4].replace(' ', '').replace('[', '').replace(']', '').split(',')]; out = sys.argv[5]
TRIES = int(sys.argv[6]) if len(sys.argv) > 6 else 40
m = len(C0); q3 = 3**a3; assert P + Q == m
r = analyze(q3, C0, want_sets=True)
print('the tree on Z_%d: %s' % (q3, show(r)))
Z = r['_sets']['ZIII'] if m == 20 else r['_sets']['Z']; idx = np.nonzero(Z)[0]
pc = np.array([bin(int(s)).count('1') for s in idx])
cand = [int(s) for s in idx[pc == P]]
print('signings of %s(tree) with %d plus signs: %d' % ('Z_III' if m == 20 else 'Z', P, len(cand)))
n = q3 * P * Q
def crt3(r3, rq, rp):
    for x in range(r3, n, q3):
        if x % Q == rq and x % P == rp: return x
best = None
step = max(1, len(cand) // TRIES)
for s in cand[::step][:TRIES]:
    plus = [i for i in range(m) if (s >> i) & 1]; minus = [i for i in range(m) if not (s >> i) & 1]
    C = [None] * m
    for t, i in enumerate(plus): C[i] = crt3(C0[i], 0, t)
    for t, i in enumerate(minus): C[i] = crt3(C0[i], t, 0)
    r2 = analyze(n, C, want_sets=True); S = r2['_sets']
    ok = bool(S['Z'][s]) and bool(S['Np'][s]) and bool(S['bad'][P * Q][s])
    if best is None or (r2['Z'], r2['Z_in_Np']) > (best[0]['Z'], best[0]['Z_in_Np']): best = (r2, C, ok)
if best is None:
    print('no candidate signing'); sys.exit(0)
r2, C, ok = best
print('planted on Z_%d: %s' % (n, C))
print('   the planted signing in Z, in N\' and bad at %d: %s' % (P * Q, ok))
print('   ', show(r2))
open(out, 'w').write(repr((n, C)) + '\n')
