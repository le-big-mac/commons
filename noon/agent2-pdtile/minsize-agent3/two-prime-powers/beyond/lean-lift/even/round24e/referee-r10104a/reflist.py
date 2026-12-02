# Referee: every number of the case list of Lemma A1010 and of Lemma A1010+ from the three numbers.
from refpi import OST, M10, mnum, SPLITS
order = [(9,1),(8,2),(7,3),(6,4),(5,5),(8,1,1),(7,2,1),(6,3,1),(5,4,1),(6,2,2),(5,3,2),(4,4,2),(4,3,3)]
assert sorted(order) == sorted(SPLITS) and len(order) == 13
print("three numbers (o*, M, m):", {s: (OST[s], M10[s], mnum(s)) for s in order})
k1 = max((OST[a]*OST[b] + OST[a]*M10[b] + OST[b]*M10[a], a, b) for a in order for b in order)
print("K1 largest:", k1)
omax = max(OST.values()); print("largest o*:", omax)
k2 = {s: 252*OST[s] + omax*mnum(s) + 2*(OST[s] + M10[s]) for s in order}
print("K2 by 3-split of X (with o*_Y <= 38, n' <= 2):", k2)
print("K2 for (6,2,2) crude:", k2[(6,2,2)])
i = 252*30 + 80*omax + 2*(30+80); ii = 252*38 + 32*omax + 2*(38+80)
iii = {s: 252*30 + 8*M10[s] + 88*OST[s] + 2*(38+80) for s in order}
print("(i):", i, "(ii):", ii); print("(iii) by 3-split of Y:", iii)
allnum = [k1[0]] + [k2[s] for s in order if s != (6,2,2)] + [i, ii] + list(iii.values())
print("largest of the list:", max(allnum), "6 times:", 6*max(allnum), "11952 - it:", 11952 - max(allnum))
# Lemma A1010+
p73a = 252*36 + 2*(36+28); p73b = max((36*M10[s] + 56*OST[s] + 2*(36+28), s) for s in order)
iiip = 252*30 + 8*80 + 80*38 + 2*(38+80)
print("A1010+: (7,3) j_3<j_Y:", p73a, " j_3>=j_Y:", p73b, " (iii) with (6,2,2):", iiip)
plus = [k1[0]] + [k2[s] for s in order if s not in ((6,2,2),(7,3))] + [p73a, p73b[0], i, ii] + [iii[s] for s in order if s != (6,2,2)] + [iiip]
print("A1010+: largest:", max(plus), "four largest:", sorted(plus)[-4:], "6 times:", 6*max(plus))
print("row: 381600+17714+6*11780+30928 =", 381600+17714+6*11780+30928, " 501954-381600-17714-30928 =", 501954-381600-17714-30928, "= 6 *", (501954-381600-17714-30928)/6)
# the text's numbers
T_K2 = [0, 10272, 11328, 8304, 10628, 6656, 0, 6144, 5080, None, 8376, 11008, 10128]
for s, t in zip(order, T_K2):
    if t is not None: assert k2[s] == t, (s, k2[s], t)
T_III = [7796, 10324, 11188, 9812, 10884, 10292, 7796, 10100, 9556, 11780, 10452, 11188, 11252]
for s, t in zip(order, T_III): assert iii[s] == t, (s, iii[s], t)
assert (k1[0], i, ii, max(allnum), p73a, p73b[0], iiip, max(plus)) == (7524, 10820, 11028, 11780, 9200, 6064, 11476, 11476)
print("ALL NUMBERS OF THE TEXT'S LIST AGREE (asserted)")
