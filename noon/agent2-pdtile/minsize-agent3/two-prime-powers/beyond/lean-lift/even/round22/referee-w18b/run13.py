# run13.py -- second look: (i) the enumeration of Statement 6+ case (4) by "xi constant or not"; (ii) F of Remark E2;
# (iii) Remark E4 at ten, counted; (iv) Remark E3 on Z_15; (v) the first referee's multiset with three unions of the N_7 kind
from math import comb
from itertools import product, permutations
import numpy as np
from zc import analyse, nprime, divisors, bad_at
from chk import crt, group5

def C(n, k): return comb(n, k) if 0 <= k <= n else 0

# (i) signings of N_5(X u Y) with a given part xi on X (X u Y one full group (4,4,2,2,2) or (6,2,2,2,2); |X| = 8, |Y| = 6)
best = {}
for lst in ((4, 4, 2, 2, 2), (6, 2, 2, 2, 2)):
    for s in set(permutations(lst)):
        for y in product(*[range(0, r + 1) for r in s]):
            if sum(y) != 6: continue
            x = tuple(r - b for r, b in zip(s, y))
            for xi in product(*[range(-a, a + 1, 2) for a in x]):
                cnt = []
                for u in (1, -1):
                    p = 1
                    for t in range(5):
                        d = y[t] + 2 * u - xi[t]
                        p *= C(y[t], d // 2) if d % 2 == 0 else 0
                    cnt.append(p)
                const = all(abs(xi[t]) == x[t] for t in range(5)) and len(set(np.sign(xi[t]) for t in range(5) if x[t])) == 1
                six = any(y[t] == 6 for t in range(5))
                key = ('xi constant' if const else 'xi not constant', 'Y the class of six' if six else 'Y not one class of six')
                if max(cnt) > best.get(key, (-1,))[0]: best[key] = (max(cnt), lst, y, xi)
                if cnt[0] and cnt[1]: best['both u'] = best.get('both u', 0) + 1
print('(i) largest number of signings of N_5(X u Y) with a given part on X:')
for k in sorted(best, key=str): print('   ', k, best[k])

# (ii) F of Proposition 7 (d) with |M_c| at most (4,3,3) in any order, and at most (3,3,3)
def Fmax(caps):
    bestF = -1
    for a, b, c in set(permutations(caps)):
        for p1 in range(a + 1):
            for p2 in range(a + 1 - p1):
                for q1 in range(b + 1):
                    for q3 in range(b + 1 - q1):
                        for r2 in range(c + 1):
                            for r3 in range(c + 1 - r2):
                                F = q1 * r2 + min(q3, r3) + p1 * r3 + min(p2, r2) + p2 * q3 + min(p1, q1)
                                bestF = max(bestF, F)
    return bestF
print('(ii) largest F: sets of at most (4,3,3):', Fmax((4, 3, 3)), '; (3,3,3):', Fmax((3, 3, 3)), '; (4,4,3):', Fmax((4, 4, 3)), '; (4,4,4):', Fmax((4, 4, 4)), '; (4,4,0):', Fmax((4, 4, 0)))

# (iii) Remark E4 at ten: U = a class of ten elements modulo 5 that is one full group (2,2,2,2,2) modulo 25
U = [0, 0, 5, 5, 10, 10, 15, 15, 20, 20]
nU, N, per = nprime(U, 25, sets=True)
print('(iii) U =', U, 'on Z_25: |N\'(U)| =', nU, '; bad at:', {e: 2 * int(v.sum()) for e, v in per.items()}, '(no divisor > 1 prime to 15 exists on Z_25: U is not 5-free)')
U2 = [crt([(a, 25), (b, 7)]) for a, b in zip(U, [0, 1, 2, 3, 4, 5, 6, 0, 1, 2])]
nU2, N2, per2 = nprime(U2, 175, sets=True)
print('    the same ten with residues modulo 7 laid on, Z_175:', sorted(U2), ': |N\'| =', nU2, '; bad at:', {e: 2 * int(v.sum()) for e, v in per2.items()})
U9 = [0, 0, 5, 5, 10, 10, 15, 15, 20]
# with nine in the class (and a tenth element in another class modulo 5): N' empty ?
U9b = U9 + [1]
print('    nine of them and one element of another class, Z_25:', U9b, ': |N\'| =', nprime(U9b, 25))
# eighteen elements meeting three classes modulo 5, the class of ten inside: |Z(C)| against 8432 (Theorem 11 with ten)
tree1044 = [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]
t81 = [x % 81 for x in tree1044]
big = max(set(x % 3 for x in t81), key=lambda r: sum(1 for x in t81 if x % 3 == r))
idx10 = [i for i in range(18) if t81[i] % 3 == big]; rest = [i for i in range(18) if t81[i] % 3 != big]
r25 = [0] * 18
for pos, i in enumerate(idx10): r25[i] = 5 * (pos // 2)
cl = sorted(set(t81[i] % 3 for i in rest))
for i in rest: r25[i] = 1 if t81[i] % 3 == cl[0] else 2
Cc = [crt([(t81[i], 81), (r25[i], 25)]) for i in range(18)]
r = analyse(Cc, 2025)
print('    (10,4,4) on Z_2025, the ten = the class 0 modulo 5 and (2,2,2,2,2) modulo 25, the fours in the classes 1 and 2:', sorted(Cc), {k: r[k] for k in ('split', 'Z', 'E', 'Sp', 'sC', 'ZIII', 'Np')})
for i in rest: r25[i] = 1
Cc = [crt([(t81[i], 81), (r25[i], 25)]) for i in range(18)]
r = analyse(Cc, 2025)
print('    the same with both fours in the class 1:', {k: r[k] for k in ('split', 'Z', 'E', 'Sp', 'sC', 'ZIII', 'Np')})

# (iv) Remark E3 on Z_15: the three triples of vectors
for vecs in (((2, 1, 1, 1, 1),) * 3, ((3, 0, 1, 1, 1), (1, 2, 1, 1, 1), (1, 2, 1, 1, 1)), ((2, 2, 0, 1, 1), (2, 0, 2, 1, 1), (0, 2, 2, 1, 1))):
    Cv = [crt([(c, 3), (t, 5)]) for c in range(3) for t in range(5) for _ in range(vecs[c][t])]
    r = analyse(Cv, 15)
    print('(iv) vectors', vecs, ': |S\'| =', r['Sp'], '; s_C =', r['sC'])

# (v) the first referee's multiset on Z_3675
R = [0, 1275, 2550, 150, 1425, 2700, 1525, 55, 2701, 202, 1378, 2554, 650, 2225, 2330, 2435, 2540, 2645]
r = analyse(R, 3675)
cls = [[R[i] for i in idx] for idx in r['classes']]
ns = []
for a, b in ((1, 2), (0, 2), (0, 1)):
    Uab = cls[a] + cls[b]
    nU, N, per = nprime(Uab, 1225, sets=True)
    ns.append((nU, sorted(e for e, v in per.items() if v.any())))
print('(v) the first referee\'s multiset on Z_3675:', {k: r[k] for k in ('split', 'Sp', 'sC', 'E')}, '; the three unions: (|N\'|, divisors at which a signing of N\' is bad):', ns)
