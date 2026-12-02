# brute_b.py -- the counts copy of the second look of referee z20b.  A second route for the counter on multisets of the
# shapes (B) (level 2, Z_735) and (A) (level 1, Z_1155): the sets "bad at d" of zc20.bad_at against the floating sums of
# the definition (all 2^20 signings, every divisor, one primitive root; tolerance 1e-7), and Proposition 5+ read off them.
import sys, cmath
import numpy as np
sys.path.insert(0, '../counts')
from zc20 import bad_at, divisors
from y20 import study, crt, form_one, shape
def floats_bad(C, d):
    z = [cmath.exp(2j * cmath.pi * (b % d) / d) for b in C]
    A = np.zeros(1, dtype=np.complex128)
    for v in z[:10]: A = np.concatenate([A - v, A + v])
    B = np.zeros(1, dtype=np.complex128)
    for v in z[10:]: B = np.concatenate([B - v, B + v])
    return (np.abs(A[None, :] + B[:, None]) < 1e-7).ravel()      # index a + 1024 b
r3 = [0]*8 + [1]*6 + [2]*6
r5 = [0,0,0,1,1,1,2,2, 0,0,1,1,3,3, 0,1,2,2,3,3]                 # classes modulo 5: (6,6,4,4,0)
# shape (B) at level 2: K_8 has 3 single classes in the group 1 modulo 7 and 5 in the group 4; the pairs K_6/K_6' fill the rest
g1 = [1 + 7*t for t in range(7)]; g2 = [4 + 7*t for t in range(7)]
r7B = g1[:3] + g2[:5] + g1[3:] + g2[5:] + g1[3:] + g2[5:]
nB = 735; CB = [crt(nB, [3, 5, 49], [r3[i], r5[i], r7B[i]]) for i in range(20)]
# shape (A) at level 1 with the sizes (4,3,3,3,3,2,2): n_q = (2,2,1,1,1,1,0)
r7A = [0,0,1,1,2,3,4,5] + [2,3,4,5,6,6] + [2,3,4,5,6,6]
r11 = [0,1,2,3,4,5,6,7, 8,9,10,0,1,2, 3,3,4,4,5,5]
nA = 1155; CA = [crt(nA, [3, 5, 7, 11], [r3[i], r5[i], r7A[i], r11[i]]) for i in range(20)]
for name, n, C in (("shape (B), level 2", nB, CB), ("shape (A), level 1, sizes (4,3,3,3,3,2,2)", nA, CA)):
    same = all(np.array_equal(bad_at(C, d, 10), floats_bad(C, d)) for d in divisors(n))
    r = study(n, C); cl = r['classes']
    c0 = sum(1 << i for i in cl[0]); comp = ((1 << 20) - 1) ^ c0
    b7 = 2 if n % 49 == 0 else 1
    forms = [l for l in range(1, b7 + 1) if form_one([C[i] for i in cl[0] + cl[1]], l) and form_one([C[i] for i in cl[0] + cl[2]], l)]
    shp = [shape(C, cl[0], cl[1], cl[2], l) for l in range(1, b7 + 1)]
    # the witness of c_0 by the floating sums alone
    fb = {d: floats_bad(C, d) for d in divisors(n)}
    l = forms[0] if forms else None
    wit_float = None if l is None else (bool(fb[3 * 7**l][c0]) and not any(fb[7**m][c0] for m in range(l + 1)))
    print(f"{name}: {C} on Z_{n}; split {r['split']}; classes modulo 5 {sorted(__import__('collections').Counter(b % 5 for b in C).values(), reverse=True)}; "
          f"exact and floating sets equal at each of the {len(divisors(n))} divisors: {same}; FORM levels {forms}; shapes {shp}; "
          f"Y_E = {sorted(r['YE'])}, equal to the two signings +-c_0: {set(r['YE']) == {c0, comp}}; witnesses e of c_0: {r['wit'].get(c0)}; "
          f"by floating sums c_0 is bad at 3*7^l and at no 7^m, m <= l: {wit_float}; |Y| = {len(r['Y'])}; |N'| = {r['Np']}")
