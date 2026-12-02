# Referee: the case lists of Lemma P1210 (i), (ii), (iii), Remark 9 and the row, from the text's formulas and from
# the tables typed by the referee from the sources (reflib.py).
from reflib import B, O12, O10, M10, M12

def m_of(s):
    if len(s) == 1:
        return 0
    m = 1
    for c in s:
        m *= B[c]
    return m

assert len(O12) == 19 and len(O10) == 14 and len(M10) == 14 and len(M12) == 19
assert all(sum(s) == 12 for s in O12) and all(sum(s) == 10 for s in O10)
print("largest m(C) over the 3-splits of twelve:", max(m_of(s) for s in O12), "(must be < 1078)")
print("largest o_12:", max(O12.values()), " largest o_10:", max(O10.values()), " largest M_10:", max(M10.values()),
      " largest M_12:", max(M12.values()))

case_i = {s: 38 * m_of(s) + 2 * 1078 + 252 * O12[s] for s in O12}
case_ii = {s: 1078 * O10[s] + 146 * M10[s] + 2016 for s in O10}
print("(i) by s_C:", sorted(case_i.items(), key=lambda t: -t[1]))
print("(ii) by s_K:", sorted(case_ii.items(), key=lambda t: -t[1]))

def case_iii(sc, sk):
    y = min(8, O12[sc]); x = min(2, O10[sk])
    return O12[sc] * O10[sk] + (O12[sc] - y) * M10[sk] + 252 * y + (O10[sk] - x) * M12[sc] + 924 * x

fin_c = [s for s in O12 if len(s) > 1]
fin_k = [s for s in O10 if len(s) > 1]
print("pairs of 3-splits with a split level:", len(fin_c), "x", len(fin_k))
iii = {(sc, sk): case_iii(sc, sk) for sc in fin_c for sk in fin_k}
iii_min = {k: min(v, case_ii[k[1]]) for k, v in iii.items()}
top = sorted(iii_min.items(), key=lambda t: -t[1])[:8]
print("(iii): the smaller of the formula and of (ii), the largest:", top)
print("(iii): the formula alone, the largest:", sorted(iii.items(), key=lambda t: -t[1])[:6])
print("(iii): pairs of 3-splits where the formula is ABOVE the number of (ii):",
      [(k, v, case_ii[k[1]]) for k, v in iii.items() if v > case_ii[k[1]]])

r9 = 30 * 932 + 10 * 1078 + 146 * 80 + 2016
print("Remark 9:", r9)
lemma = max(max(case_i.values()), max(case_ii.values()))
print("the lemma's number:", lemma)
ii_wo = max(v for s, v in case_ii.items() if s != (6, 2, 2))
lemma9 = max(max(case_i.values()), ii_wo, r9, max(iii_min.values()))
print("with Remark 9: (i) max", max(case_i.values()), "; (ii) without (6,2,2):", ii_wo, "; Remark 9:", r9,
      "; equal levels:", max(iii_min.values()), "; the largest:", lemma9)
E = 332640; S = 16096; NP = 30928
print("row (12,10,2):", E + S + 2 * lemma + NP, " 501954 less that:", 501954 - (E + S + 2 * lemma + NP))
print("row with Remark 9:", E + S + 2 * lemma9 + NP, " III:", 2 * lemma9)
from math import comb
print("E:", 2 * comb(12, 7) * comb(10, 6), " S':", 34 * 252 + 8 * 924 + 34 * 8 // 2, " the row allows pairs:",
      (501954 - E - S - NP) // 2)
# with the sharper numbers that this referee argues for (unread): (8,2,2) 280, (7,3,2) 40, single-element splits 0
M12s = dict(M12); M12s[(8, 2, 2)] = 280; M12s[(7, 3, 2)] = 40; M12s[(10, 1, 1)] = 0; M12s[(8, 3, 1)] = 0; M12s[(6, 5, 1)] = 0
def case_iii_s(sc, sk):
    y = min(8, O12[sc]); x = min(2, O10[sk])
    return O12[sc] * O10[sk] + (O12[sc] - y) * M10[sk] + 252 * y + (O10[sk] - x) * M12s[sc] + 924 * x
iiis = {(sc, sk): min(case_iii_s(sc, sk), case_ii[sk]) for sc in fin_c for sk in fin_k}
print("(iii) with the referee's smaller numbers, the largest:", sorted(iiis.items(), key=lambda t: -t[1])[:4])

# assertions of the numbers of the text (Statements 4 and 9)
assert case_i[(8, 2, 2)] == 52820 and case_i[(6, 4, 2)] == 50492 and case_i[(7, 5)] == 48972 and case_i[(10, 2)] == 47532 and case_i[(4, 4, 4)] == 45140
assert sorted(case_i.values())[-6] == 43732
assert case_ii[(6, 2, 2)] == 56816 and case_ii[(4, 4, 2)] == 49180 and case_ii[(4, 3, 3)] == 48236 and case_ii[(7, 3)] == 47068 and case_ii[(5, 5)] == 43632 and case_ii[(8, 2)] == 41860
assert sorted(case_ii.values())[-7] == 37860
assert iii_min[((10, 2), (6, 2, 2))] == 33416 == max(iii_min.values()) and iii_min[((8, 2, 2), (6, 2, 2))] == 32420
assert r9 == 52436 and lemma == 56816 and lemma9 == 52820
assert E + S + 2 * lemma + NP == 493296 and E + S + 2 * lemma9 + NP == 485304 and 2 * lemma9 == 105640
# the referee's clause for j_K < j_C (T22's proof of Lemma P1010 with the classes exchanged)
mirror = {s: 924 * O10[s] + 146 * m_of(s) + 2336 for s in O10 if len(s) > 1}
print("the referee's clause for j_K < j_C, by s_K:", sorted(mirror.items(), key=lambda t: -t[1]))
both = {s: min(mirror[s], case_ii[s]) for s in mirror}
print("   the smaller of it and of (ii), by s_K:", sorted(both.items(), key=lambda t: -t[1]))
lem2 = max(max(case_i.values()), max(both.values()), max(iii_min.values()), case_ii[(10,)])
print("   the lemma's number with it, without Remark 9:", lem2, "; the row:", E + S + 2 * lem2 + NP)
assert mirror[(6, 2, 2)] == 52144 and lem2 == 52820
print("without the step of T22's Remark P1010': (8,2,2) in (i):", 40 * m_of((8, 2, 2)) + 2 * 1078 + 252 * O12[(8, 2, 2)])
print("all assertions of lists_ref.py passed")
