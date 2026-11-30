# Referee's recomputation of the constants of the row lemmas, from the statements (not from the author's code).
from math import comb
from itertools import product

b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344, 12: 1078, 13: 1260,
     14: 4046, 15: 4654, 16: 15218, 17: 17394, 18: 57604}          # 2^r * beta(r)
Z = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
M = lambda r: comb(r, r // 2)
O = {r: b[r] - Z(r) for r in b}
print('O(r), r = 1..18:', [O[r] for r in range(1, 19)])
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544}

def splits(m):
    out = []
    for a in range(m, 0, -1):
        if a == m:
            out.append((m,))
        for bb in range(min(a, m - a), 0, -1):
            c = m - a - bb
            if c == 0:
                out.append((a, bb))
            elif 0 < c <= bb:
                out.append((a, bb, c))
    return sorted(set(out), key=lambda p: (len(p), [-x for x in p]))

# ---- T15's table (proof of its Lemma S): columns II and III, by the rules of that proof
nu = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 254, 11: 92, 12: 932, 13: 330}
nup = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8}
def t15row(p):
    III = 1
    for c in p:
        III *= b[c]
    if len(p) == 1:
        return 0, 0
    if 1 in p and len(p) == 2:
        return 0, 0
    if len(p) == 2:
        return nu[p[0]] * nu[p[1]], III
    if 1 in p:
        q = [x for x in p]
        q.remove(1)
        return 2 * (nu[q[0] + 1] // 2) * (nu[q[1] + 1] // 2), 0
    odd = [x for x in p if x % 2]
    if len(odd) == 1:
        c = odd[0]
        ev = [x for x in p if x % 2 == 0]
        return min(nu[ev[0] + c] * 2 ** ev[1], nu[ev[1] + c] * 2 ** ev[0]), III
    Meq = sum(comb(p[0], (p[0] + s) // 2) * comb(p[1], (p[1] + s) // 2) * comb(p[2], (p[2] + s) // 2)
              for s in range(-15, 16, 2) if all(abs(s) <= x for x in p))
    II = Meq + nup[p[0] + p[1]] * 2 ** p[2] + nup[p[0] + p[2]] * 2 ** p[1] + nup[p[1] + p[2]] * 2 ** p[0]
    return II, III
rows15 = {p: t15row(p) for p in splits(15) if p != (13, 1, 1)}
mII = max(v[0] for v in rows15.values()); mIII = max(v[1] for v in rows15.values())
print('T15 table recomputed: %d rows; largest II %d at %s; largest III %d at %s'
      % (len(rows15), mII, [p for p, v in rows15.items() if v[0] == mII], mIII, [p for p, v in rows15.items() if v[1] == mIII]))
printed = {(13,2):(660,2520),(12,3):(0,2156),(11,4):(552,2064),(10,5):(508,2336),(9,6):(520,2112),(8,7):(560,2184),
           (12,2,1):(0,0),(11,3,1):(2796,0),(11,2,2):(1320,1376),(10,4,1):(92,0),(10,3,2):(1320,1168),(9,5,1):(2540,0),
           (9,4,2):(1320,1152),(9,3,3):(2564,384),(8,6,1):(104,0),(8,5,2):(1320,1248),(8,4,3):(1472,936),(7,7,1):(2450,0),
           (7,6,2):(1320,1232),(7,5,3):(2438,448),(7,4,4):(1472,1008),(6,6,3):(1664,968),(6,5,4):(1472,1056),(5,5,5):(2444,512),
           (15,):(0,0),(14,1):(0,0)}
diff = {p: (rows15[p], printed[p]) for p in printed if rows15[p] != printed[p]}
print('   rows that differ from T15\'s printed table (mine, printed):', diff)

# ---- Lemma L173
i173 = 4448 + 136
print('L173 (i): 4448 + 136 =', i173, '; (ii): max(17394 + %d, 2*15344) =' % i173, max(17394 + i173, 2 * 15344),
      '; row (17,3):', max(17394 + i173, 2 * 15344) + 2178)

# ---- Lemma L155: K by 3-split with kinds; C; the order of the two levels
N15, B15, II15, III15 = 1202, 4654, mII, mIII
II13_3, II13_o = 2 * comb(13, 7), 34       # 3-split (13,1,1): II of sum +-3, others; III empty
cases = {}
# K (3,1,1): kind N (2 signings, v < jK), kind II (6 signings of sum 3w, v = jK)
cases['K (3,1,1), jK < jC'] = 8 * N15
cases['K (3,1,1), jK = jC'] = 2 * N15 + max(3 * II13_3 + 6 * II13_o, 6 * II15)
cases['K (3,1,1), jK > jC'] = 2 * B15 + 6 * III15
# K (3,2): kind N (2, v < jK), kind III (4, v > jK)
cases['K (3,2), jK >= jC'] = 2 * B15 + 4 * III15
cases['K (3,2), jK < jC'] = 2 * N15 + 4 * B15
cases['K other'] = 2 * B15
print('L155 cases:', cases, '; largest', max(cases.values()), '; row (15,5):', max(cases.values()) + 2178)

# ---- Lemma S8's table (T16) and N1's Theorem 5 (signings of 1024)
S8 = {(8,): [(0, 70)], (7, 1): [(0, 70)], (4, 4): [(0, 70)], (5, 2, 1): [(0, 70)],
      (6, 2): [(4, 40)], (5, 3): [(8, 6)], (6, 1, 1): [(k, 8 - k) for k in range(0, 9)],
      (4, 3, 1): [(6, 0)], (4, 2, 2): [(8, 24)], (3, 3, 2): [(6, 4)]}
assert set(S8) == set(splits(8))
T5 = {(10,): 2, (9, 1): 2, (8, 2): 18, (7, 3): 38, (6, 4): 14, (5, 5): 34, (8, 1, 1): 28, (7, 2, 1): 2, (6, 3, 1): 26,
      (5, 4, 1): 22, (6, 2, 2): 40, (5, 3, 2): 30, (4, 4, 2): 34, (4, 3, 3): 38}
assert set(T5) == set(splits(10))
def mprod(p):
    r = 1
    for c in p:
        r *= b[c]
    return r

# ---- Lemma P108
best = {}
best['O_K empty'] = 40 * 70
for p, lst in S8.items():
    for (o, m) in lst:
        if o == 0:
            continue
        v = o * 292 + 40 * m + 2 * (70 - m)
        key = 'jK <= jC, K %s' % (p,)
        best[key] = max(best.get(key, 0), v)
for p in splits(10):
    if len(p) == 1:
        continue
    best['jK > jC, C %s' % (p,)] = 8 * mprod(p) + 70 * T5[p]
top = sorted(best.items(), key=lambda kv: -kv[1])
print('P108 cases:', top)
print('   largest', top[0], '; row (10,8,2) III <=', 2 * top[0][1])

# ---- Lemma P126
best = {'O_K empty': 154 * 20, 'jK <= jC': 2 * 1078 + 8 * 20 + (154 - 8) * 8}
for p in splits(12):
    if len(p) == 1:
        continue
    oc = 154
    if len(p) == 2 and all(x % 2 == 0 for x in p):
        oc = 8 + (Z(p[0]) + O[p[0]]) * (Z(p[1]) + O[p[1]]) - Z(p[0]) * Z(p[1])
    best['jK > jC, C %s (|O_C| <= %d, m_C = %d)' % (p, oc, mprod(p))] = 2 * mprod(p) + 20 * oc
top = sorted(best.items(), key=lambda kv: -kv[1])
print('P126 cases:', top)
print('   largest', top[0], '; row (12,6,2) III <=', 2 * top[0][1])

# ---- the expression of Lemma P866 (and of T16's P86 for a class of eight and one of six)
def expr(objs, ranks):
    # objs: list of (o, z, Zfull); ranks: list of ints
    k = len(objs)
    tot = 0
    for S in product([0, 1], repeat=k):
        if not any(S):
            continue
        js = max(ranks[t] for t in range(k) if S[t])
        term = 1
        for t in range(k):
            o, z, Zf = objs[t]
            if S[t]:
                term *= o
            else:
                term *= z if ranks[t] <= js else Zf
        tot += term
    return tot
optC = [(o, m, 70) for lst in S8.values() for (o, m) in lst]
opt6 = [(2, 8, 20), (0, 20, 20)]
bestv, bestat = -1, None
for C in optC:
    for K1 in opt6:
        for K2 in opt6:
            for ranks in product(range(3), repeat=3):
                v = expr([C, K1, K2], ranks)
                if v > bestv:
                    bestv, bestat = v, (C, K1, K2, ranks)
print('P866: largest value of the expression', bestv, 'at (|O|, z, Z) for C, K1, K2 and ranks', bestat)
allbest = sorted({(expr([C, K1, K2], r), C[:2], K1[:2], K2[:2], r) for C in optC for K1 in opt6 for K2 in opt6
                  for r in product(range(3), repeat=3)}, reverse=True)[:6]
print('   the six largest:', allbest)
# finer, with Lemma K6 by 3-split of the classes of six: (|O|, |Z>=|): (3,3): (2,2); (4,1,1): (2,0); (2,2,2): (2,8); (4,2): (0,12)
opt6f = [(2, 2, 20), (2, 0, 20), (2, 8, 20), (0, 12, 20), (0, 20, 20)]
print('   with K6 by 3-split (same result expected):', max(expr([C, K1, K2], r) for C in optC for K1 in opt6f for K2 in opt6f
                                                           for r in product(range(3), repeat=3)))
print('P86 (eight and six), same expression:', max(expr([C, K1], r) for C in optC for K1 in opt6 for r in product(range(2), repeat=2)))
print('   row (8,6,6): (R2) alone:', (70 + 8) * 22 * 22 - 70 * 20 * 20)

# ---- T18's P106 and P88
best = {'O_K empty': 40 * 20, 'jK <= jC': 2 * 292 + 8 * 40 + 12 * 2}
for p in splits(10):
    if len(p) > 1:
        best['C %s' % (p,)] = 2 * mprod(p) + 20 * T5[p]
print('P106: largest', max(best.items(), key=lambda kv: kv[1]))
best = {}
for p, lst in S8.items():
    for (o, m) in lst:
        best[p] = max(best.get(p, 0), 78 * o + 8 * m if o else 8 * 70)
print('P88: by 3-split of C', best, '; largest', max(best.values()))

# ---- rows of the table that the lemmas enter
def E(x, y, z):
    return sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
               for s in range(-20, 21, 2) if s != 0 and abs(s) <= min(x, y, z))
def Sp(x, y, z):
    def t(a, bb, c):
        return NP[a + bb] * NP[a + c] // 2 if (NP[a + bb] * NP[a + c]) % 2 == 0 else NP[a + bb] * NP[a + c] / 2
    def u(a, bb, c):
        return min(t(a, bb, c), NP[a + bb] * M(c), NP[a + c] * M(bb))
    tX, tY, tZ = t(x, y, z), t(y, x, z), t(z, x, y)
    uX, uY, uZ = u(x, y, z), u(y, x, z), u(z, x, y)
    return min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
rows = {(12, 6, 2): 7408, (10, 8, 2): 7008, (8, 6, 6): 5120, (10, 6, 4): 6 * 976, (8, 8, 4): 6 * 816}
for p, III in rows.items():
    e, s = E(*p), Sp(*p)
    print('row %s: E %d, II other %d, III %d, N\' 2178: %d (above 34434 by %d)' % (p, e, s, III, e + s + III + 2178, e + s + III + 2178 - 34434))
for p in [(16, 2, 2), (14, 4, 2), (12, 4, 4)]:
    e, s = E(*p), Sp(*p)
    r2 = 1
    for c in p:
        r2 *= Z(c) + O[c]
    r2 -= Z(p[0]) * Z(p[1]) * Z(p[2])
    print('row %s (Rules only): E %d, II other %d, III %d, N\' 2178: %d (above 34434 by %d)' % (p, e, s, r2, e + s + r2 + 2178, e + s + r2 + 2178 - 34434))
print('PP(17,3) with os(17) = 17394:', 17394 * 2 - 0, '; PP(15,5):', 4654 * 8 - (4654 - 4384) * (8 - 2) // 2)
