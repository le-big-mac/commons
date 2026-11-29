# Fills brief-referee-TEMPLATE.md into the three referee briefs of the round "nine".
import io, sys
T = io.open('brief-referee-TEMPLATE.md', encoding='utf-8').read()

def fill(folder, role, what, claims, attack, forbid, extra_below, partC):
    s = T
    s = s.replace('nine/referee-@@R@@/', 'nine/referee-%s/' % folder)
    s = s.replace('@@R@@', role)
    s = s.replace('@@WHAT@@', what)
    s = s.replace('@@CLAIMS@@', claims)
    s = s.replace('@@ATTACK@@', attack)
    s = s.replace('@@FORBID@@', forbid)
    old_below = "Known from below: {0, 0, 0, 1, 2, 3, 39, 75, 90} on Z_105 has 96 bad signings of 512, so β(9) ≥ 3/16."
    assert old_below in s
    s = s.replace(old_below, old_below + extra_below)
    if partC:
        i = s.index('**C. The statements against exact counts**')
        j = s.index('**D. If the text reduces')
        s = s[:i] + partC + '\n' + s[j:]
    assert '@@' not in s
    return s

BELOW_10_11 = (" [2, 9, 15, 18, 20, 21, 22, 31, 33, 39] on Z_45 has 292 bad signings of 1024, so β(10) ≥ 73/256."
               " {0, 1, 2, 3, 315, 390, 525, 735, 774, 930, 945} on Z_1155 has 344 bad signings of 2048, so β(11) ≥ 43/256.")

# ---------- RA: N1, nine and eleven ----------
ra = fill(
 'n1a', 'n1',
 "It claims two exact values at once, β(9) = 3/16 and β(11) = 43/256, where the best proved bounds until this morning were 25/128 and 235/1024: an exact value has no room for a slip, and a text that settles two in fifty-seven minutes has earned suspicion.",
 "β(9) = 3/16 (Theorem 1) with the list of the multisets that attain it (Theorem 2: exactly 96 bad signings if and only if three patterns hold; every other multiset at most 94), and β(11) = 43/256 (Theorems 3 and 4), from its Lemmas 1 to 7. **Your part is the nine and eleven elements:** in §1 and §2 everything up to and including the proof of Theorem 4 (Lemmas 1 to 7, Theorems 1 to 4), the tests of nine, six and eleven elements in §3, and §4 to §7 as far as they concern these. The ten-element part (Lemmas T, S, N, Theorem 5) has a referee of its own who works at the same time; you need not read it.",
 """1. **Lemma 7** (eleven elements; a signing bad at 3^j·5^k·7^l): its case (2) (the splitting x = x_3·x_5 and the passage to "bad at 5^k for A") and its case (3); is the list of cases j < j_0, j = j_0, j > j_0 used correctly when the split level j_0 is that of B and the multiset under study is A?
2. **Lemma 3**: every bound comes from the third text's Proposition 5 through a program (`tables.py`). Is Proposition 5, AS IT STANDS in `quarter/three/result.md`, a statement about every structure the lemma applies it to: groups with R ≥ 2 elements outside, a level of 5 with two full groups (eleven elements), structures without a single element? Is the author's own bound for ((3,2,2,2,2); 0) proved? Is "P(L_5) ≤ 9 unless …" (and each "unless" of the lemma) the true second-largest value of the table?
3. **Lemma 1**: the third text's Proposition 3 STATES only the largest term (E3(9) = 35/256). The author uses "the term of the multiset's own 3-split", which it says the PROOF there gives. Does it? Read that proof: the induction for one occupied class, the use of E3(r) for the classes, and whether the term is that of the FIRST split.
4. **Lemma 2** (the cover) and the definition of L_5 as the event of the FIRST live level of 5: is Remark 6.1 of the third text exactly the statement needed to drop the deeper level, for nine and for eleven elements?
5. **Lemma 4**, steps (1) to (3): the use of the step-down (F2) for a composite divisor 5^i·3^j; the parity argument of step (3); and whether hypothesis (b) as worded ("some level i of 5 has structure (…; 0)") is what Theorems 1 and 3 need ("the first live level of 5").
6. **Theorems 2 and 4** (the "if and only if", "at most 94 otherwise", "in particular 105 | n", "in particular 1155 | n"): they use every bound of Lemma 3 for the structures that are not on top, and the sentence "how the three patterns lie across each other does not matter".
7. **The tests of eleven elements** are thinner than those of nine (nothing exhaustive, few moduli with the prime 11): make your own.""",
 "`/home/agent3/lean/lift-check/even/nine/n2/`, `nine/referee-n1b/`, `nine/referee-n2/`, `nine/mine/`, nor the files `nine/report-n1.md`, `nine/report-n2.md`",
 BELOW_10_11,
 "**C. The statements against exact counts**, with a program of your own from the definition (all signings of the whole multiset, exact arithmetic), on multisets that can break them: every multiset of nine elements that you can reach on small moduli (say how you chose them and how many, by modulus and by kind), multisets of eleven elements built to break Lemma 7, Lemma 3 (b) and Theorem 4, and searches aimed at 98 or more bad signings of 512 for nine elements and at 346 or more of 2048 for eleven. Any nine-element multiset on an odd modulus with more than 96 bad signings, or eleven-element one with more than 344, is a refutation: report it at once."
)

