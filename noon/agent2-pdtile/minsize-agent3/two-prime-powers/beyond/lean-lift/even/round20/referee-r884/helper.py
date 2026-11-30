# the list of Lemma P88+ from T16's Lemma S8 as it stands (|O| bound, M bound), and t20b's list
S8 = {(6,2): (4, 40), (5,3): (8, 6), (6,1,1): None, (4,3,1): (6, 0), (4,2,2): (8, 24), (3,3,2): (6, 4)}
print('T18 for (4,2,2):', 78 * 8 + 8 * 24)
for sp, v in S8.items():
    if sp == (4,2,2): continue
    if v is None: print(sp, max(78 * o + 8 * (8 - o) for o in range(9)))
    else: print(sp, 78 * v[0] + 8 * v[1])
print('O_C empty:', 8 * 70)
print('(4,2,2), j_C < j_K:', 0 + 8 * 24 + 70 * 8, ' (4,2,2), j_C = j_K, O_K not empty:', 64 + 8 * 24 + 8 * 40, ' O_K empty:', 8 * 70)
print('row: 6 * 752 =', 6 * 752, ' 6 * 816 =', 6 * 816)
# t20b: 8 m_C + 70 |O_C|, m_C the product of the numbers of bad signings of the classes: b(1..6) = 0, 2, 2, 6, 8, 22
b = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 0}
O = {(4,2,2): 8, (5,3): 8, (6,2): 4, (6,1,1): 8, (3,3,2): 6, (4,3,1): 6, (4,4): 0, (7,1): 0, (5,2,1): 0}
for sp, o in O.items():
    m = 1
    for c in sp: m *= b[c]
    print('t20b', sp, 8 * m + 70 * o)
# equal levels, both O not empty, by S8's table: |O_C||O_K| + M_C|O_K| + |O_C|M_K
tab = {(6,2): [(4, 40)], (5,3): [(8, 6)], (6,1,1): [(o, 8 - o) for o in range(1, 9)], (4,3,1): [(6, 0)], (4,2,2): [(8, 24)], (3,3,2): [(6, 4)]}
best = max((oc * ok + mc * ok + oc * mk, a, b_) for a in tab for b_ in tab for (oc, mc) in tab[a] for (ok, mk) in tab[b_])
print('equal levels, both O not empty, largest of |O_C||O_K| + M_C|O_K| + |O_C|M_K:', best)
# what each heavy list would need for the row to have 33456 (S' + N' <= 2288)
for L, nb in [((6,4,4,4,2), 2048), ((6,6,4,2,2), 1928), ((8,4,4,2,2), 1920), ((8,6,2,2,2), 1808), ((10,4,2,2,2), 1904), ((12,2,2,2,2), 1842), ((12,2,2,2,2), 1840)]:
    print('needed', L, 'N\' <=', nb, ': S\' <=', 2288 - nb)
print('not heavy: N\' <= 2076 or 1906: S\' <=', 2288 - 2076, 2288 - 1906, '; with S\' <= 800: N\' <=', 2288 - 800)
print(26656 + 4512 + 2288, 26656 + 4512 + 2288 + 184756, 34044 - 33456, 34016 - 33456, 219190 - 218212, 33456 - 33418)
print('with 552 in case (iii) and 656 when N_5(X u Y) is not empty outside it:', 8 * 78 + 32, 96 + 8 * 57, 96 + 8 * 80, 8 * 96 + 32, 8 * 118 + 32, 8 * 136 + 32)
