# Referee, point 2: the same placement on a modulus with higher powers and further primes:
# 3 at level 2 of 27 with a full group (7,7,7) of the class of twenty-one at level 3 (a live level above);
# 11 at level 1 with a second live level (2,2,1^9) inside T_11 modulo 121; 13 at level 2 of 169;
# 23 live; 29 with no live level.  Is X(chi) the same function of chi as in the squarefree model?
import sys, time
import numpy as np
import rfcount as rc
import rf23 as r
import rffull as f

S3, S5, S7, Y0, K = r.S3, r.S5, r.S7, r.Y0, r.K
M = 23
name = sys.argv[1] if len(sys.argv) > 1 else 'x1'
Z, z, T19, Tab, w23, expected = f.CASES[name]


def sres(p, T):
    return r.single_res(p, T)


res3 = sres(3, [i for i in range(M) if i not in S3])
res11 = sres(11, S3 + S5 + S7 + [Y0])
res13 = sres(13, S3 + S5 + list(Z))
mods = {}
big = [i for i in range(M) if i not in S3]
mods[27] = [1 + 3 * res3[i] + 9 * (big.index(i) % 3 if i in big else 0) for i in range(M)]
mods[5] = sres(5, [i for i in range(M) if i not in S5])
mods[7] = sres(7, [i for i in range(M) if i not in S7])
T11 = S3 + S5 + S7 + [Y0]
mods[121] = [res11[i] + 11 * (T11.index(i) % 11 if i in T11 else 0) for i in range(M)]
mods[169] = [5 + 13 * res13[i] for i in range(M)]
mods[17] = sres(17, S3 + S5 + [z])
if Tab is None:
    mods[19] = sres(19, list(T19))
else:
    Ta, Tb = Tab
    rr = [0] * M
    for i in Tb:
        rr[i] = 1
    k = 2
    for i in range(M):
        if i not in Ta and i not in Tb:
            rr[i] = k
            k += 1
    mods[19] = rr
mods[23] = list(range(M))
mods[29] = [i % 3 for i in range(M)]
n = 1
for q in mods:
    n *= q
B = []
for i in range(M):
    x = 0
    for q in mods:
        nq = n // q
        x += mods[q][i] * nq * pow(nq, -1, q)
    B.append(x % n)
print('%s on prime powers: multiset on Z_%d: %s' % (name, n, B), flush=True)
sets, red, X = f.run(name + ' on prime powers', B, n, Z, z, T19, Tab, expected)
# the squarefree model of the same placement
B0, n0 = r.build(Z, z=z, T19=T19, Tab=Tab, with23=False)
sets0, red0, X0 = f.run(name + ' squarefree model', B0, n0, Z, z, T19, Tab, expected)
same_sets = sorted(len(s) for s in red.values()) == sorted(len(s) for s in red0.values())
fam = set(s.tobytes() for s in red.values())
fam0 = set(s.tobytes() for s in red0.values())
print('%s: the family of the sets that lie inside no other is the same family of sets of signings on both moduli: %s; X is the same for every pattern: %s' % (name, fam == fam0, bool(np.array_equal(X, X0))), flush=True)
extra = [d for d in sets if any(sets[d].tobytes() == s.tobytes() for s in red.values()) is False]
print('%s: divisors of the large modulus with a bad signing: %d; of them with a set that is not one of the model\'s sets: %s' % (name, len(sets), sorted((d, len(sets[d])) for d in extra)[:30]), flush=True)