# ---------- RB: N1, ten ----------
rb = fill(
 'n1b', 'n1',
 "Besides two exact values for nine and eleven elements it claims β(10) = 73/256, where the best proved bound until this morning was 83/256; by its author's own account this part was \"written last and fastest\", with fourteen cases done by hand.",
 "β(10) = 73/256 (Theorem 5), with a table of bounds by the 3-split of the multiset, from its Lemma T (\"the 3-tree first\"), Lemma S ((S2) to (S9): few elements on moduli prime to 3) and Lemma N (ten elements, moduli prime to 3). **Your part is the ten elements:** the words before Lemma T, Lemmas T, S and N, Theorem 5 with their proofs, the tests of ten elements and of Lemma S in §3, and §4 to §7 as far as they concern these; and, because (S9) and (S7) use them, Lemma 3 (a) of the first part with its proof and the third text's Proposition 5 as it stands. The nine- and eleven-element part (Lemmas 1 to 7, Theorems 1 to 4) has a referee of its own who works at the same time; you need not referee it.",
 """1. **Theorem 5, the split (5,5)**: the argument that only one of the two mixed orders ("X on C, L on C′" and "L on C, X on C′") can occur for a given multiset; then the other splits where the proof is not sharp against the author's tests: (7,3), (6,3,1), (5,3,2), (4,3,3). For (5,3,2) only the last three test runs asserted the number of the text.
2. **Lemma N and (S8), (S9)**: the lists of structures of 5 and of 7 there were made by hand. Make the lists by program (every way the ten, eight, nine elements can lie at a live level: sizes of a full group, elements outside, a second full group) and find the structure that is missing.
3. **Fact (γ)** ("negating one class maps the event onto itself and exchanges sum 0 with sum ±6"): for each split where it is used, is the event that is halved really closed under negating one class, and is the part inside F_0(B) really removed from what is being counted?
4. **Lemma T**: the third case (the groups at level j of the class C_t are groups of B: needs j − 1 ≥ j_0), the second case with an EMPTY class, and the sentence "Bad(B) = F_0(B) ∪ N′(B) ∪ II(B) ∪ III(B)"; then, in Theorem 5, every place where a signing of II or III is turned into a signing of a smaller multiset "bad at e" (Lemma G (i), (iii) of the third text as they stand).
5. **Lemma S**: (S5), (S6), (S7) as used with a prescribed sign on one element ("given w at most 13/256", "by negation at most 4 with the two signs (s, s) on P"): is each conditional share proved, or only the unconditional one?
6. **Every row of the table**: are the fourteen splits all the splits, and is each product of shares a product over DISJOINT sets of signs?""",
 "`/home/agent3/lean/lift-check/even/nine/n2/`, `nine/referee-n1a/`, `nine/referee-n2/`, `nine/mine/`, nor the files `nine/report-n1.md`, `nine/report-n2.md`",
 BELOW_10_11,
 "**C. The statements against exact counts**, with a program of your own from the definition (all signings of the whole multiset, exact arithmetic), on multisets that can break them: for EACH of the fourteen 3-splits, multisets of ten elements built to exceed the number that Theorem 5 allows for that split (say how you built them and how many, by split and by modulus), Lemma N and each of (S3), (S5) to (S9) from the definition, and a search aimed at 294 or more bad signings of 1024. Any ten-element multiset on an odd modulus with more than 292 bad signings is a refutation, and so is one that exceeds the number of its split: report it at once."
)

