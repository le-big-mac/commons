# Referee j18a: sums of my own (item E and the footing): how the three lemmas' numbers move with the values
# for fewer elements, by the proofs of Lemmas P106, P88, L153 (a) as they are written in T18's final text,
# and T15's Remark S' (second table, row (5,5,5)).  Every string that I take a number from is asserted to stand.
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
T18 = flat("round19/t18/result.final.md"); T15 = flat("fifteen/t15/result.final.md"); T16 = flat("seventeen/t16/result.final.md")
CL = 8984
# --- Lemma P106: the case list of its proof
for s in ["(6,2,2): 2·22·2·2 + 20·40 = 176 + 800 = 976", "(7,3): 2·28·2 + 20·38 = 872", "(4,4,2): 2·6·6·2 + 20·34 = 824",
          "(5,5): 2·8·8 + 20·34 = 808", "(4,3,3): 2·6·2·2 + 20·38 = 808", "(8,2): 2·78·2 + 20·18 = 672", "(5,3,2): 2·8·2·2 + 20·30 = 664",
          "(6,4): 2·22·6 + 20·14 = 544", "type B at most 8·40 + 12·2 = 344. Together 928", "O_K = ∅: only type B, at most 40·20 = 800",
          "6300 + 160 + 1952 + 544 = **8956**", "β(2), …, β(8) and β(10) (2, 2, 6, 8, 22, 28, 78 and 292 bad signings)"]:
    assert s in T18, s
def p106(b, o10):   # b[r] = bad signings allowed for r elements; o10[split] = N1's Theorem 5 number
    Z6 = 20
    c = {}
    c["O_K empty"] = max(o10.values()) * Z6
    c["j_K <= j_C"] = 2 * b[10] + 8 * max(o10.values()) + 12 * 2
    spl = {(6,2,2): b[6]*b[2]*b[2], (7,3): b[7]*b[3], (4,4,2): b[4]*b[4]*b[2], (5,5): b[5]*b[5], (4,3,3): b[4]*b[3]*b[3],
           (8,2): b[8]*b[2], (5,3,2): b[5]*b[3]*b[2], (6,4): b[6]*b[4], (9,1): 0, (8,1,1): 0, (7,2,1): 0, (6,3,1): 0, (5,4,1): 0}
    for s, m in spl.items(): c[s] = 2 * m + Z6 * o10[s]
    return max(c.values()), c
b0 = {2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 10: 292}
o0 = {(10,): 2, (9,1): 2, (8,2): 18, (7,3): 38, (6,4): 14, (5,5): 34, (8,1,1): 28, (7,2,1): 2, (6,3,1): 26, (5,4,1): 22, (6,2,2): 40, (5,3,2): 30, (4,4,2): 34, (4,3,3): 38}
m0, c0 = p106(b0, o0)
assert m0 == 976 and c0[(6,2,2)] == 976 and c0[(7,3)] == 872 and c0[(8,1,1)] == 560 and c0[(9,1)] == 40
row = lambda pairs: 6300 + 160 + 2 * pairs + 544
assert row(976) == 8956 and row(990) <= CL < row(991)
print("P106 formed again from the case list of its proof: largest", m0, "at (6,2,2); the row (10,6,2):", row(m0), "; stays closed up to", 990, "pairs")
for r in (2, 3, 4, 5, 6, 7, 8, 10):
    b = dict(b0); b[r] += 2
    m, c = p106(b, o0)
    print("   with %d for %d bad signings of %d elements (the numbers of N1's Theorem 5 held): P106's number %d, the row (10,6,2) %d: %s" % (b[r], b0[r], r, m, row(m), "OPEN" if row(m) > CL else "closed"))
o = dict(o0); o[(6,2,2)] = 42
m, c = p106(b0, o)
print("   with 42 for 40 in N1's Theorem 5 at (6,2,2) (β(10) held at 292): P106's number %d, the row %d: %s" % (m, row(m), "OPEN" if row(m) > CL else "closed"))
o = dict(o0); o[(7,3)] = 40; m, c = p106(b0, o)
print("   with 40 for 38 at (7,3): P106's number %d, the row %d: %s" % (m, row(m), "OPEN" if row(m) > CL else "closed"))
# largest value of 2^6 β(6) that keeps the row closed, the others held
k = 22
while row(p106({**b0, 6: k + 2}, o0)[0]) <= CL: k += 2
print("   largest even number for six elements with the row (10,6,2) closed:", k, "(O(6) =", k - 20, ")")
# --- Lemma P88: 78·|O_C| + 8·M_C by Lemma S8's numbers
for s in ["Together at most 78·|O_C| + 8·M_C", "(4,2,2) (|O| ≤ 8, M ≤ 24): 624 + 192 = 816", "6272 + 274 + 1632 + 544 = **8722**"]:
    assert s in T18, s
row88 = lambda pairs: 6272 + 274 + 2 * pairs + 544
def p88(o8, O, M): return (70 + o8) * O + o8 * M
assert p88(8, 8, 24) == 816 and row88(816) == 8722 and row88(947) <= CL < row88(948)
print("P88 at (4,2,2): (70 + 8)·8 + 8·24 =", p88(8, 8, 24), "; row", row88(816), "; closed up to 947 pairs")
print("   with 10 for 8 as the number of bad signings outside sum 0 of eight elements (both places of the proof, M held): (70 + 10)·10 + 10·24 =", p88(10, 10, 24), ", the row (8,8,2)", row88(p88(10, 10, 24)), "OPEN" if row88(p88(10, 10, 24)) > CL else "closed")
print("   with 10 for the |O| ≤ 8 of (4,2,2) only (|O_K| ≤ 8 held): 78·10 + 8·24 =", 78 * 10 + 8 * 24, ", the row", row88(78 * 10 + 8 * 24), "OPEN" if row88(78 * 10 + 8 * 24) > CL else "closed")
# --- Lemma L153 (a) and T15's Remark S'
for s in ["b + 2o = (b + o) + o ≤ 4654 + 1236 = 5890", "Otherwise b + 2o ≤ 2(b + o) ≤ 2·4158 = 8316", "8316 + 544 = **8860**"]:
    assert s in T18, s
for s in ["| (5,5,5) | 1202 | 2444 | 512 | 4158 | 4160 |", "(1) In every row the column N can read 1202.", "*Given: Lemma S with its proof; Proposition B′; for (3) also (8.4) and T12's Lemma N12 as it stands"]:
    assert s in T15, s
assert 1202 + 2444 + 512 == 4158
room = (CL - 544 - 8316) // 2
print("L153 (a): the row (15,3) is 2·4158 + 544 = 8860; 4158 may rise by", room, "(2·%d + 544 = %d; 2·%d + 544 = %d)" % (4158 + room, 2 * (4158 + room) + 544, 4158 + room + 2, 2 * (4158 + room + 2) + 544))
print("   T15's second table, row (5,5,5): 1202 + 2444 + 512 = 4158: Proposition B′'s 1202 is a summand of the 4158; the row (15,3) needs it within", room,
      ": with 1264: 2·%d + 544 = %d; with 1266: 2·%d + 544 = %d" % (1264 + 2956, 2 * (1264 + 2956) + 544, 1266 + 2956, 2 * (1266 + 2956) + 544))
# Lemma 15s's 1236 = 1202 + 34 in the case (13,1,1)
print("   case (13,1,1): 4654 + 1236 = 5890, + 544 =", 5890 + 544)
print("RESULT ref_sums done; every string asserted stands")
