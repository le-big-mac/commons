"""R1244: the two further signings of Lemma H44 (c), counted.  A = sixteen elements on Z_35 with the vector (4,3,3,3,3)
at 5: the class 0 modulo 5 has the residues 0, 1, 2, 3 modulo 7, each class 1, 2, 3, 4 modulo 5 has the residues 4, 5, 6 modulo 7.
Printed: N'(A) with the divisors at which each signing is bad (p20.Nprime, lib20.bad_at; all 2^16 signings)."""
import numpy as np
import lib20, p20
def crt(a5, a7): return next(x for x in range(35) if x % 5 == a5 and x % 7 == a7)
A = [crt(0, r) for r in range(4)] + [crt(t, r) for t in range(1, 5) for r in (4, 5, 6)]
S = p20.full_signs(16); Np = p20.Nprime(A, 35); idx = np.nonzero(Np)[0]
print('A on Z_35:', A, ' classes modulo 5 and 7:', lib20.classes(A, 5), lib20.classes(A, 7)); print('|N\'(A)| =', len(idx))
for i in idx:
    bad = [d for d in (5, 7, 35) if lib20.bad_at(A, d, S)[i]]
    print('   signs', ''.join('+' if s > 0 else '-' for s in S[i]), ' sum', int(S[i].sum()), ' bad at', bad)
