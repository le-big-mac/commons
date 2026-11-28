# Cross-check of rlib.py on moduli that are not squarefree, decorations with repeated residues:
#  (1) against a second instrument of my own: every signing listed, Q(zeta) evaluated in complex floating point at
#      EVERY L-th root of unity zeta (the definition of V_eps word for word), a value counted when Q(zeta) is within
#      1e-7 of an integer;
#  (2) against the text's library kodd_lib.py (which lists every signing; read only, imported from its folder).
import sys, random, itertools, cmath, importlib.util
from fractions import Fraction
from rlib import K_both

spec = importlib.util.spec_from_file_location('kodd_lib', '/home/agent3/lean/lift-check/even/kodd/kodd_lib.py')
kl = importlib.util.module_from_spec(spec); spec.loader.exec_module(kl)
rnd = random.Random(5)


def brute(D, L):
    r = len(D)
    roots = [cmath.exp(2j * cmath.pi * k / L) for k in range(L)]
    same = other = 0
    for eps in itertools.product((1, -1), repeat=r):
        V = set()
        for k in range(L):
            q = sum(e * roots[(k * b) % L] for e, b in zip(eps, D))
            if abs(q.imag) < 1e-7 and abs(q.real - round(q.real)) < 1e-7:
                V.add(-round(q.real))
        for v in V:
            if (v - r) % 2: other += 1
            else: same += 1
    return Fraction(same, 2 ** r), Fraction(other, 2 ** r)


nb = nk = 0
bad = 0
for L, nmax_b, reps in ((75, 8, 60), (375, 7, 25), (525, 7, 20), (735, 7, 15), (1575, 6, 12), (3675, 6, 6), (45, 9, 40), (225, 7, 20)):
    for it in range(reps):
        r = rnd.randrange(2, nmax_b + 1)
        pool = [rnd.randrange(L) for _ in range(rnd.randrange(1, 5))] + [x for x in range(0, L, L // rnd.choice([3, 5, 15]))]
        D = [rnd.choice(pool) if rnd.random() < 0.8 else rnd.randrange(L) for _ in range(r)]
        mine = K_both(D, L)
        b = brute(D, L); nb += 1
        k = kl.K_pair(L, D); nk += 1
        if mine != b or mine != tuple(k):
            bad += 1; print('DIFFERENCE', L, D, mine, b, k)
    # larger ones against the text's library only
    for it in range(reps):
        r = rnd.randrange(8, 14)
        pool = [rnd.randrange(L) for _ in range(rnd.randrange(2, 6))] + [x for x in range(0, L, L // rnd.choice([3, 5, 15]))]
        D = [rnd.choice(pool) if rnd.random() < 0.8 else rnd.randrange(L) for _ in range(r)]
        mine = K_both(D, L); k = kl.K_pair(L, D); nk += 1
        if mine != tuple(k):
            bad += 1; print('DIFFERENCE', L, D, mine, k)
print('compared with my listing of every signing at every root of unity:', nb, '; with the text\'s library:', nk, '; differences:', bad)
