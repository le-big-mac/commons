*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

## 3. The tests

**The counter.** Every count of this part is exact and from the definition: `fast24.py` forms, for every divisor d of the modulus, the set of ALL signings (with first sign +) that are bad at d: the integer vector of each element in Z[ζ_d] (T18's tensor form, `lib24t.py`), one random integer functional first (the values of all 2^23 signings as the outer sum of two halves, in exact integers), then the whole vector for every signing that passes. From these sets it forms F_0, N′ (bad at some e > 1 prime to 3, outside F_0), II (v_3(d) = j_0), III (v_3(d) > j_0), E and the class sums. No count uses Lemma T, (Q) or any statement of this text. Its own test (`fast24.out`; made again after the reports with the program as it stands: 06:33:49 to 06:33:54 UTC, exit 0, error file empty; the output as returned, kept as `fast24.as-returned.out`, was older than the last change of the program: the second referee's change 5; the referee ran the program as it stands and found the same lines but for the seconds; this run has the same lines as the output as returned; all lines):

    2835 20 219190 219190 219190 EQUAL 0.8 s
    2835 18 57604 57604 57604 EQUAL 0.2 s
    135 16 15210 15210 15210 EQUAL 0.0 s
    fast24.pieces agrees with lib24t.count (the total and the count by the least divisor) on 120 random multisets (asserted)
    the record of twenty-two on Z_93555: 836930 bad signings (1 s); split (18, 2, 2); E 87516, the rest of II outside F_0 2048, III outside F_0 33728, N' 8206
    the best multiset of twenty-four on Z_467775: 3206110 bad signings (3 s); split (20, 2, 2); E 335920, the rest of II outside F_0 7714, III outside F_0 127392 (outside N' too: 127392), N' 30928

**What each program ASSERTS, clause by clause** ("yes": a failing multiset stops the run; no assertion of a clause failed; one run of `after_ref.py` stopped at a wrong expectation of mine (a = 0 where the count is 952: part 7), and its files were overwritten by the corrected run; the error files of the runs quoted here are empty):

| statement, clause | asserted? | where |
|---|---|---|
| Lemma T's (T<) for B ("bad at d with 0 < v_3(d) < j_0 ⟹ in N(B)"); (R0) | yes, for every multiset of twenty-four elements counted | `fast24.pieces` (the flags), `tests24.check_row`, `r1842.check` |
| (R1): II = III = ∅ for (24), (23,1); two classes: II \ F_0 ⊂ N′(B) | yes | `check_row` |
| (R2), (R3), (R6): III \ F_0 at most the column (the lemma number where the table takes one) | yes, the column's number; the finer structure (which tuples) is not asserted by my programs (the first referee's assert (R3) in its finer form and the single terms of (R6), as its counts: the paragraph on the referees' tests below) | `check_row` |
| (R4): \|E\| equal to the column, E ⊂ II; S′ at most the column (with (R4′)) | yes; the single terms t, u are not asserted by my programs (the first referee's assert them, as its counts: below) | `check_row` |
| (R5): III = ∅, \|II\| at most the column | yes | `check_row` |
| (R6): \|II\| at most the column | yes | `check_row` |
| Lemma L213 (i): at most 65016 with a sum other than ±3; those outside N at most \|N′(D)\| ≤ 2178; \|N\| ≤ 62838; all bad ≤ 248462 | yes | `tests24.py l213i` |
| Lemma L213 (ii): \|III \ F_0\| ≤ a + 2o (a, o counted on the class of twenty-one) ≤ the number of its case (313478 or 431996) | yes | `tests24.py l213` |
| Lemma L195: \|III \ F_0\| at most the number of its CASE (3-splits and split levels of C and K) | yes | `tests24.py l195` |
| Remark L195′ | only in the weaker form "\|III \ (F_0 ∪ N′(B))\| at most the number of its case without N with N"; the set III° itself is not formed | `tests24.py l195` |
| Lemma L996 (b), (c), (R6″): \|II_=\| and \|II_≠\| each at most its term, \|II\| ≤ (R6″), in EVERY multiset met with one even and two odd classes (each of at least two elements) | yes, the three numbers. NOT asserted by my programs: the inclusions behind them (τ ∈ N(X ∪ Y), ρ ∈ N′(Y ∪ Z)); the "more exactly" of (b) on two multisets only (`exact_rows.py`, `after_ref.py`). The second referee's programs assert the inclusions for every signing of II, (b) in both forms and both orders, (c) and (R6″): 957 multisets, no failure (its count). (Said after its report, change 4.) | `check_row` (runs `rows`, `l996`, `tests24b.py`) |
| Lemma L996 (a) | no (it is not used) | |
| Remark L996′ (141120 on Z_105 and on Z_5775, by the least divisor; 141338 on Z_15015, with \|N(X ∪ Y)\| = 1202 there and the exact form of (b) between the count and 151452) | yes; the clauses added after the first reports (15184 = 8064 + 7120 on Z_15, 16396 = 8736 + 7660 on Z_105, the exact form of (b) equal to 141120 on Z_105) by `after_ref.py` | `exact_rows.py`, `after_ref.py` |
| Remark R1842′ (iv): 12·8468 = 101616 occurs as the piece III \ (F_0 ∪ N′(B)); the examples for Lemma L213 (ii) (a + 2o met exactly) and for Lemma L195 (the kind of its top case) | yes; the equality 10248 = 4·1026 + 6·1024 of (i) and b = 1088, added after the first reports, by `after_ref.py` | `exact_rows.py`, `after_ref.py` |
| Lemma R1842: \|E\| = 350064; S′ ≤ 13068; III \ F_0 ≤ 107808; N′ ≤ 30928; the whole ≤ 501868 | yes, for every multiset of the row counted | `r1842.check`, `check_row` |
| Remark R1842′ (i): S′ ≤ 4a + 6b, a + b ≤ 2178 (a, b counted on X ∪ Z); (ii): b ≤ 2·\|N′(X)\| ≤ 1088 and S′ ≤ 10888 if the two elements of Z are congruent modulo n′; (iii): \|III \ (F_0 ∪ N′(B))\| ≤ 12·\|Z(X)\| with Z(X) counted on X from W18's definition, \|Z(X)\| ≤ 8468, \|III \ F_0\| ≤ 12·O(X) | yes for the multisets checked in full (the named ones and the end of each climb); in the scans and inside the climbs only the numbers 13068, 107808, 101616, 30928, 501868, 495676. As returned every line of mine that shows a and b had b = 0, so the term 6b and the clause b ≤ 2·\|N′(X)\| were tested at b = 0 only (after the reports: b = 1024 and b = 1088 in `a-after.out`); (iii) is asserted as an inequality of two counts, not signing by signing. The second referee's programs assert (i), (ii) with b > 0 and (iii) signing by signing: 751 multisets, no failure (its count). (Said after its report, change 4.) | `r1842.check` |
| Theorem A24: the arithmetic | asserted equal to T22's printed table (52 rows, with the numbers for twenty-two) and to the planner's `table24.out` (61 rows, three columns); the lemma numbers 65016, 431996, 377412, 34788, 186268 asserted | `tables24.py` |
| Remark OS′ | the arithmetic (`sens24.py`); the two numbers 429632, 420864 are asserted on every multiset of the rows (17,7), (15,9) that the families run meets: 0 of (17,7) and 2 of (15,9), so by my programs the remark is tested on few multisets or none; the first referee asserted its two class clauses and its two numbers on targeted multisets of the two rows (its counts: part 6, item 7) | `tests24b.py` |
| Remark X24 | yes; (iii), added after the first reports, by `after_ref.py` (the split (22,2), III \ F_0 = 262996, II inside N) | `exact_rows.py`, `after_ref.py` |
| after the second looks: the rows (7,4,3) of T14 and (9,4,3), (7,5,4) of T16 against NU(x+y)·M(z) + NP(y+z)·2^x (312, 1136, 1038); referee t24b's multiset of twenty-one elements with 2050; referee t24a's arithmetic with 9772 and 35558 | yes | `last_ref.py` |
| the count from below (3206110, with its pieces) | yes | `fast24.py`, `exact_rows.py` |
| the map's lead for L996 ("at most 259" signings of N(X ∪ Z) with one given part on X): 252, 262, 265 occur | yes (the three counts) | `guess259.py` |

**The runs** (one Python process at a time; for each run its times by command, its exit code, and its first lines verbatim; the whole outputs are the files named). The runs of the table, of `sens24.py`, `exact_rows.py`, `fast24.py`, `tests24.py named` and `r1842.py named` were made after the first reports (`run_all3.sh`), with the programs as they stand now; the quoted run of `after_ref.py` is the later one, made alone after the correction of my wrong expectation (part 7); `last_ref.py` was run after the second looks. The other runs are those of the text as returned, and their own files have not changed since; `tables24.py`, which `tests24.py` and `tests24b.py` import, was changed in three lines after those seven runs, which ran with `tables24.as-returned.py`; the two states give the same rows, case lists and (R6″) numbers (by both referees), and `tests24.py named` was run again with the new state. (This sentence changed after the second looks: the second referee's change 1, in its words, with the first referee's change 4.)

*The table* (`tables24.py`, output `tables24.out`; 06:33:04 to 06:33:04 UTC, exit 0, error file empty): lines (1) to (3):

    (1) twenty-two: 52 first splits; rows of T22's printed table read: 52; rows in which (E, II other, III by the Rules, row) differ from mine: 0
    (2) twenty-four: 61 first splits; rows of the planner's table24.out read: 61; rows in which (E, II other, III by the Rules) differ from mine: 0
    (3) L213: (i) 65016; (ii) max(313478, 431996) = 431996; row (21,3): 462924 (39030 to spare); by (R3) with os(21) <= max(65016, 215998) = 215998: PP(21,3) = 464460
        L195: m(C) <= 34788 at (17, 2); cases: K (3,1,1), j_K < j_C: 133344; K (3,1,1), j_K = j_C, C (17,1,1): 182460; K (3,1,1), j_K = j_C: 377412; K (3,1,1), j_K > j_C: 339780; K (3,2), j_K >= j_C: 270204; K (3,2), j_K < j_C: 295440; K another 3-split: 131052; the largest 377412; row (19,5): 408340 (93614 to spare)
        L195 without the pairs "N with N" (T22's Remark NN one size up): cases: K (3,1,1), j_K < j_C: 100008; K (3,1,1), j_K = j_C, C (17,1,1): 149124; K (3,1,1), j_K = j_C: 344076; K (3,1,1), j_K > j_C: 339780; K (3,2), j_K >= j_C: 270204; K (3,2), j_K < j_C: 262104; K another 3-split: 131052; the largest 344076; row 375004
        L996: (R6) 478396 = 1202*398; (R6'') 1202*126 + 544*64 = 186268; needed 311834; III = 159192; row (9,9,6): 376388 (125566 to spare); with 1204 for 1202: 186520

*What the closed rows need* (`sens24.py`, output `a-sens.out`; 06:33:04 to 06:33:32 UTC, exit 0, error file empty), whole:

    (1) the rows whose number changes when b(r) alone rises by 2:
       b(18) = 57604: (18,6), (18,4,2), (18,3,3)
       b(19) = 65526: (19,3,2)
       b(20) = 219190: (20,4), (20,2,2) (open)
       b(21) = 248462: no row
       b(22) = 836930: (22,2)
       b(23) = 947100: no row
    (2) each number raised alone: the largest value at which all 50 closed rows stay closed, and the rows that open first above it (searched up to the value plus 2000000):
       b(7) = 28: closed up to 28 (0 of room); above it open: (17,7)
       b(8) = 78: closed up to 90 (12 of room); above it open: (16,8)
       b(9) = 96: closed up to 103 (7 of room); above it open: (15,9)
       b(10) = 292: closed up to 330 (38 of room); above it open: (14,10)
       b(11) = 344: closed up to 457 (113 of room); above it open: (13,11)
       b(12) = 1078: closed up to 1151 (73 of room); above it open: (12,12)
       b(13) = 1260: closed up to 1718 (458 of room); above it open: (13,11)
       b(14) = 4046: closed up to 4574 (528 of room); above it open: (14,10)
       b(15) = 4654: closed up to 5180 (526 of room); above it open: (15,9)
       b(16) = 15218: closed up to 17588 (2370 of room); above it open: (16,8)
       b(17) = 17394: closed up to 17643 (249 of room); above it open: (17,7)
       b(18) = 57604: closed up to 57611 (7 of room); above it open: (18,4,2)
       b(19) = 65526: closed up to 109422 (43896 of room); above it open: (19,5)
       b(20) = 219190: closed up to 263260 (44070 of room); above it open: (20,4)
       b(21) = 248462: closed up to 406010 (157548 of room); above it open: (21,3)
       b(22) = 836930: closed up to 940945 (104015 of room); above it open: (22,2)
       NP(10) = 2: closed up to 12 (10 of room); above it open: (14,5,5)
       NP(12) = 8: closed up to 58 (50 of room); above it open: (12,7,5)
       NP(14) = 34: closed up to 61 (27 of room); above it open: (10,7,7)
       NP(16) = 136: closed up to 259 (123 of room); above it open: (9,8,7)
       NP(18) = 544: closed up to 913 (369 of room); above it open: (11,7,6)
       NP(20) = 2178: closed up to 2192 (14 of room); above it open: (18,4,2)
       NP(22) = 8206: no closed row opens
       NP(24) = 30928: closed up to 31014 (86 of room); above it open: (18,4,2)
       NU(9) = 26: closed up to 33 (7 of room); above it open: (15,5,4)
       NU(11) = 92: closed up to 133 (41 of room); above it open: (13,7,4)
       NU(13) = 330: closed up to 412 (82 of room); above it open: (11,7,6)
       NU(15) = 1202: closed up to 1585 (383 of room); above it open: (9,8,7)
       NU(17) = 4448: closed up to 5624 (1176 of room); above it open: (10,7,7)
       NU(19) = 16668: closed up to 24896 (8228 of room); above it open: (14,5,5)
       NU(21) = 62838: closed up to 112616 (49778 of room); above it open: (18,3,3)
       NU(23) = 240278: closed up to 471026 (230748 of room); above it open: (22,1,1)
       os(5) = 2: closed up to 12 (10 of room); above it open: (16,5,3)
       os(7) = 8: closed up to 12 (4 of room); above it open: (17,7)
       os(9) = 30: closed up to 136 (106 of room); above it open: (9,8,7)
       os(11) = 124: closed up to 428 (304 of room); above it open: (11,7,6)
       os(13) = 626: closed up to 1601 (975 of room); above it open: (13,11)
       os(15) = 4384: closed up to 5388 (1004 of room); above it open: (15,9)
       os(17) = 15344: closed up to 15793 (449 of room); above it open: (17,7)
       os(19) = 57346: closed up to 138568 (81222 of room); above it open: (19,3,2)
       S19(S19) = 57346: closed up to 72948 (15602 of room); above it open: (19,5)
       O1(O1) = 215998: closed up to 235513 (19515 of room); above it open: (21,3)
    (3) with 1204 for NU(15) = 1202: rows whose number changes: 7; closed rows that open: 0; the row (9,9,6): 376640
    (4) rows of one even and two odd classes (each of at least two elements): 25; (R6'') is smaller than (R6) in 6 of them: (13,7,4), (11,9,4), (11,7,6), (10,7,7), (9,9,6), (9,8,7)
    (5) first splits with a class of odd size: 42, all closed: True; the largest of them: (497460, (17, 7))
    (6) (R3) by the case of the larger class: (17,7): (15,1,1) (T, o) = (17394, 4584): 358932; another 3-split (T, o) = (15344, 15344): 429632; the larger 429632; the row 460560 (41394 to spare); the table has 497460
        (15,9): (13,1,1) (T, o) = (4654, 1236): 333990; another 3-split (T, o) = (4384, 4384): 420864; the larger 420864; the row 451792 (50162 to spare); the table has 468802
        the table: the largest closed rows: (18,4,2) 501868; (17,7) 497460; (15,9) 468802; the largest rows with a class of odd size: (17,7) 497460; (15,9) 468802; (21,3) 462924; so above 3206024 only the open rows, and with an odd class at most 3201616
        with Remark OS': the largest closed rows: (18,4,2) 501868; (21,3) 462924; (17,7) 460560; the largest rows with a class of odd size: (21,3) 462924; (17,7) 460560; (15,9) 451792; so above 3206024 only the open rows, and with an odd class at most 3167080
        with Remark OS' and Remark R1842' (iii): the largest closed rows: (18,4,2) 495676; (21,3) 462924; (17,7) 460560; the largest rows with a class of odd size: (21,3) 462924; (17,7) 460560; (15,9) 451792; so above 3199832 only the open rows, and with an odd class at most 3167080
    (7) (18,4,2) with |Z(X)| <= 8468 (W18's Theorem 8): 350064 + 13068 + 101616 + 30928 = 495676 (-6278 against 501954)
    (7) (18,4,2) with |Z(X)| <= 8488 (without T14's Remark N14'): 350064 + 13068 + 101856 + 30928 = 495916 (-6038 against 501954)
    (7) (18,4,2) with |Z(X)| <= 8526 (without T16's Remark P86'): 350064 + 13068 + 102312 + 30928 = 496372 (-5582 against 501954)
    (7) (18,4,2) with |Z(X)| <= 8558 (without both): 350064 + 13068 + 102696 + 30928 = 496756 (-5198 against 501954)
        (21,3) with T21's 245886 for O21's 215998: III <= 491772, row 522700 (+20746); with O21's Theorem O' (210194): III <= 420388, row 451316
    (8) b(r), r = 1..23: 0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604, 65526, 219190, 248462, 836930, 947100
        O(r) = b(r) - Z(r): 1: 0, 2: 0, 3: 2, 4: 0, 5: 8, 6: 2, 7: 28, 8: 8, 9: 96, 10: 40, 11: 344, 12: 154, 13: 1260, 14: 614, 15: 4654, 16: 2348, 17: 17394, 18: 8984, 19: 65526, 20: 34434, 21: 248462, 22: 131498, 23: 947100
        NP(r), r = 2, 4, ..., 24: 0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928; NU(r), r = 1, 3, ..., 23: 0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278; os(r), r = 3, 5, ..., 21: 0, 2, 8, 30, 124, 626, 4384, 15344, 57346, 248462
        pair lemmas of the open rows: (14, 6): 14616, (12, 8): 13276, (10, 10): 14184, (12, 6): 3704, (10, 8): 3504, (8, 8): 752, (10, 6): 928
        C(24,12) = 2704156; 2^24 = 16777216; C(18,10) = 43758; C(18,9) = 48620; 2 C(17,9) = 48620; 2 C(19,10) = 184756; 2*16668 = 33336; 4*2178 = 8712; 4*2178 + 2*1088 = 10888; 12*8984 = 107808; 6*2178 = 13068; 668516 - 501954 = 166562; 501954 - 30928 = 471026; 501954 - 30928 - 159192 = 311834
    (9) the first referee's R4: with 94 for NU(11) = 92 (T12's (8.11) as returned): 5 rows change, closed rows that open: none; ; the rows that change: (13,10,1), (13,9,2), (13,8,3), (13,7,4), (13,6,5)
    (10) the first referee's R5: with 29 for b(7) = 28: 8 rows change, closed rows that open: (17,7); (17,7) reads 513829 (+11875 against 501954); the list (2) has: os(7) closed up to 12, os(17) up to 15793, b(17) up to 17643
    (11) the first referee's F2: with O(18) = 9278 (T18's Theorem A18 as T22's Remark B quotes it), b(18) = 57898: 3 rows change, closed rows that open: (18,4,2); (18,6) reads 332284 (-169670 against 501954); (18,3,3) reads 353794 (-148160 against 501954); (18,4,2) reads 505396 (+3442 against 501954)
         with O(20) = 35538 (T20's Corollary B20 as T22's Remark B quotes it), b(20) = 220294: 2 rows change, closed rows that open: none; (20,4) reads 244156 (-257798 against 501954)
         with b(22) = 851172 (T22's Corollary B22), O(22) = 145740: 1 rows change, closed rows that open: none; (22,2) reads 322408 (-179546 against 501954)
    (12) the first referee's F3: with os(17) = 15280 (T17's Remark S17'): 3 rows change, closed rows that open: none; (17,7) reads 496820 (-5134 against 501954); by Remark OS': max(358932, 427840) + 30928 = 458768
         with os(15) = 4158 (T15's Remark S'): 4 rows change, closed rows that open: none; (15,9) reads 461344 (-40610 against 501954); by Remark OS': max(333990, 399168) + 30928 = 430096
    (13) the first referee's F4: (19,5) by (R3) by case: max(f(65526, 17212, 8, 2), f(57346, 57346, 8, 2)) = max(379266, 458768) = 458768; row 489696 (12258 to spare); (21,3): max(f(248462, 65016, 2, 0), f(215998, 215998, 2, 0)) = max(313478, 431996) = 431996
    (14) the first referee's F5: first splits of three even classes: 12; (R4') is smaller than (R4) in 7 of them: (14,8,2) 16520 for 16656, (14,6,4) 13602 for 14146, (12,10,2) 16096 for 16232, (12,8,4) 17456 for 18000, (12,6,6) 15232 for 17408, (10,10,4) 17714 for 18292, (10,8,6) 20400 for 22712; closed among these: 0; (10,8,6): (R4) alone 22712, with (R4') 20400
    (15) the second referee: the five other rows with (R6'') for (R6): (13,7,4) 395096; (11,9,4) 371812; (11,7,6) 386108; (10,7,7) 399952; (9,8,7) 380660
    (16) the first referee's R2 (b): O21's rows (19,2) = 62838 + 2 b(19) = 193890 and (18,3) = 62838 + 2 b(18) = 178046 stand below its 215998; the row (21,3) is closed while that number is at most 235513, so, traced through these two rows, while b(19) and b(18) are at most 86337
    (17) the row (18,4,2) under Remark R1842' (ii) alone: 350064 + 10888 + 107808 + 30928 = 499688 (2266 to spare)

*The Rules, row by row, on built multisets* (`tests24.py rows`; output `a-rows-1.out`; 04:21:25 to 04:28:06 UTC, exit 0, error file empty; the first line; the 61 lines by first split are in the file):

    rows, seed 1: 299 built multisets of twenty-four elements in 401 seconds, 61 first splits met, moduli [105, 315, 945, 2835, 8505, 1155, 3465, 525, 1575, 4725, 735, 2205, 495, 585]; no assertion failed

*The Rules on families with signings in II and III* (`tests24b.py`; output `a-fam-1.out`; 05:10:02 to 05:14:03 UTC, exit 0, error file empty; the first two lines; the lines by first split are in the file):

    families, seed 1: 96 multisets of family A and 109 of family B in 240 seconds, 52 first splits met; no assertion failed
       rows in which a signing of II (outside F_0 and E; for two classes: outside F_0 and N') was met: 15; rows in which a signing of III outside F_0 was met: 40

*The best multisets of pairs known, one or two for each first split of three even classes* (`tests24.py named`, output `a-named.out`; made again after the reports, 06:33:54 to 06:34:13 UTC, exit 0, error file empty, the output as returned being older than the last change of the program (the second referee's change 5; its rerun was byte-identical, and this one is too: `a-named.as-returned.out`); the coordinator's multisets on Z_8505, each counted here from the definition, the total asserted equal to the coordinator's, every column of its row asserted):

       Z_8505, first split (10,10,4): 3182924 bad signings (the file: 3182924, EQUAL) = 2704156 + E 381600 + the rest of II outside F_0 1112 (column 17714) + III outside F_0 65136 (column 85104; outside N' too: 65136) + N' 30920; the row: 515346; pairs at [54, 731, 1468, 1540, 3322, 3404, 3429, 4620, 4636, 4861, 6318, 6567]
       Z_8505, first split (10,8,6): 3190964 bad signings (the file: 3190964, EQUAL) = 2704156 + E 393840 + the rest of II outside F_0 6720 (column 20400) + III outside F_0 60176 (column 112368; outside N' too: 60176) + N' 26072; the row: 557536; pairs at [20, 1460, 1701, 1704, 2997, 3430, 3890, 4293, 4915, 6815, 7296, 8020]
       Z_8505, first split (10,8,6): 3190132 bad signings (the file: 3190132, EQUAL) = 2704156 + E 393840 + the rest of II outside F_0 1040 (column 20400) + III outside F_0 60176 (column 112368; outside N' too: 60176) + N' 30920; the row: 557536; pairs at [1053, 1863, 1944, 3890, 4150, 4160, 5104, 5352, 6076, 6131, 7786, 8022]
       Z_8505, first split (12,10,2): 3152876 bad signings (the file: 3152876, EQUAL) = 2704156 + E 332640 + the rest of II outside F_0 6752 (column 16096) + III outside F_0 81936 (column 163856; outside N' too: 81936) + N' 27392; the row: 543520; pairs at [6, 1243, 1513, 1703, 2679, 3898, 4618, 4620, 5589, 5832, 5835, 8038]
       Z_8505, first split (12,6,6): 3195356 bad signings (the file: 3195356, EQUAL) = 2704156 + E 392480 + the rest of II outside F_0 7232 (column 15232) + III outside F_0 64096 (column 118448; outside N' too: 64096) + N' 27392; the row: 557088; pairs at [489, 2919, 4673, 4866, 5833, 6075, 6823, 7543, 7778, 8025, 8048, 8262]
       Z_8505, first split (12,8,4): 3186660 bad signings (the file: 3186660, EQUAL) = 2704156 + E 382536 + the rest of II outside F_0 7200 (column 17456) + III outside F_0 65376 (column 79656; outside N' too: 65376) + N' 27392; the row: 510576; pairs at [731, 1216, 1242, 2430, 2919, 3408, 3646, 4377, 4636, 5356, 5591, 7830]
       Z_8505, first split (14,6,4): 3196396 bad signings (the file: 3196396, EQUAL) = 2704156 + E 384384 + the rest of II outside F_0 8160 (column 13602) + III outside F_0 71136 (column 87696; outside N' too: 71136) + N' 28560; the row: 516610; pairs at [492, 492, 756, 756, 783, 783, 1950, 1950, 2189, 2189, 3888, 3888, 4394, 4394, 5106, 5106, 6319, 6319, 6319, 6319, 7050, 7050, 7544, 7544]
       Z_8505, first split (14,6,4): 3196348 bad signings (the file: 3196348, EQUAL) = 2704156 + E 384384 + the rest of II outside F_0 7744 (column 13602) + III outside F_0 71136 (column 87696; outside N' too: 71136) + N' 28928; the row: 516610; pairs at [731, 2484, 3402, 4861, 5130, 6564, 6806, 7050, 7053, 7782, 7786, 8281]
       Z_8505, first split (14,8,2): 3160508 bad signings (the file: 3160508, EQUAL) = 2704156 + E 336336 + the rest of II outside F_0 7232 (column 16520) + III outside F_0 83856 (column 150696; outside N' too: 83856) + N' 28928; the row: 534480; pairs at [540, 3178, 3651, 4374, 4401, 5348, 5833, 6807, 7048, 7543, 7779, 7782]
       Z_8505, first split (16,4,4): 3204966 bad signings (the file: 3204966, EQUAL) = 2704156 + E 382096 + the rest of II outside F_0 8706 (column 13068) + III outside F_0 79488 (column 84528; outside N' too: 79488) + N' 30520; the row: 510620; pairs at [978, 978, 3165, 3165, 3189, 3189, 3402, 3402, 3646, 3646, 3646, 3646, 3648, 3648, 5112, 5112, 5850, 5850, 8021, 8021, 8021, 8021, 8319, 8319]
       Z_8505, first split (16,6,2): 3175892 bad signings (the file: 3175892, EQUAL) = 2704156 + E 343200 + the rest of II outside F_0 8160 (column 10880) + III outside F_0 89856 (column 154792; outside N' too: 89856) + N' 30520; the row: 539800; pairs at [19, 732, 783, 2189, 3169, 3186, 5187, 6240, 6319, 6561, 6810, 8268]
       Z_8505, first split (18,4,2): 3194388 bad signings (the file: 3194388, EQUAL) = 2704156 + E 350064 + the rest of II outside F_0 8192 (column 13068) + III outside F_0 101184 (column 107808; outside N' too: 101184) + N' 30792; the row: 501868; pairs at [1, 1, 1, 1, 747, 747, 978, 978, 3975, 3975, 4376, 4376, 4890, 4890, 5028, 5028, 5355, 5355, 5589, 5589, 5889, 5889, 8022, 8022]
       Z_8505, first split (20,2,2): 3205812 bad signings (the file: 3205812, EQUAL) = 2704156 + E 335920 + the rest of II outside F_0 7712 (column 16412) + III outside F_0 127104 (column 137736; outside N' too: 127104) + N' 30920; the row: 520996; pairs at [245, 516, 729, 3897, 4375, 4917, 5919, 6093, 6318, 7293, 7296, 7701]
       Z_8505, first split (8,8,8): 3189390 bad signings (the file: 3189390, EQUAL) = 2704156 + E 396162 + the rest of II outside F_0 904 (column 27744) + III outside F_0 57248 (column 97856; outside N' too: 57248) + N' 30920; the row: 552690; pairs at [729, 1216, 1460, 2673, 2683, 3646, 3647, 4889, 4916, 5352, 5608, 8265]

*Lemma L213 (i)* (`tests24.py l213i`; `a-l213i-1.out`; 04:28:06 to 04:31:26 UTC, exit 0, error file empty):

    l213i, seed 1: 987 built multisets of twenty-one elements with 3-split (19,1,1) in 200 seconds; no assertion failed; the largest number of bad signings with a sum other than +-3: 63338 of 65016 at (modulus, multiset, all bad, N, outside N with another sum) (3465, [126, 261, 441, 651, 882, 981, 1161, 1386, 1575, 1638, 1701, 1971, 2061, 2121, 2709, 2961, 2961, 2961, 2961, 2961, 3456], 248094, 62414, 924)
       the largest number outside N with a sum other than +-3: 924 of 2178 at (modulus, multiset, |N'(D)|) (3465, [510, 510, 510, 510, 690, 1203, 1545, 1680, 1896, 2085, 2085, 2085, 2535, 2589, 2670, 2855, 3030, 3030, 3075, 3205, 3282], 924); the largest |N(B)| met: 62414 of 62838

*Lemma L213 (ii)* (`tests24.py l213`; `a-l213-1.out`; 04:31:26 to 04:35:27 UTC, exit 0, error file empty):

    l213, seed 1: 389 built multisets with first split (21,3) in 240 seconds (69 with a signing of III outside F_0); no assertion failed; the largest |III \ F_0| met: 184756 of 431996 at (modulus, C, K, 3-split of C, a, o) (945, [0, 405, 567, 594, 594, 594, 594, 594, 594, 594, 594, 594, 594, 594, 594, 594, 594, 594, 612, 846, 864], [169, 484, 799], (19, 1, 1), 184756, 0)

*Lemma L195 and Remark L195′* (`tests24.py l195`; `a-l195-1.out`; 04:35:27 to 04:40:28 UTC, exit 0, error file empty):

    l195, seed 1: 529 built multisets with first split (19,5) in 300 seconds (48 with a signing of III outside F_0); no assertion failed; the largest |III \ F_0| met: 145860 of 377412 at (modulus, C, K, 3-splits, levels) (135, [45, 45, 54, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 117], [1, 37, 46, 82, 82], (17, 1, 1), (3, 1, 1), 3, 3)
       nearest to the number of its own case: 36600 below, at (135, [45, 45, 54, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 72, 117], [1, 37, 46, 82, 82], 145860, 182460); the largest |III \ (F_0 u N'(B))| met: 145860

*Lemma L996* (`tests24.py l996`, two runs; `a-l996-1.out`, `a-l996-2.out`; 04:40:28 to 04:46:29 UTC, exit 0, error file empty; 04:46:29 to 04:51:29 UTC, exit 0, error file empty):

    l996, seed 1, moduli [105, 315, 525, 735, 1155, 3675, 5775, 1365, 195, 231]: 496 multisets with one even and two odd classes in 361 seconds (16 starts, each with a climb on |II|); no assertion failed; the largest |II| met for (9,9,6): 141320 of 186268 at (modulus, multiset, II with equal sums of the two odd classes [at most 151452], II with unequal sums [at most 34816], III outside F_0, N', all bad) (1155, [313, 418, 498, 523, 523, 523, 523, 523, 570, 628, 698, 723, 733, 774, 803, 846, 882, 908, 908, 908, 908, 908, 1013, 1118], 141320, 0, 0, 0, 2845476)
       the largest |II| of the family fam996 before the climb: 141320 at (modulus, multiset, equal sums, unequal sums) (1155, [313, 418, 498, 523, 523, 523, 523, 523, 570, 628, 698, 723, 733, 774, 803, 846, 882, 908, 908, 908, 908, 908, 1013, 1118], 141320, 0)
    l996, seed 2, moduli [105, 525, 735, 1155, 5775, 3675]: 301 multisets with one even and two odd classes in 300 seconds (10 starts, each with a climb on |II|); no assertion failed; the largest |II| met for (9,9,6): 141120 of 186268 at (modulus, multiset, II with equal sums of the two odd classes [at most 151452], II with unequal sums [at most 34816], III outside F_0, N', all bad) (105, [3, 9, 21, 27, 32, 32, 32, 32, 32, 32, 32, 32, 32, 57, 67, 67, 67, 67, 67, 67, 67, 67, 67, 75], 141120, 0, 0, 0, 2845276)
       the largest |II| of the family fam996 before the climb: 141120 at (modulus, multiset, equal sums, unequal sums) (105, [3, 9, 21, 27, 32, 32, 32, 32, 32, 32, 32, 32, 32, 57, 67, 67, 67, 67, 67, 67, 67, 67, 67, 75], 141120, 0)

*The row (18,4,2)* (`r1842.py named`, output `a-r1842-named.out`; made again after the reports for its times, 06:34:13 to 06:34:20 UTC, exit 0, error file empty; the same lines: the best multiset of pairs known, on Z_8505 and lifted to Z_42525 and Z_59535, checked in full):

    the best multiset of pairs known in the row (18,4,2): Z_8505: 3194388 bad signings = 2704156 + E 350064 + S' 8192 (4a + 6b = 8192 with a = 2048, b = 0) + III outside F_0 101184 (outside N' too: 101184; 12 |Z(X)| = 101184, 12 O(X) = 101184) + N' 30792 [the pieces overlap by 0]; classes modulo 5: (6, 6, 4, 4, 4), modulo 7: (6, 4, 4, 4, 2, 2, 2); [1, 1, 1, 1, 747, 747, 978, 978, 3975, 3975, 4376, 4376, 4890, 4890, 5028, 5028, 5355, 5355, 5589, 5589, 5889, 5889, 8022, 8022]
    lifted: Z_42525: 3194388 bad signings = 2704156 + E 350064 + S' 8192 (4a + 6b = 8192 with a = 2048, b = 0) + III outside F_0 101184 (outside N' too: 101184; 12 |Z(X)| = 101184, 12 O(X) = 101184) + N' 30792 [the pieces overlap by 0]; classes modulo 5: (6, 6, 4, 4, 4), modulo 7: (6, 4, 4, 4, 2, 2, 2); [1, 1, 1, 1, 978, 978, 3975, 3975, 4376, 4376, 5028, 5028, 9252, 9252, 16527, 16527, 21900, 21900, 31104, 31104, 31404, 31404, 39375, 39375]
    lifted: Z_59535: 3194388 bad signings = 2704156 + E 350064 + S' 8192 (4a + 6b = 8192 with a = 2048, b = 0) + III outside F_0 101184 (outside N' too: 101184; 12 |Z(X)| = 101184, 12 O(X) = 101184) + N' 30792 [the pieces overlap by 0]; classes modulo 5: (6, 6, 4, 4, 4), modulo 7: (6, 4, 4, 4, 2, 2, 2); [1, 1, 1, 1, 3975, 3975, 5589, 5589, 17988, 17988, 29891, 29891, 30870, 30870, 38910, 38910, 42042, 42042, 43272, 43272, 48414, 48414, 56058, 56058]

*The row (18,4,2) with single elements and a second level of 5 and of 7* (`r1842.py scan`: complete scans of one neighbourhood of the best multiset of pairs, lifted to Z_42525 = Z_(3^5·5^2·7) and to Z_59535 = Z_(3^5·5·7^2): one pair is replaced by two single elements, one of them moved in one digit of one prime; `a-scan-25.out`, `a-scan-49.out`; 04:51:29 to 04:59:23 UTC, exit 0, error file empty; 04:59:23 to 05:08:54 UTC, exit 0, error file empty):

    scan single on Z_42525 around the best multiset of pairs (3194388): 242 multisets in 471 seconds, every one checked; the largest count 3194388 (+0) at [1, 1, 1, 978, 978, 3975, 3975, 4376, 4376, 5028, 5028, 8506, 9252, 9252, 16527, 16527, 21900, 21900, 31104, 31104, 31404, 31404, 39375, 39375]; the largest differences with their numbers of multisets: [(0, 44), (-1536, 22), (-2432, 66), (-5376, 22), (-14976, 22), (-36552, 44)]
    scan single on Z_59535 around the best multiset of pairs (3194388): 264 multisets in 568 seconds, every one checked; the largest count 3194388 (+0) at [1, 1, 1, 3975, 3975, 5589, 5589, 17011, 17988, 17988, 29891, 29891, 30870, 30870, 38910, 38910, 42042, 42042, 43272, 43272, 48414, 48414, 56058, 56058]; the largest differences with their numbers of multisets: [(0, 66), (-1536, 22), (-2432, 66), (-5376, 22), (-14976, 22), (-36552, 44)]

*Whole pairs in the new digits* (`scanpair.py MOD new`: one whole pair, or the four equal elements of the class of four, moved in one digit that Z_8505 does not have: the second digit of 5 on Z_42525, the second digit of 7 on Z_59535; `a-pscan-25.out`: 05:14:03 to 05:16:02 UTC, exit 0, error file empty; `a-pscan-49.out`: 05:16:02 to 05:19:33 UTC, exit 0, error file empty):

    scan of whole pairs in the new digits on Z_42525 around the best multiset of pairs (3194388): 44 multisets in 116 seconds, every one checked; the largest count 3194388 (+0) at [978, 978, 3975, 3975, 4376, 4376, 5028, 5028, 8506, 8506, 8506, 8506, 9252, 9252, 16527, 16527, 21900, 21900, 31104, 31104, 31404, 31404, 39375, 39375]; the largest differences with their numbers of multisets: [(0, 44)]
    scan of whole pairs in the new digits on Z_59535 around the best multiset of pairs (3194388): 66 multisets in 208 seconds, every one checked; the largest count 3194388 (+0) at [3975, 3975, 5589, 5589, 17011, 17011, 17011, 17011, 17988, 17988, 29891, 29891, 30870, 30870, 38910, 38910, 42042, 42042, 43272, 43272, 48414, 48414, 56058, 56058]; the largest differences with their numbers of multisets: [(0, 66)]

*The row (18,4,2) from W18's class with |Z(C)| = 8468* (`r1842.py seed`: climbs with moves of single elements; `a-seed-1.out`, `a-seed-2.out`; 05:19:33 to 05:26:35 UTC, exit 0, error file empty; 05:26:35 to 05:31:38 UTC, exit 0, error file empty):

    seed 1 on Z_8505: climbs from W18's class with |Z(C)| = 8468, tripled, with a class of four and a class of two: 254 multisets in 422 seconds, every one checked; the largest: Z_8505: 3184276 bad signings = 2704156 + E 350064 + S' 0 (4a + 6b = 0 with a = 0, b = 0) + III outside F_0 101184 (outside N' too: 101184; 12 |Z(X)| = 101400, 12 O(X) = 101400) + N' 28872 [the pieces overlap by 0]; classes modulo 5: (6, 6, 4, 4, 4), modulo 7: (10, 5, 4, 2, 2, 1); [279, 323, 339, 723, 723, 1635, 2202, 2646, 2646, 3207, 3742, 3985, 5686, 5868, 6495, 6741, 7473, 7581, 7630, 7791, 7959, 8099, 8358, 8442]
    seed 2 on Z_8505: climbs from W18's class with |Z(C)| = 8468, tripled, with a class of four and a class of two: 244 multisets in 302 seconds, every one checked; the largest: Z_8505: 3184276 bad signings = 2704156 + E 350064 + S' 0 (4a + 6b = 0 with a = 0, b = 0) + III outside F_0 101184 (outside N' too: 101184; 12 |Z(X)| = 101400, 12 O(X) = 101400) + N' 28872 [the pieces overlap by 0]; classes modulo 5: (6, 6, 4, 4, 4), modulo 7: (7, 6, 3, 3, 2, 2, 1); [420, 514, 666, 669, 777, 987, 1000, 1554, 1892, 2135, 2613, 3396, 4611, 4653, 5151, 5361, 5928, 6012, 6103, 6354, 7561, 7710, 7749, 7749]

*Remark X24, Remark L996′ and the count from below* (`exact_rows.py`, output `a-exact.out`; 06:33:32 to 06:33:45 UTC, exit 0, error file empty), whole:

    the best multiset on Z_467775: 3206110 bad signings = 2704156 + E 335920 + the rest of II outside F_0 7714 + III outside F_0 127392 + N' 30928; first split (20, 2, 2)
    reduced modulo 1925: 3-split (24,); bad outside F_0 30928; N' 30928
    on Z_5775 with the classes (23, 1) modulo 3: 3-split (23, 1); bad outside F_0 30928; N' 30928; II 0; III 0
    on Z_5775 with the classes (21, 2, 1) modulo 3: 3-split (21, 2, 1); bad outside F_0 30928; N' 30928; II 0; III 0
    nine times the record of eighteen (Z_2835, 57604) with four elements 1 and two elements 2, on Z_25515: first split (18, 4, 2); 3184180 bad signings; the pieces (they overlap by 13056): 2704156 of sum 0, E 350064, the rest of II outside F_0 6528, III outside F_0 107808 (outside N' too: 101280), N' 28680
    the family of Remark L996' on Z_5775: first split (9, 9, 6); |II| = 141120, of them with equal sums of the two classes of nine 141120; III 0; N' 0; all bad 2845276; X modulo 5: [0, 1, 2, 3, 4, 4], modulo 7: [0, 2, 3, 4, 5, 6]; Y, Z modulo 5: [4], [4], modulo 7: [1], [1]; by the least divisor: {1: 2704156, 15: 109368, 21: 31752}
    Lemma L213 (ii) on Z_27, C = seven times each of 0, 9, 18 and T = {1, 10, 19}: first split (21, 3); |III \ F_0| = 124170; a = 85750 (bad signings of C of sum +-3), o = 19210 (the others), a + 2o = 124170
    the family with 11 and 13 on Z_15015: [140, 385, 1715, 1855, 3006, 3009, 3430, 4005, 5005, 5005, 5005, 5390, 6860, 8010, 8013, 8435, 8470, 10010, 10010, 10010, 10150, 11725, 13017, 13475]; first split (9, 9, 6); |II| = 141338, of them with equal sums of the two classes of nine 141338; III 0; N' 0; all bad 2845494; by the least divisor: {1: 2704156, 15: 109368, 21: 31752, 33: 200, 39: 18}
    Lemma L195 on Z_9, C = thirteen times 0, three times 3, three times 6, K = {1, 1, 1, 4, 7}: first split (19, 5); |III \ F_0| = 108108 = 3*30888 + 6*2574 (the signings of II(C) of sum +-3 with three partners, the 2574 of sum +-9 with six); the case allows 377412
    by hand in part 2: 3*126*126 + 84*84 = 54684; twice: 109368; 2*126*126 = 31752; 1202*272 = 326944; 1202*126 = 151452; 544*64 = 34816; PP(9,9) = 96*96 - 66*66/2 = 7038; 20*7038 + 2*96*96 = 159192
    the best multiset of pairs known in the row (18,4,2), on Z_8505: 3194388 bad signings, 490232 outside F_0; the row allows 501868 (Lemma R1842) and 495676 (Remark R1842' (iii)); above the count: 11636 and 5444
    the family of Remark L996' on Z_105, [3, 9, 21, 27, 57, 75, nine times 32, nine times 67]: first split (9, 9, 6); |II| = 141120; III 0; N' 0; all bad 2845276 = 2704156 + 141120; by the least divisor: {1: 2704156, 15: 109368, 21: 31752}
    three times W18's class of eighteen with four elements 1 and two elements 2, on Z_1215: Z_1215: 3155836 bad signings = 2704156 + E 350064 + S' 0 (4a + 6b = 0 with a = 0, b = 0) + III outside F_0 101616 (outside N' too: 101616; 12 |Z(X)| = 101616, 12 O(X) = 101616) + N' 0 [the pieces overlap by 0]; classes modulo 5: (7, 6, 5, 3, 3), modulo 7: (6, 6, 4, 3, 3, 2); [1, 1, 1, 1, 2, 2, 48, 258, 279, 291, 339, 420, 420, 423, 480, 480, 501, 522, 582, 666, 669, 912, 945, 945]
    the family on Z_15015: |N(X u Y)| = 1202 (T15's Proposition B': at most 1202); the signings of N(X u Y) by the absolute sum of their part on Y: {1: 1008, 3: 168, 5: 20, 7: 6, 9: 0}; the sum of C(9, (9 + |sum|)/2) over them: 141894; the exact |II| is 141338, 556 less; (b) has 1202*126 = 151452

*The map's guessed bound 259 for its own way to L996* (`guess259.py`, output `a-guess.out`; 05:31:46 to 05:31:46 UTC, exit 0, error file empty), whole:

    Z_105: |N(X u Z)| = 1176; signings of N(X u Z) with six signs + on X: 252 (the planner's way needs at most 259; 1202 times this number: 302904; the row needs II <= 311834)
    Z_1155: |N(X u Z)| = 1196; signings of N(X u Z) with six signs + on X: 262 (the planner's way needs at most 259; 1202 times this number: 314924; the row needs II <= 311834)
    Z_15015: |N(X u Z)| = 1202; signings of N(X u Z) with six signs + on X: 265 (the planner's way needs at most 259; 1202 times this number: 318530; the row needs II <= 311834)

*AFTER THE REPORTS: recounts of what the referees drew, and the counts that their changes ask for* (`after_ref.py`, output `a-after.out`; 06:34:33 to 06:34:48 UTC, exit 0, error file empty; this is the run made alone after the correction; in its line (2) the classes "modulo 7" are printed for a multiset on Z_15, where they mean nothing: the program prints them whatever the modulus), whole:

    (1) the planner's family on Z_15, [0, 0, 0, 0, 0, 0, 1, 2, 4, 5, 5, 5, 5, 5, 7, 8, 10, 10, 10, 10, 10, 11, 13, 14]: first split (9, 9, 6); |II| = 15184 = 8064 with equal sums of the two classes of nine + 7120 with unequal sums (of 34816); N' 22880
        the same with the classes of nine (3,1,1,1,1,1,1) modulo 7 (the second referee's), on Z_105, [0, 0, 0, 0, 0, 0, 31, 32, 34, 35, 35, 35, 50, 65, 67, 68, 70, 70, 70, 85, 100, 101, 103, 104]: |II| = 16396 = 8736 + 7660 with unequal sums (of 34816)
    (2) the row (18,4,2), X (4,4,4,4,2) modulo 5 with Y and Z in its class of two, on Z_15: Z_15: 3087052 bad signings = 2704156 + E 350064 + S' 10248 (4a + 6b = 10248 with a = 1026, b = 1024) + III outside F_0 0 (outside N' too: 0; 12 |Z(X)| = 0, 12 O(X) = 6144) + N' 28728 [the pieces overlap by 6144]; classes modulo 5: (8, 4, 4, 4, 4), modulo 7: (6, 4, 4, 4, 4, 2); [0, 0, 0, 0, 3, 3, 3, 3, 4, 4, 4, 4, 6, 6, 6, 6, 9, 9, 12, 12, 12, 12, 14, 14]
    (3) the multiset of Remark X24 (ii) on Z_25515: Z_25515: 3184180 bad signings = 2704156 + E 350064 + S' 6528 (4a + 6b = 10336 with a = 952, b = 1088) + III outside F_0 107808 (outside N' too: 101280; 12 |Z(X)| = 101280, 12 O(X) = 107808) + N' 28680 [the pieces overlap by 13056]; classes modulo 5: (8, 6, 4, 4, 2), modulo 7: (6, 6, 4, 2, 2, 2, 2); [1, 1, 1, 1, 2, 2, 5022, 5022, 5814, 5814, 12195, 12195, 13167, 13167, 13995, 13995, 14391, 14391, 17316, 17316, 18333, 18333, 21429, 21429]
    (4) the family of Remark L996' on Z_105: |N(X u Y)| = 1176; the exact form of (b) gives 141120; |II| = 141120
    (5) nine times the record of twenty-two with 1, 1 on Z_841995: first split (22, 2); III outside F_0 262996 (the column of (R2): 2 O(22) = 262996); N' 30800; all bad 2981540
    (6) twenty-one elements on Z_15, the class of nineteen (4,4,4,4,3) modulo 5 and the two single elements in its class of three: 3-split (19, 1, 1); bad 186806; N 0; bad with a sum other than +-3: 2050, of them outside N: 2050; |N'(D)| = 2050 (of 2178)

*AFTER THE SECOND LOOKS: the three rows of T14 and T16 against the rule; the two quotations cut out of their files by program; the multiset of twenty-one elements with 2050 that referee t24b wrote out in its second report (that referee's multiset, recounted here); referee t24a's arithmetic with the numbers of T22's Remark B as they were returned there* (`last_ref.py`, output `a-last.out`; 07:12:17 to 07:12:17 UTC, exit 0, error file empty), whole:

    (1) T14, proof of Theorem A14, line 134, row (7,4,3) (x = 4, y = 3, z = 7): the line has 280 and 32; NU(7) M(7) + NP(10) 2^4 = 8*35 + 2*16 = 280 + 32 = 312; the rule (R6'') with the minimum over the two orders: 308; (R6): 288
        its words, cut out by program (t14-quote.txt): (ε|C_4, −ε|C_3) ∈ N(seven): at most 8 signings of C_4 ∪ C_3; (ε|C_7, −ε|C_3) ∈ N(ten): of sum 0, σ(C_7) = σ(C_3), at most 35 ways: 280; or one of the at most 2 signings of N′, which fixes ε on C_7 ∪ C_3, and C_4 in at most 16 ways: 32.
        T16, proof of Theorem A16, line 180, row (9,4,3) (x = 4, y = 3, z = 9): the line has 1008, 128, "Together 1136"; NU(7) M(9) + NP(12) 2^4 = 1008 + 128 = 1136; (R6'') with the minimum: 1118; (R6): 1040
        T16, line 187, row (7,5,4) (x = 4, y = 5, z = 7): the line has 910, 128, "Together 1038"; NU(9) M(7) + NP(12) 2^4 = 910 + 128 = 1038; (R6'') with the minimum: 1038; (R6): 1014
    (2) T12, lines 106 to 109 (the statement of (8.11)), the line breaks taken out, has: "Changed after the second referee's report: the text as returned had 94" and "The 92 and its proof are the referee's (its change 4, offered)"
    (3) referee t24b's multiset of twenty-one elements on Z_105, [0, 3, 3, 7, 9, 15, 21, 24, 30, 42, 45, 48, 51, 66, 66, 69, 77, 87, 87, 93, 99]: 3-split (19, 1, 1); bad 186806; N 0; bad with a sum other than +-3: 2050, of them outside N: 2050; |N'(D)| = 2050; classes of the nineteen modulo 5: [4, 4, 4, 4, 3], the single elements modulo 5: [2, 2]
    (4) referee t24a's arithmetic: with O(18) = 9772 and O(20) = 35558 (the numbers of T22's Remark B as they were returned there): (18,6) reads 343152, (18,3,3) 355770, (20,4) 244276; all at most 501954: True

**What the tests reach and do not reach.** (1) *Counted and asserted from the definition:* 299 built multisets of twenty-four elements over all 61 first splits in the rows test (1 run) and 96 + 109 in the two families (52 first splits; a signing of II outside F_0 and E was met in 15 rows, a signing of III outside F_0 in 40); 14 named multisets of pairs; 987 multisets of twenty-one elements for Lemma L213 (i); 389 of twenty-four for L213 (ii), 529 for L195, 797 (with the climbs) for L996; 616 in the scans and 498 in the climbs of the row (18,4,2). (2) *No lemma number is met by a count*, except |E| (exact in every row of three even classes), the 30928 of three rows and the 107808 of (18,4,2) (Remark X24), and the piece 101616 of Remark R1842′ (iii). After the reports: Remark R1842′ (i) is met as an equality (10248, on the second referee's multiset) and the column III of (22,2) is attained (262996, the first referee's count), both recounted: `a-after.out`. The largest counts: Lemma L213 (i): 63338 of 65016 (of them 924 outside N, of 2178; the largest |N| met 62414 of 62838; after the reports: 2050 outside N on one built multiset of mine, `a-after.out`, and on the second referee's own multiset, on Z_105, which its second report writes out: `a-last.out`, (3)); L213 (ii): 184756 of 431996, and the count a + 2o met exactly with o > 0 in one built case (`a-exact.out`); L195: 145860 of 377412 (the term 3·48620 of the sub-case "C is (17,1,1)"), and 108108 in the kind of its top case on one built multiset (`a-exact.out`); L996: 141320 of 186268 in the climbs and 141338 on Z_15015 (`a-exact.out`), all with equal sums of the two classes of nine (of 151452); with unequal sums the largest count of my runs as returned was 1088 of 34816 (`a-fam-1.out`); the planner's family has 7120 and the second referee's 7660 (both recounted after the reports: `a-after.out`): (c)'s 34816 is more than four times above the largest count known; the row (18,4,2): 490232 of 495676 (the coordinator's multiset). (3) *The top cases of L213 (ii) and L195* take a number for ALL bad signings of the large class (215998; 57346); my built classes of twenty-one and nineteen elements with another 3-split have far fewer, so these cases are tested only as inequalities with much room. (4) *The rows test* meets few signings of II and III (its multisets are generic); the families meet them in more rows, by construction of one kind each. (5) *The search in the row (18,4,2)* is small: 616 multisets in complete scans of two neighbourhoods and 498 in climbs; **nothing above 3194388 was found in the row** (the largest count of the scans: 3194388; of the climbs from W18's class: 3184276). In the scans with one pair broken, 44 and 66 multisets tie the count and every other move loses 1536 or more; in the scans of whole pairs in the new digits all 44 and 66 multisets tie it: one move at a second level of 5 or of 7 gains nothing. The best multiset of the climbs has S′ = 0, III \ F_0 = 101184 (not the 101616 that W18's class allows with constant small classes) and N′ = 28872.

**Files** (all in `round24e/t24/`): the table `tables24.py` (output `tables24.out`) and `sens24.py` (`a-sens.out`); the counters `lib24t.py` (T22's `lib22.py`, unchanged), `tlib24.py` (T22's `tlib22.py`), `fast24.py` (`fast24.out`); the tests `tests24.py` (`a-rows-*.out`, `a-named.out`, `a-l213i-1.out`, `a-l213-*.out`, `a-l195-*.out`, `a-l996-*.out`), `tests24b.py` (`a-fam-1.out`), `r1842.py` (`a-r1842-named.out`, `a-scan-*.out`, `a-seed-*.out`), `scanpair.py` (`a-pscan-*.out`), `exact_rows.py` (`a-exact.out`), `guess259.py` (`a-guess.out`), and after the reports `after_ref.py` (`a-after.out`), after the second looks `last_ref.py` (`a-last.out`, `t14-quote.txt`, `t12-quote.txt`); the chains `run_all.sh`, `run_all2.sh`, `run_one.sh` and, after the reports, `run_all3.sh` with the times of every run (`*.start`, `*.end`, `*.exit`); the text's parts `part*.md`, `make_part3.py`, `make_tail.py`, `assemble.sh`, `make_final.sh`, `finish.sh`, `apply_after_exact.sh`, `verify_numbers.sh`; after the reports `revise1.py`, `revise2.py`, `revise3.py`, and the programs, parts and outputs as returned beside the changed ones (`*.as-returned.*`); after the second looks `revise4.py`, `revise5.py`, and the parts and programs as at the second look (`*.at-second-look.*`).

**The referees' own tests** (added after the reports; their counts, from their reports; their programs are in `../referee-t24a/` and `../referee-t24b/`; I did not run them). The second referee's counter, written from the definition, gave no failure on 2896 multisets and asserts what mine do not: the inclusions of Lemma L996 for every signing of II (957 multisets), Remark R1842′ (i), (ii) with b > 0 and (iii) signing by signing (751), Lemma L213 (i) signing by signing (310) and (ii) (216), Lemma L195 by case with the set III° of Remark L195′ formed from its definition (662), and the fact on four and on two elements (960 cases). The first referee's counter, by a criterion of its own, asserts the single terms of (R4) and of (R6), (R3) in its finer form (met with equality) and the clauses of Remark OS′ on targeted multisets of its two rows; its table program gives the table of statement 9 in every column of all 61 rows.
