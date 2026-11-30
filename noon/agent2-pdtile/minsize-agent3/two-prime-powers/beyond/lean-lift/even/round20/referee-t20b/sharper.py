# Referee's numbers for section E of the report (its own, unrefereed).
from math import comb
b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292}
def mprod(p):
    r = 1
    for c in p:
        r *= b[c]
    return r
# Lemma S8 (statement): |O| and M by 3-split of eight elements; M <= 70 where the statement gives none (O empty)
S8 = {(8,): [(0, 70)], (7, 1): [(0, 70)], (4, 4): [(0, 70)], (5, 2, 1): [(0, 70)],
      (6, 2): [(4, 40)], (5, 3): [(8, 6)], (6, 1, 1): [(k, 8 - k) for k in range(0, 9)],
      (4, 3, 1): [(6, 0)], (4, 2, 2): [(8, 24)], (3, 3, 2): [(6, 4)]}
omax = {p: max(o for o, m in lst) for p, lst in S8.items()}
# P88': case j_C < j_K: 8 m_C + 70 |O_C|
c2 = {p: 8 * mprod(p) + 70 * omax[p] for p in S8 if p != (8,)}
print("P88' case j_C < j_K, by 3-split of C (8 m_C + 70 |O_C|):", sorted(c2.items(), key=lambda kv: -kv[1]))
# case j_C = j_K: o1 o2 + m1 o2 + o1 m2
best = (-1, None)
for p, l1 in S8.items():
    for q, l2 in S8.items():
        for (o1, m1) in l1:
            for (o2, m2) in l2:
                v = o1 * o2 + m1 * o2 + o1 * m2
                if v > best[0]:
                    best = (v, (p, (o1, m1), q, (o2, m2)))
print("P88' case j_C = j_K: largest", best)
best2 = max((o1 * o2 + m1 * o2 + o1 * m2, p, q) for p, l1 in S8.items() for q, l2 in S8.items()
            for (o1, m1) in l1 for (o2, m2) in l2 if o1 and o2)
print("   with both O nonempty: largest", best2)
P88s = max(max(c2.values()), best[0])
print("P88' =", P88s, '; III of the row (8,8,4) <=', 6 * P88s)
E = 26656
print('row (8,8,4): under H: %d + %d + %d + 2178 = %d' % (E, (128 * 8 + 128 * 8 + 64) // 2, 6 * P88s, E + 1056 + 6 * P88s + 2178))
print('   under H with |N\'(X u Y)| > 128: S\' <= 136*6/2 + 136*6/2 + 32 =', 408 + 408 + 32)
print('   outside H: %d + 1120 + %d + 2076 = %d; closes while N\' <= %d outside H' % (E, 6 * P88s, E + 1120 + 6 * P88s + 2076, 34434 - E - 1120 - 6 * P88s))
# P106': the case C (6,2,2), O_K nonempty, j_K > j_C
cases = {'j6 > jK': 2 * 4 * 22 + 32 * 20 + 8 * 8, 'j6 = jK': 2 * 4 * 20 + 32 * 20 + 8 * 8,
         'j6 < jK, O6 nonempty': 2 * 4 * 10 + 32 * 20 + 8 * 20, 'j6 < jK, O6 empty': 2 * 4 * 20 + 32 * 20}
print("P106' case C (6,2,2):", cases, '; largest', max(cases.values()))
T5 = {(9, 1): 2, (8, 2): 18, (7, 3): 38, (6, 4): 14, (5, 5): 34, (8, 1, 1): 28, (7, 2, 1): 2, (6, 3, 1): 26,
      (5, 4, 1): 22, (5, 3, 2): 30, (4, 4, 2): 34, (4, 3, 3): 38}
others = {p: 2 * mprod(p) + 20 * o for p, o in T5.items()}
P106s = max(max(cases.values()), max(others.values()), 800, 2 * 292 + 8 * 40 + 12 * 2)
print("   other 3-splits:", sorted(others.items(), key=lambda kv: -kv[1])[:4], "; O_K empty 800; j_K <= j_C", 2 * 292 + 8 * 40 + 12 * 2)
print("P106' =", P106s, '; row (10,6,4): 26640 + 884 + %d + 2178 = %d; then the largest row is (16,2,2) with 35538: %d'
      % (6 * P106s, 26640 + 884 + 6 * P106s + 2178, 184756 + 35538))
# (17,3) by the level: 2 |W|
print('(17,3) by the level: 2*max(4448, 10398, 9308) =', 2 * max(4448, 10398, 9308), '; (15,1,1): 12870 + 2*136 =', 12870 + 272)
