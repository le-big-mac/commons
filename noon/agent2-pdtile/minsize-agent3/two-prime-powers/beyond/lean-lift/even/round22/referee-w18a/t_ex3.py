"""One multiset with three unions of two classes that each have a signing of N' of sum +-2 (the case (f) of Proposition 7):
built by the referee, counted from the definition."""
import numpy as np
import rf
# K_1: six different residues modulo 7, one residue modulo 25.  K_2: one residue modulo 49, classes (0,0,1,2,3,4) modulo 5.
# K_3: six different residues modulo 49 inside the class of K_2 modulo 7, one class modulo 5, digits (0,0,1,2,3,4) at level 2 of 5.
K1 = [(0, t) for t in range(6)]                                   # (mod 25, mod 49)
K2 = [(0, 6), (5, 6), (1, 6), (2, 6), (3, 6), (4, 6)]
K3 = [(0, 13), (0, 20), (5, 27), (10, 34), (15, 41), (20, 48)]
m0 = 25 * 49
n = 3 * m0
C = [rf.crt([c, a, b], [3, 25, 49]) for c, K in enumerate((K1, K2, K3)) for (a, b) in K]
print('C =', C, 'on Z_%d' % n)
r = rf.analyse(C, n, want_sets=True)
print('first split', r['split'], '; |E|', r['E'], "; |S'|", r['Sp'], '; s_C', r['s'], '; |Z(C)|', r['Z'], "; |N'(C)|", r['Np'], '; Lemma 1:', r['L1a'] and r['L1b'] and r['L1c'])
j1, classes = rf.split3(C, n)
for c in range(3):
    U = [C[k] for cc in range(3) if cc != c for k in classes[cc]]
    idx, sums, bad = rf.nprime(U, n)
    where = sorted({e for e in bad for s in idx if bad[e][s]})
    print('   union without class %d: n_c = %d ; sums of its signings of N\': %s ; they are bad at %s' % (c + 1, len(idx), sorted(int(x) for x in sums), where))
