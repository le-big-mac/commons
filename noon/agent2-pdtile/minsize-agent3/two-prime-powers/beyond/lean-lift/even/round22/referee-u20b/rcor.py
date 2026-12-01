# Second look: can a signing of Pure_i with sum +-20 lie in A(B)?  H = (4,4,4,4,4) modulo 25 with a 13-coset and a 7-coset
# modulo 91, and a pair outside: the signing "all plus on H, opposite signs on the pair" is bad at 25 and at 91.
import rcount as rc
from rtest import crt
B = []
for j in range(20):
    r25 = 5 * (j % 5)
    if j < 13:
        r13, r7 = j, 0
    else:
        r13, r7 = 0, j - 13
    B.append(crt({25: r25, 7: r7, 13: r13}))
u = crt({25: 1, 7: 3, 13: 5})
B += [u, u]
n = 25 * 7 * 13
r = rc.analyse(B, n, want_sets=True)
import numpy as np
pure = r['sets'][25]; A = r['Aset']
both = np.intersect1d(pure, A)
print('n =', n, 'B =', sorted(B))
print({k: r[k] for k in ('Nprime', 'N5', 'N7', 'A', 'pure5', 'Nq')}, 'heavy' if rc.is_heavy(B, n) else 'not heavy')
print('signings in Pure_2 and in A(B):', len(both), '; sums:', sorted(set(rc.code_sums(both).tolist())), '; 4100 + |A| - |N\'| =', 4100 + r['A'] - r['Nprime'])
