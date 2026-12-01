# Referee's own case lists for Lemmas P146, P128, M10/P1010 of T22, from the proofs' rules (not from the author's code).
from math import comb
b = {1:0,2:2,3:2,4:6,5:8,6:22,7:28,8:78,9:96,10:292,11:344,12:1078,13:1260,14:4046}
Z = lambda r: comb(r, r//2) if r % 2 == 0 else 0
O = lambda r: b[r] - Z(r)
NP = {2:0,4:0,6:0,8:0,10:2,12:8,14:34,16:136,18:544,20:2178}
def splits(m):
    out = [(m,)]
    for a in range(m-1, 0, -1):
        c = m - a
        if a >= c: out.append((a, c))
    for a in range(m, 0, -1):
        for c in range(a, 0, -1):
            e = m - a - c
            if 1 <= e <= c: out.append((a, c, e))
    return out
def mprod(s):
    if len(s) == 1: return 0
    p = 1
    for r in s: p *= b[r]
    return p
def oc_bound(s, m):
    # |O_C| by the proof: N' + (R2) for two classes of even sizes; O(m) otherwise
    if len(s) == 2 and s[0] % 2 == 0 and s[1] % 2 == 0:
        a, c = s
        return NP[m] + (Z(a)+O(a))*(Z(c)+O(c)) - Z(a)*Z(c)
    return O(m)
print("O:", {r: O(r) for r in range(2, 15, 2)})
# ---------------- P146
m = 14
case1 = O(14) * Z(6)
case2 = 2*b[14] + 8*O(14) + (Z(6)-8)*NP[14]
lst = []
for s in splits(14):
    if len(s) == 1: continue
    lst.append((2*mprod(s) + Z(6)*oc_bound(s, 14), s, mprod(s), oc_bound(s, 14)))
lst.sort(reverse=True)
print("P146: case O_K empty", case1, "; case j_K<=j_C", case2, "; case j_K>j_C by 3-split of C:")
for x in lst: print("   ", x)
p146 = max(case1, case2, lst[0][0]); print("P146 max", p146)
E = lambda x, y, z: sum(comb(x,(x+s)//2)*comb(y,(y+s)//2)*comb(z,(z+s)//2) for s in range(-min(x,y,z), min(x,y,z)+1, 2) if s != 0)
print("row (14,6,2): E", E(14,6,2), "III", 2*p146, "need pairs <=", (131498 - E(14,6,2) - 2720 - 8206)//2, "row", E(14,6,2)+2720+2*p146+8206)
# ---------------- P128
S8 = {(6,2):(4,40),(5,3):(8,6),(4,3,1):(6,0),(4,2,2):(8,24),(3,3,2):(6,4)}
case1 = O(12)*Z(8)
c2 = []
for s,(o,M) in S8.items():
    c2.append((o*b[12] + O(12)*M + NP[12]*(Z(8)-M), s))
# (6,1,1): |O|+M<=8
c2.append((max(o*b[12] + O(12)*(8-o) + NP[12]*(Z(8)-(8-o)) for o in range(1, 9)), (6,1,1)))
c2.sort(reverse=True)
lst = []
for s in splits(12):
    if len(s) == 1: continue
    lst.append((8*mprod(s) + Z(8)*oc_bound(s, 12), s, mprod(s), oc_bound(s, 12)))
lst.sort(reverse=True)
print("P128: case O_K empty", case1, "; case j_K<=j_C by 3-split of K:", c2)
print("  case j_K>j_C by 3-split of C:")
for x in lst: print("   ", x)
p128 = max(case1, c2[0][0], lst[0][0]); print("P128 max", p128)
print("row (12,8,2): E", E(12,8,2), "III", 2*p128, "need pairs <=", (131498 - E(12,8,2) - 4262 - 8206)//2, "row", E(12,8,2)+4262+2*p128+8206)
# sharper variant: use |O_K| by 3-split of K in type A of case j_K>j_C (max |O_K| = 8 anyway)
# ---------------- M10 / P1010
T5 = {(10,):2,(9,1):2,(8,2):18,(7,3):38,(6,4):14,(5,5):34,(8,1,1):28,(7,2,1):2,(6,3,1):26,(5,4,1):22,(6,2,2):40,(5,3,2):30,(4,4,2):34,(4,3,3):38}
M10 = {(10,):0,(9,1):0,(8,2):140,(7,3):28,(6,4):120,(5,5):34,(8,1,1):26,(7,2,1):0,(6,3,1):24,(5,4,1):0,(6,2,2):80,(5,3,2):24,(4,4,2):72,(4,3,3):36}
assert set(T5) == set(splits(10)) == set(M10), (sorted(T5), sorted(splits(10)))
# my own derivation of the M10 numbers from the proof's rules
mine = {}
mine[(10,)] = 0; mine[(9,1)] = 0
mine[(8,2)] = Z(8)*Z(2); mine[(6,4)] = Z(6)*Z(4)
mine[(7,3)] = b[7]
mine[(5,5)] = 2 + b[5]*b[5]//2
mine[(8,1,1)] = 26; mine[(7,2,1)] = 0; mine[(6,3,1)] = 2*3*4; mine[(5,4,1)] = 0
mine[(6,2,2)] = Z(6)*Z(2)*Z(2); mine[(4,4,2)] = Z(4)*Z(4)*Z(2)
mine[(5,3,2)] = 2*4 + 2*b[5]
mine[(4,3,3)] = 8*3 + Z(4)*2
print("M10 mine == text:", mine == M10, {k:(mine[k], M10[k]) for k in M10 if mine[k] != M10[k]})
caseinf = 2*b[10] + 2*Z(10)
l1 = sorted(((40*mprod(s) + 2*b[10] + Z(10)*T5[s], s) for s in splits(10) if len(s) > 1), reverse=True)
l1sharp = sorted((((T5[s] and 38)*mprod(s) + 2*b[10] + Z(10)*T5[s], s) for s in splits(10) if len(s) > 1), reverse=True)
print("P1010: case both infinite", caseinf)
print("  case j_C<j_K by 3-split of C:", l1)
l2 = []
for s in splits(10):
    if len(s) == 1: continue
    for t in splits(10):
        if len(t) == 1 or t < s: continue
        v = T5[s]*T5[t] + T5[s]*M10[t] + 2*(Z(10)-M10[t]) + T5[t]*M10[s] + 2*(Z(10)-M10[s])
        l2.append((v, s, t))
l2.sort(reverse=True)
print("  case equal levels, top:", l2[:6], "number of unordered pairs of 3-splits", len(l2))
p1010 = max(caseinf, l1[0][0], l2[0][0]); print("P1010 max", p1010)
print("row (10,10,2): E", E(10,10,2), "III", 2*p1010, "need pairs <=", (131498 - E(10,10,2) - 4064 - 8206)//2, "row", E(10,10,2)+4064+2*p1010+8206)
assert (p146, p128, p1010) == (14616, 13276, 14184)
