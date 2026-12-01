# run10.py -- the constants of my part recomputed from the text's descriptions (no multiset is counted here)
from math import comb
from itertools import product, permutations

def C(n, k): return comb(n, k) if 0 <= k <= n and k == int(k) else 0

# |E| for three even classes: sum over s != 0 of the products
def E(sizes):
    tot = 0
    for s in range(-min(sizes), min(sizes) + 1, 2):
        if s == 0: continue
        p = 1
        for r in sizes: p *= C(r, (r + s) // 2)
        tot += p
    return tot
print('|E|: (14,2,2)', E((14, 2, 2)), '; (10,4,4)', E((10, 4, 4)), '; (8,6,4)', E((8, 6, 4)), '; (6,6,6)', E((6, 6, 6)), '; (10,2,2)', E((10, 2, 2)), '; (6,2,2)', E((6, 2, 2)))

# Proposition 4 (b), a = b: signings with five equal sums 2u on the classes of A (sizes s) that are constant on the pair P inside the class a
def const_on_P(s, a):
    k = s[a] - 2
    rest = 1
    for t, r in enumerate(s):
        if t != a: rest *= C(r, r // 2 + 1)
    return 2 * rest * (C(k, k // 2) + C(k, k // 2 + 2))
for s in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)):
    print('Proposition 4 (b), sizes', s, ': |N_5| =', 2 * eval('*'.join(str(C(r, r // 2 + 1)) for r in s)),
          '; constant on P by the size of its class:', {s[a]: const_on_P(s, a) for a in range(5) if s[a] >= 4})

# Proposition 5: weights of one full group (6,2,2,2,2) with q elements of D in the class of six (R10's Lemma W (2)), and of (4,4,2,2,2)
def w(sumD): return {0: 6, 2: 4, 4: 1}[abs(sumD)]
def weight6(q):
    tot = 0
    # class of six: four signs u, two -u; D has q elements there and 4 - q in classes of two (sign u each); u = +1, times 2
    for neg in product(range(6), repeat=2):
        if neg[0] >= neg[1]: continue
        inD = sum(1 for x in neg if x < q)
        sumD = (q - 2 * inD) + (4 - q)
        tot += w(sumD)
    return 2 * tot
print('Proposition 5: weight of (6,2,2,2,2) by q = 0..4:', [weight6(q) for q in range(5)], '(R10: 30, 60, 88, 114, 138)')
# the case (10,2,2,2,2), D u D' in the class of ten: eta in N_5(A), tau != 0
cnt = 0
for neg in product(range(6), repeat=2):      # A n c_a: positions 0,1 = C_10 n c_a, 2..5 = D ; two signs -u
    if neg[0] >= neg[1]: continue
    inD = sum(1 for x in neg if x >= 2)
    tau_u = -(4 - 2 * inD)                    # tau/u = -(sum of eta on D)/u
    if tau_u == 0: continue
    cnt += C(4, (4 + tau_u) // 2)             # signings of D' with sum tau
print('Proposition 5, case a = b: signings for each u:', cnt, '; with the two of fourteen equal signs:', 2 * cnt + 2)
print('Proposition 5 (b): 4 + 6*20 =', 4 + 6 * 20, '; 4 + 6*26 =', 4 + 6 * 26, '; rows:', 6960 + 1368 + 130, 6960 + 1368 + 160, '; 36*38 =', 36 * 38)

# Proposition 6: the list (y_1; y_2..): signings of N_5(X u Y) constant on X, for each u
for y in ((2, 2, 2, 0, 0), (2, 4, 0, 0, 0), (4, 2, 0, 0, 0), (6, 0, 0, 0, 0)):
    n = C(y[0], y[0] // 2 + 1)
    for t in y[1:]: n *= C(t, t // 2)
    print('Proposition 6, (y_1; y_2, ...) =', y, ': sizes of X u Y', (y[0],) + tuple(2 + t for t in y[1:]), ':', n)
f = lambda nX, nY, nZ: nY * nZ // 2 + nX * (nZ + nY) // 2
allv = [(nX, nY, nZ) for nX in (0, 2) for nY in (0, 4, 6, 8) for nZ in range(0, 35, 2)]
print('Proposition 6: triples with f > 164:', [t for t in allv if f(*t) > 164])
print('   triples with f > 128:', [t for t in allv if f(*t) > 128])
print('   largest f outside (2, 8, >= 32):', max((f(*t), t) for t in allv if not (t[0] == 2 and t[1] == 8 and t[2] >= 32)))
okZ = [z for z in range(0, 35, 2) if z <= 22 or z >= 30]
print('   with n_Z <= 22 or n_Z in {30, 32, 34} (given N14\'): largest f with n_Z <= 22:', max((f(*t), t) for t in allv if t[2] <= 22),
      '; with n_Y <= 4:', max((f(*t), t) for t in allv if t[1] <= 4), '; with n_Y = 6, n_Z = 30:', f(2, 6, 30), '; n_Y = 6, n_Z = 34:', f(2, 6, 34), f(0, 6, 34))

# my step for n_Y = 6 of N_7 type: signings of N_5(X u Y) with a given part on X
best_special = 0; best_other = 0; both_u = 0
for lst in ((4, 4, 2, 2, 2), (6, 2, 2, 2, 2)):
    for s in set(permutations(lst)):
        for y in product(*[range(0, r + 1) for r in s]):
            if sum(y) != 6: continue
            x = tuple(r - b for r, b in zip(s, y))
            for xi in product(*[range(-a, a + 1, 2) for a in x]):
                vals = []
                for u in (1, -1):
                    p = 1
                    for t in range(5): p *= C(y[t], (y[t] + 2 * u - xi[t]) // 2) if (y[t] + 2 * u - xi[t]) % 2 == 0 else 0
                    vals.append(p)
                if vals[0] and vals[1]: both_u += 1
                special = (6 in y) and all(abs(xi[t]) == x[t] for t in range(5)) and len(set(xi[t] // 2 for t in range(5) if x[t])) == 1
                if special: best_special = max(best_special, max(vals))
                else: best_other = max(best_other, max(vals))
print('n_Y = 6 of N_7 type: signings of N_5(X u Y) with a given part on X: largest', best_other, '; when Y is the class of six and the part is constant:', best_special, '; parts that fit both u:', both_u)
print('   so |T_X| <=', 2 * (best_special + 1) + 4 * best_other, 'and |S\'| <=', 2 * (best_special + 1) + 4 * best_other + 34 + 6)
print('sums: 6006+136+2320 =', 6006 + 136 + 2320, '; 6006+136+2288 =', 6006 + 136 + 2288, '; 6006+136+2280 =', 6006 + 136 + 2280, '; 6006+118+2320 =', 6006 + 118 + 2320,
      '; 6006+96+2320 =', 6006 + 96 + 2320, '; 6006+72+2320 =', 6006 + 72 + 2320, '; 7056+1248 =', 7056 + 1248, '; 7056+1344+164 =', 7056 + 1344 + 164, '; 8304+126 =', 8304 + 126)
