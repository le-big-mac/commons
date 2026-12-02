# what the rows of Theorem 7 read with other numbers that stand in the row texts and in T20 (tables copy)
E = {(16,2,2): 22880, (10,6,4): 26640, (12,4,4): 26334, (8,8,4): 26656, (8,6,6): 27232, (12,6,2): 23760, (14,4,2): 24024, (10,8,2): 23520}
print('(10,6,4) with S 738 (R1064 Lemma B):', E[(10,6,4)] + 738 + 4968, '; 724 (Lemma B+):', E[(10,6,4)] + 724 + 4968, '; 672 (given N14\'):', E[(10,6,4)] + 672 + 4968)
print('(10,6,4) with S 884 (T20 before the mark):', E[(10,6,4)] + 884 + 4968)
print('(12,4,4) with S 708 (Theorem R1244 (ii) in the text on (10,6,4)):', E[(12,4,4)] + 708 + 5256, '; 600 (R1244 Lemma W16, given N16\'):', E[(12,4,4)] + 600 + 5256, '; 584:', E[(12,4,4)] + 584 + 5256)
print('(8,8,4) with S 976 (R884 Lemma G884 (i)):', E[(8,8,4)] + 976 + 4512, '; 800 (ii):', E[(8,8,4)] + 800 + 4512)
print('(8,8,4) with III 4896 (T20 dagger, without P88\'):', E[(8,8,4)] + 1120 + 4896)
print('(10,8,2) with S 1080:', E[(10,8,2)] + 1080 + 7008)
print('(16,2,2) with S 544 (R16a I20 (b), IF read for Z):', E[(16,2,2)] + 544 + 8904, '; 578:', E[(16,2,2)] + 578 + 8904)
print('(17,3) without L173:', 34788, '; (15,5) without L155:', 36422)
tree = {(8,6,6): 31776, (16,2,2): 31712, (10,6,4): 31584, (12,4,4): 31518, (8,8,4): 31168, (14,4,2): 30888, (12,6,2): 29904, (10,8,2): 29384}
EIII = {(8,6,6): 31776, (16,2,2): 31712, (10,6,4): 31608, (12,4,4): 31590, (8,8,4): 31168, (14,4,2): 31392, (12,6,2): 31168, (10,8,2): 30528}
for s in tree:
    print(s, 'tree', tree[s], 'E + III', EIII[s], 'difference', EIII[s] - tree[s], 'tree above the bound:', tree[s] > EIII[s])
# Proposition 4's number by row: the largest 2*m(F)*m(F') over the placements that the shape allows
from itertools import product
def best(split):
    out = 0
    for i3 in range(3):                      # the class K_3 that holds the eight single elements
        k = list(split)
        if k[i3] < 8: continue
        rest = [k[t] - (8 if t == i3 else 2) for t in range(3)]   # room for F and F' in each class
        if min(rest) < 0: continue
        # F as a vector (f1,f2,f3) with sum 4, F' the rest
        for f in product(range(5), repeat=3):
            if sum(f) != 4: continue
            g = [rest[t] - f[t] for t in range(3)]
            if min(g) < 0 or sum(g) != 4: continue
            def m(v):
                v = sorted(v, reverse=True)
                return 6 if v == [4,0,0] else 4 if v == [2,2,0] else 0
            out = max(out, 2 * m(f) * m(g))
    return out
for s in tree:
    print(s, 'largest 2 m(F) m(F\') that the shape of Proposition 4 allows:', best(s))
