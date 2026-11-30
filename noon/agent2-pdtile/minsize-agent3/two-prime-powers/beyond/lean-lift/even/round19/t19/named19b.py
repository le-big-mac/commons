"""Role T19, after the referees' reports.  (1) The brief's multiset reduced to the sixteen moduli 105 * (a product
of some of 11, 13, 17, 19), counted exactly, against 65174 + u(Pi) (the second report's O3).  (2) Systems with the
structure ((1^17); 2) at a second level of 17 (the second family with 65524, the second report's O2 (b)): the two
outside elements in one class modulo 289, or not."""
from itertools import combinations
import lib19, setm19
from named19 import system
B19 = [2152150, 4304300, 636636, 3435432, 1384383, 4183179, 2335620, 1458030, 76560, 3230010, 4430925, 1474830, 3053655, 3246810, 700245, 2550765, 2121480, 4708065, 3015375]
def u(Pi):
    if 11 in Pi and 13 in Pi: return 346 + 6 * (17 in Pi)
    if 11 in Pi: return 272 + 6 * (17 in Pi)
    return 76 * (13 in Pi) + 6 * (17 in Pi) + 2 * (19 in Pi)
for k in range(5):
    for Pi in combinations((11, 13, 17, 19), k):
        n = 105
        for q in Pi: n *= q
        c = lib19.count([b % n for b in B19], n)
        print('the brief\'s multiset modulo %d (of 11, 13, 17, 19: %s): %d bad signings; 65174 + u = %d' % (n, list(Pi) or 'none', c, 65174 + u(Pi)))
        assert c == 65174 + u(Pi)
S3, S5, S7 = [0, 1], [2, 3, 4, 5], [6, 7, 8, 9, 10, 11]
def comp(T): return [t for t in range(19) if t not in T]
for z, zname in ((15, 'T_13 = S_3 + S_5 + {15}: (viii) holds'), (12, 'T_13 = S_3 + S_5 + {12}: (viii) fails')):
    for with19 in (True, False):
        for together in (True, False):
            primes = [3, 5, 7, 11, 13] + ([19] if with19 else [])
            sing = {3: S3, 5: S5, 7: S7, 11: comp(S3 + S5 + [12, 13, 14]), 13: comp(S3 + S5 + [z]), 19: list(range(1, 19))}
            B0, n0 = system(sing, primes)
            out = [17, 18]; inside = [t for t in range(19) if t not in out]
            r289 = {t: 3 + 17 * j for j, t in enumerate(inside)}                 # seventeen elements: one class modulo 17, seventeen classes modulo 289
            r289[17] = 5 + 17 * 4; r289[18] = 5 + 17 * (4 if together else 9)    # two elements in another class modulo 17
            B = [lib19.crt([B0[t], r289[t]], [n0, 289]) for t in range(19)]; n = n0 * 289
            pr = setm19.predict(B, n); exact = lib19.badset(B, n); assert (exact == pr['all']).all()
            c = 2 * int(exact.sum()); z17 = 2 * int(pr['Z'][17].sum())
            want = 65520 + (4 if together else 0) - (2 if z == 12 else 0)
            print('((1^17); 2) at level 2 of 17, the two outside elements %s modulo 289; %s; %s: %d bad signings, |Z_17| = %d' % ('in one class' if together else 'in two classes', zname, 'with 19' if with19 else 'without 19', c, z17))
            assert c == want and z17 == (4 if together else 0)
