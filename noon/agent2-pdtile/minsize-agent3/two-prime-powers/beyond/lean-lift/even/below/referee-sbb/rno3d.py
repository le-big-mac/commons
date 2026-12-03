# Referee: what S1 rests on: tau* with Lemma 3 (d) left out (and with Lemma 3 (c) left out), even m from 34 to 60
from fractions import Fraction as Fr
import rlib as L
S1A = Fr(34766, 10 ** 7)
orig = L.three
base = {m: L.tau_star(m)[0] for m in range(34, 61, 2)}
def no_d(m, pat, k, N, hsize=None):
    b1, b2, b3 = orig(m, pat, k, N, hsize)
    return b1, b2, b1
def no_c(m, pat, k, N, hsize=None):
    b1, b2, b3 = orig(m, pat, k, N, hsize)
    return b1, b1, b3
L.NSTOP = False
for name, f in (('Lemma 3 (d)', no_d), ('Lemma 3 (c)', no_c)):
    L.three = f
    vals = {m: L.tau_star(m)[0] for m in range(34, 61, 2)}
    print('tau* without %s: %s' % (name, ', '.join('%d: %.7f%s' % (m, float(v), '' if v <= S1A else ' (above 0.0034766)') for m, v in vals.items())))
    t56 = L.tau(56)[0]
    first = None
    for m in range(34, 400, 2):
        if L.tau(m)[0] <= S1A:
            first = m
            break
    print('   tau(56) without it: %.7f; least even m with tau(m) <= 0.0034766 without it: %s' % (float(t56), first))
L.three = orig