# ---------- RC: N2 ----------
rc = fill(
 'n2', 'n2',
 "It claims an exact value, β(9) = 3/16, where the best proved bound until this morning was 25/128: an exact value has no room for a slip.",
 "β(9) = 3/16 (its Theorem 8), with the list of the multisets that have exactly 96 bad signings (\"critical\") and \"at most 94\" for every other, GIVEN three statements G1, G2, G3 that it takes from the third text; a reduction (its Theorems 2 and 6, Lemmas 3 and 5), a list of 780 structures of which 775 are closed by bounds (List I, a program), a count by hand for the five others (Theorem 7), and a program that goes through 381024 critical configurations (List II). It has had one reading of its part 2 by an instance that its author started (`n2/reader-report.txt`); you may read that report AFTER your own reading of the proofs, not before.",
 """1. **G1 and G2 as the text uses them** (Theorem 6, hence Theorem 8 outside the heavy pair). G1 is the third text's Proposition 3 "in the form its proof gives" (the term of the multiset's own sizes at the first split); the STATEMENT there gives only the largest term. Is G1 proved by the proof that stands in `quarter/three/result.md`? Is G2 (Proposition 5 there, with its λ) a statement about every structure of nine elements that List I applies it to (R ≥ 2 outside, the first live level of 5 when two are live, structures without a single element)? If either is not available as it stands, say exactly what must be proved.
2. **Theorem 7 (b)**, the case list for the six elements U ∪ {c_1}: are the sizes (1,1,1), (3,1,1), (2,2,2) all the cases, and are the two conclusions about the first split of B right? This is the step that removes the 49th 256th.
3. **Theorem 2** (the induction; the choice of T_1; weights in place of signs in Lemma 1) and **Lemma 5**: they carry the reduction to Z_105.
4. **List I** (`bounds9.py`): are the 12, 13 and 5 kinds all the kinds; is the list that the program goes through the list of the theorem; are the terms the terms of G1, G2, G3? Make the table again with a program of your own.
5. **The counter** (`lib.bad_at`) and **List II**: count critical configurations with a program of your own from the definition (you need not go through all 381024 if time does not allow; say how many and how chosen).
6. **The "if and only if" of Theorem 8**: for two structures the bound is 94 exactly, so nothing may be lost in G1, G2 there; and Theorem 7 (e), the youngest paragraph of the text.
7. **Corollary 4 (ii)** is not used for Theorem 8; say whether it holds, in second place.""",
 "`/home/agent3/lean/lift-check/even/nine/n1/`, `nine/referee-n1a/`, `nine/referee-n1b/`, `nine/mine/`, nor the files `nine/report-n1.md`, `nine/report-n2.md`",
 "",
 None
)
for name, s in (('brief-referee-n1a.md', ra), ('brief-referee-n1b.md', rb), ('brief-referee-n2.md', rc)):
    io.open(name, 'w', encoding='utf-8').write(s)
    print(name, len(s.split()))
