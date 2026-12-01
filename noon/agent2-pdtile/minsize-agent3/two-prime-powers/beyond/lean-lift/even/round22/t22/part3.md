*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

## 3. The tests

All counts are exact unless "by hash" is said: every signing of the object named, every divisor of the modulus, integer vectors (T18's tensor form of Z[ζ_d], `lib22.py`; `fast22.py` and `tlib22.py` first sieve by one random integer functional and then test the survivors with the whole vector, so that the random numbers change the running time only). A count "by hash" (the searches) is at least the true count, and every hash count that is reported as a result was recounted from the definition.

**The counting done first** (the brief's twenty minutes; with the scans it became more).
1. *The record, counted again.* `fast22.py` (T18's library in T20's fast form: not the counter `exactn.py` of the planner's count; `craft22d.py` I did not open) gives 836930 for the eleven pairs on Z_93555, by least divisor 1: 705432, 3: 87516, 5: 7692, 7: 512, 9: 28736, 11: 2, 15: 1920, 21: 128, 27: 3200, 81: 1280, 243: 512; and `test_rows22.py named` gives its pieces: equal sums 87516, the rest of II 2048, III outside F_0 33728, N′ 8206 (sum 131498), against the columns 87516, 4356, 35936, 8206 of the open row (18,2,2). The same run has the pieces of the planner's best multisets of my three rows of pairs: (14,6,2): 90090 + 2040 + 23712 + 7616 (the lemma allows 29232 for III); (12,8,2): 88704 + 1808 + 21792 + 7232 (26552); (10,10,2): 88200 + 256 + 21712 + 8204 (28368); and of (14,4,4): 100100 + 2176 + 20592 + 7616.
2. *Search A: two single elements in two different classes modulo 3* (`mix22.py 10 2 301 700 8000 836930 rand 2 8505 14175 19845 10395`: ten pairs and two single elements, so every multiset has a first split with two classes of odd size; annealing by hash): 4 starts and 22496 counts in 703 seconds; the best count on each modulus visited (Z_8505, Z_10395, Z_14175; no start fell on Z_19845) is 713636 = 705432 + 7692 + 512, recounted exactly: nothing but "sum 0" and N′. Too few starts to mean much; but the table now PROVES that no first split with a class of odd size has more than 828330 (the row (19,3)), so this part of the search is answered by Theorem A22.
3. *Search B: four single elements near the record, moduli with 11 and 25* (`mix22.py 9 4 302 700 8000 836930 both 0 93555 467775 seed=93555:…`, the record with two of its pairs taken as four single elements): 1 start and 7005 counts in 719 seconds; best 836416 on Z_467775 = Z_(3^5·5^2·7·11), first split (18,2,2), with four single elements, recounted exactly (by least divisor 1: 705432, 3: 87516, 7: 512, 9: 28224, 21: 128, 25: 7692, 27: 3840, 75: 1920, 243: 1152): 514 below the record. A by-product for the thinnest closed row: the best multiset with first split (16,4,2) that this run met (830264 by hash, four single elements), counted exactly with its pieces (`named_1642.py`): 830264 = 705432 + 124832, with equal sums 91520, the rest of II outside F_0 0 (column 3264), III outside F_0 25632 (column 28176), N′ 7680: 6334 below the row's 131166. (After the reports: the first referee's eleven pairs on Z_280665 have 833798 in that row, counted by me: Remark R1642′.)
4. *Complete scans of one neighbourhood* (`nbhd22.py`; new here): ONE pair {a, a} of a multiset of eleven pairs is replaced by two single elements a + x, a + y, where x and y run through 0 and all "one digit" moves (n/q)·t (q a prime power dividing the modulus n, 0 < t < p): every pair in turn, every unordered {x, y}. A move at a power of 3 can change the class modulo 3, so the scans hold first splits with odd classes too. On the two large lifted moduli (the record multiplied by 5 on Z_467775 and by 7 on Z_654885) only the pairs {x, y} with at least one move at the new prime were scanned (the other pairs give the multisets of the scan on Z_93555 again, multiplied by 5 or 7). Counts by hash; the base and the largest counts met are recounted from the definition.
   - `nbhd-record.out`: Z_93555: base count by hash 836930; 31 moves with 0, 48 divisors. 5445 multisets scanned in 251 seconds; counts by hash above the base: 0; equal to the base: 61, of them with two DIFFERENT moves (not a move of the pair): 0; the largest count with two different moves: 836928. the largest counts met (by hash), with the number of multisets: [(836930, 61), (836928, 715), (836890, 12), (836834, 6), (836802, 6), (836770, 6), (836418, 42), (836416, 220)]. the base recounted from the definition: 836930 EQUAL
     - pair 0 (a = 19483), moves 31185 and 31185: by hash 836930, recounted 836930 EQUAL; classes modulo 3 (18, 2, 2)
     - pair 0 (a = 19483), moves 62370 and 62370: by hash 836930, recounted 836930 EQUAL; classes modulo 3 (18, 2, 2)
     - pair 0 (a = 19483), moves 10395 and 10395: by hash 836930, recounted 836930 EQUAL; classes modulo 3 (18, 2, 2)
   - `nbhd-record-x5.out`: Z_467775: base count by hash 836930; 35 moves with 0, 72 divisors; only the pairs of moves with a move at [5]. 2772 multisets scanned in 171 seconds; counts by hash above the base: 0; equal to the base: 9, of them with two DIFFERENT moves (not a move of the pair): 0; the largest count with two different moves: 827318. the largest counts met (by hash), with the number of multisets: [(836930, 9), (836318, 12), (836278, 6), (836036, 3), (835478, 6), (834518, 6), (834486, 2), (832442, 12)]. the base recounted from the definition: 836930 EQUAL
     - pair 2 (a = 222700), moves 93555 and 93555: by hash 836930, recounted 836930 EQUAL; classes modulo 3 (18, 2, 2)
     - pair 2 (a = 222700), moves 187110 and 187110: by hash 836930, recounted 836930 EQUAL; classes modulo 3 (18, 2, 2)
     - pair 2 (a = 222700), moves 374220 and 374220: by hash 836930, recounted 836930 EQUAL; classes modulo 3 (18, 2, 2)
   - `nbhd-record-x7.out`: Z_654885: base count by hash 836930; 37 moves with 0, 72 divisors; only the pairs of moves with a move at [7]. 4158 multisets scanned in 236 seconds; counts by hash above the base: 0; equal to the base: 18, of them with two DIFFERENT moves (not a move of the pair): 0; the largest count with two different moves: 836290. the largest counts met (by hash), with the number of multisets: [(836930, 18), (836890, 12), (836834, 6), (836802, 6), (836770, 6), (836610, 36), (836546, 12), (836290, 894)]. the base recounted from the definition: 836930 EQUAL
     - pair 2 (a = 311780), moves 93555 and 93555: by hash 836930, recounted 836930 EQUAL; classes modulo 3 (18, 2, 2)
     - pair 2 (a = 311780), moves 187110 and 187110: by hash 836930, recounted 836930 EQUAL; classes modulo 3 (18, 2, 2)
     - pair 2 (a = 311780), moves 374220 and 374220: by hash 836930, recounted 836930 EQUAL; classes modulo 3 (18, 2, 2)
   - `nbhd-1444-x5.out`: Z_42525: base count by hash 835916; 25 moves with 0, 36 divisors. 3564 multisets scanned in 136 seconds; counts by hash above the base: 0; equal to the base: 83, of them with two DIFFERENT moves (not a move of the pair): 33; the largest count with two different moves: 835916. the largest counts met (by hash), with the number of multisets: [(835916, 83), (835884, 20), (835854, 4), (835826, 2), (835532, 8), (835416, 4), (835340, 405), (835052, 6)]. the base recounted from the definition: 835916 EQUAL
     - pair 0 (a = 75), moves 0 and 14175: by hash 835916, recounted 835916 EQUAL; classes modulo 3 (14, 4, 4)
     - pair 0 (a = 75), moves 0 and 28350: by hash 835916, recounted 835916 EQUAL; classes modulo 3 (14, 4, 4)
     - pair 0 (a = 75), moves 14175 and 14175: by hash 835916, recounted 835916 EQUAL; classes modulo 3 (14, 4, 4)
5. *What the search says.* Nothing above 836930. In the neighbourhood of the record on Z_93555 the 61 multisets that tie it are all moves of a whole pair (the same structure at another place), and every multiset with a broken pair has at most 836928, the record less its two signings at 11; with 25 and with 49 in the modulus nothing is gained (the lines above). Near the best multiset of (14,4,4) on Z_42525 no multiset of the scan exceeds its 835916; 33 multisets with a broken pair tie it (the two recounted have two elements that differ in the top digit of 3 only, and 33 = 11·3 is the number of such multisets in the scan). The counts of this part bound nothing from above.

**What each program ASSERTS, clause by clause** (every count below is exact: all signings of the object named, every divisor of the modulus, integer vectors; "by case": the count is asserted to be at most the number of the CASE of the proof in which the multisets lie, by their 3-splits and split levels, which is sharper than the lemma's number).

| statement | clause | asserted by | constant met? |
|---|---|---|---|
| Rules | (R0): every bad signing outside F_0 is in N′, II or III | `test_rows22.py`, every multiset | - |
| | (R1): for two classes II \ F_0 ⊂ N′(B) | `test_rows22.py` | - |
| | (R2), (R3), (R6): \|III \ F_0\| ≤ column | `test_rows22.py` | from below (table of the run) |
| | (R4): \|E\| = column, E ⊂ II; \|S′\| ≤ column (with (R4′)) | `test_rows22.py` | E exactly; S′ from below |
| | (R5), (R6): \|II\| ≤ column | `test_rows22.py` (II empty in every random multiset with such a first split); `named_rows22.py` | 48620 of 62838 ((R5), first split (20,1,1)); 12870 of 16668 ((R6), first split (17,3,2)) |
| L193 | (i): at most 17212 with a sum other than ±3; III = ∅; II: at most 48620 of sum ±3 and 544 others | `test_small22.py 19`, `named_l22.py` | 48620 met; 544 met (the built multiset); the 16668 of N: not probed (N = ∅ in every multiset of nineteen counted) |
| | (ii): by case (82738; 114692; 0 if the three do not split (1,1,1)) | `test_l22.py l193`, `named_l22.py`, `named_l22b.py` | not met (largest of my tests, and of the second referee's: 49708) |
| L175 | the class of seventeen: \|III(C)\| ≤ m(C) ≤ 9308; (15,1,1): III = ∅, 12870 and 136 | `test_small22.py 17`, `named_l22.py` | 12870 met; 136 met (the built multiset); 9308 not (6864) |
| | the pairs, by case (six cases, and the sub-case C = (15,1,1)) | `test_l22.py l175`, `named_l22.py`, `named_l22b.py` | the lemma: not met (largest of my tests as returned 39426; AFTER THE REPORTS the second referee's multiset on Z_945, counted by me: 42042, of the 48322 of its sub-case); the term 3·12870 + 6·136 = 39426 of the sub-case: met |
| S7 | every clause, by 3-split (and II ⊂ N for (5,2), (4,3), (6,1); the sums and the halves for (5,1,1), (3,3,1)) | `test_small22.py 7`; after the reports `named_after22.py` | in the run of the lemma as it stands (`t-small-7b.out`): 4, 12, 20, 18, 8 met, 12 of 16, 6 of the 8 of \|N\|, and 0 of the 2 of (3,2,2) (that 2 is met only in `t-small-7.out`, the run that asserted the first form of the lemma). AFTER THE REPORTS (the second referee's change 2): all eight constants are attained, by its three multisets, counted by me: \|III\| = 16 with \|II\| = 4 for (5,2) on Z_135; \|N\| = 8 on Z_105; \|II\| = 2 for (3,2,2) on Z_15 |
| L157 | the class of fifteen: \|II(C)\| ≤ T15's column, \|III(C)\| ≤ 2520; (13,1,1): 3432 and 34 | `test_small22.py 15`, `named_l22.py` | 3432 met; 34 met (the built multiset); 2796: 2772; 2520: 1848 |
| | the pairs, by case (three cases for each 3-split of the seven, with the SHARPER numbers of the second form, and the sub-case C = (13,1,1)) | `test_l22.py l157`, `named_l22.py`, `named_l22b.py` | the lemma: not met (largest of my tests as returned 35000; AFTER THE REPORTS the second referee's multiset on Z_945, counted by me: 37344, of the 44616 of its sub-case); the term 10·3432 + 20·34 = 35000 of the sub-case: met |
| P146 | Lemma K6 as used (\|O\| ≤ 2; O only at v ≥ j; at most 8 of sum 0 from the level on if O ≠ ∅) | `test_small22.py 6` | 2 and 8 met |
| | the class of fourteen: \|O_C\| ≤ the proof's number by 3-split; \|III(C)\| ≤ m(C); \|N′\| ≤ 34 | `test_small22.py 14` | from below |
| | the pairs, by case | `test_pairs22.py p146`, `named_pairs22.py` (as returned each pair was held against the number of its case by 3-splits and split levels or, if larger, the number of the case O_K = ∅: the program did not decide whether O_K is empty; AFTER THE REPORTS, the third referee's change 1, it decides it from the count, and the runs were made again: the block "Runs after the reports") | the lemma: not met (largest of my tests 12280; the third referee's pair on Z_2835, counted by me: 12536); the case "O_K = ∅": met (12280) |
| P128 | Lemma S8 as used ((\|O\|, M) by 3-split; O only at v ≥ j) | `test_small22.py 8` | (4,40), (8,24) met |
| | the class of twelve | `test_small22.py 12` | from below |
| | the pairs, by case | `test_pairs22.py p128`, `named_pairs22.py` (held as for P146, and mended in the same way) | not met (largest of my tests 11520; the third referee's pair on Z_405, counted by me: 11548) |
| M10 | (a) for every multiset; (b) by 3-split; \|O\| ≤ Theorem 5's numbers; \|N′\| ≤ 2 | `test_small22.py 10`; after the reports `named_after22.py` | 140, 120, 80, 72 met; the others from below in my runs (20 of 28; 18 of 34; 12 of 24; 12 of 36; 0 of 26; 0 of 24). AFTER THE REPORTS: Lemma M10′ has 20, 20, 12 at (7,3), (5,5), (5,3,2), each met by the third referee's multiset, counted by me |
| P1010 | the pairs, by case (the 3-split of the class that splits first; 13·13 pairs of 3-splits at equal levels) | `test_pairs22.py p1010`, `named_pairs22.py` (each pair held against the number of its own case, as returned too) | not met (largest of my tests 11112; the third referee's pairs on Z_405, counted by me: 11372 and 11368) |
| R1642, Remark C, Theorem A22 | every column and the row, for multisets of twenty-two elements with that first split | `test_rows22.py` | from below |
| the table's arithmetic | T20's 44 printed rows reproduced; the planner's 52 rows equal; the 52 rows evaluated a second time from the Rules' text | `tables22.py`, `rows_again.py` | - |
| 16. Remark R1642′ (ADDED) | \|S′\| ≤ 2720 when the class of two is congruent modulo the part of n prime to 3; the two named multisets with their pieces | `test_rows22.py … r1642` (asserted on every such multiset of the run); `named_after22.py` | 2720 met; 130622 not met (the multiset with 2720 has 126768 outside F_0); 833798 counted with its pieces |
| 17. Remark X (ADDED) | 8206 outside F_0 for (22), (21,1), (19,2,1); III \ F_0 equal to the column for five first splits | `named_after22.py` | met exactly, all eight |
| 18. Remark NN (ADDED) | the pairs with a common d, 9 \| d, and no common e > 1 prime to 3: at most the number of their case without "N with N" | `test_l22.py` (every pair of classes counted, runs after the reports); `named_nn22.py` | not met; on the second referee's two multisets on Z_945, where "N with N" is not empty: 38610 of the 42042 for (17,5) (the case without "N with N" has 39426) and 34320 of the 37344 for (15,7) (35000); the bounds 100270 and 95886 are asserted through the pairs of classes only, not on twenty-two elements from the definition |
| 19. Remark L157′ (ADDED) | the case j_K < j_C by 84080, 65464, 49252; the lemma's second number 87632 | `test_l22.py l157` (runs after the reports; each pair of classes against its case) | not met |
| 20. Remark OS (ADDED) | 65476, 122872, 133002 | `after22.py numbers` (arithmetic only); os(17) ≤ 15344 through `test_small22.py 17` as returned (all bad ≤ 15344 outside (15,1,1), at most 4584 with a sum other than ±3 under it) | from below |
| 21. Lemma M10′ (ADDED) | 20, 20, 12 at (7,3), (5,5), (5,3,2) | `test_small22.py 10` (run after the reports); `named_after22.py` | met exactly, all three (by the third referee's multisets) |
| 22. Remark P1010′ (ADDED) | each pair against the number of its own case with 40·m(C) + 2·(292 − m(C)) | `test_pairs22.py p1010` (runs after the reports), `named_after22.py` | not met (11372 of 14008) |
| 23. Remark P146′ (ADDED) | C = (10,2,2), O_K ≠ ∅, j_K > j_C: at most 13528 if j_K > j_X, 12984 if j_K ≤ j_X | `test_pairs22.py p146` (runs after the reports), `named_after22.py` | not met (the third referee's pair with 12536 lies in this case; by its report K splits "below every level of C", so j_K > j_X: 12536 of 13528) |
| 24. Remark B′ (ADDED) | the thresholds | `after22.py numbers` (arithmetic only) | - |

**The runs** (for each run the first line of its output, verbatim but for the list of moduli, which stands in the heading of its block, and cut before the multiset that it names; the output files, with the largest values by 3-split and the multisets, are in the folder).

*Single classes* (`test_small22.py SEED SECONDS R`; moduli Z_81, Z_243, Z_135, Z_405, Z_189, Z_567, Z_945, Z_1215; built from random trees of 3-splits or from small palettes of residues, each followed by neighbours):
- `t-small-6.out`: R = 6, seed 6: 66976 multisets in 60 seconds; no assertion failed.
- `t-small-7.out`: R = 7, seed 7: 125376 multisets in 100 seconds; no assertion failed.
- `t-small-7b.out`: R = 7, seed 71: 84236 multisets in 70 seconds; no assertion failed.
- `t-small-8.out`: R = 8, seed 8: 78724 multisets in 80 seconds; no assertion failed.
- `t-small-10.out`: R = 10, seed 10: 131380 multisets in 150 seconds; no assertion failed.
- `t-small-12.out`: R = 12, seed 12: 33814 multisets in 80 seconds; no assertion failed.
- `t-small-14.out`: R = 14, seed 14: 12550 multisets in 100 seconds; no assertion failed.
- `t-small-15.out`: R = 15, seed 15: 9618 multisets in 110 seconds; no assertion failed.
- `t-small-17.out`: R = 17, seed 17: 2172 multisets in 110 seconds; no assertion failed.
- `t-small-19.out`: R = 19, seed 19: 740 multisets in 150 seconds; no assertion failed.

*The pair lemmas* (`test_pairs22.py`: pairs of classes from random trees or palettes on Z_81, Z_243, Z_729, Z_135, Z_405, Z_1215, Z_189, Z_567, each followed by a climb of 40 steps; then with an extremal class C fixed (T14's best fourteen on Z_945, Z_2835, Z_8505; T12's best twelve and N1's ten on Z_135, Z_405, Z_1215, Z_945) and the other class built and climbed; `named_pairs22.py`):
- `t-p146-1.out`: p146: sizes (14, 6), seed 1: 7121 counts in 200 seconds, no assertion failed; the lemma's number 14616; the largest count met 11344
- `t-p128-2.out`: p128: sizes (12, 8), seed 2: 9982 counts in 200 seconds, no assertion failed; the lemma's number 13276; the largest count met 10848
- `t-p1010-3.out`: p1010: sizes (10, 10), seed 3: 11654 counts in 200 seconds, no assertion failed; the lemma's number 14184; the largest count met 10368
- `t-p146-seeded.out`: p146: sizes (14, 6), seed 11, the class C fixed (scaled from Z_945): 1115 counts in 100 seconds, no assertion failed; the lemma's number 14616; the largest count met 12280
- `t-p128-seeded.out`: p128: sizes (12, 8), seed 12, the class C fixed (scaled from Z_45): 2705 counts in 100 seconds, no assertion failed; the lemma's number 13276; the largest count met 11520
- `t-p1010-seeded.out`: p1010: sizes (10, 10), seed 13, the class C fixed (scaled from Z_45): 2924 counts in 100 seconds, no assertion failed; the lemma's number 14184; the largest count met 11112
- `named_pairs22.py`: P146: T14's best fourteen (4046 bad signings) with six equal elements, Z_945: 12280 pairs (|O_C| = 614; 3-splits (1, (10, 2, 2)) and (None, (6,))); the lemma: at most 14616
- `named_pairs22.py`: P146: the best pair of test_pairs22.py p146, seed 1, Z_405: 11344 pairs (|O_C| = 548; 3-splits (1, (10, 2, 2)) and (3, (2, 2, 2))); the lemma: at most 14616
- `named_pairs22.py`: P128: the best pair of test_pairs22.py p128, seed 2, Z_243: 10848 pairs (|O_C| = 144; 3-splits (1, (8, 2, 2)) and (4, (4, 2, 2))); the lemma: at most 13276
- `named_pairs22.py`: P1010: N1's ten elements on Z_45 (292 bad signings) with ten equal elements, Z_45: 10080 pairs (|O_C| = 40; 3-splits (1, (6, 2, 2)) and (None, (10,))); the lemma: at most 14184
- `named_pairs22.py`: P1010: the best pair of test_pairs22.py p1010, seed 3, Z_243: 10368 pairs (|O_C| = 32; 3-splits (1, (4, 4, 2)) and (2, (4, 4, 2))); the lemma: at most 14184

*The rows of two odd classes* (`test_l22.py`, built multisets on Z_81, Z_243, Z_135, Z_405, Z_945, Z_1215; "def": counted from the definition over all 4194304 signings and, asserted equal, by pairs; "pairs": by pairs with a climb of 20 steps; "flat": mostly one residue at the primes other than 3, on Z_243, Z_405, Z_1215 and, by pairs, Z_729; `named_l22.py`, `named_l22b.py`: built multisets on Z_315 and Z_945):
- `t-l193-def.out`: l193 on built multisets, mode def, seed 6: 267 multisets in 150 seconds (60 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 114692; the largest |III \ F_0| met 48620
- `t-l193-pairs.out`: l193 on built multisets, mode pairs, seed 5: 693 multisets in 153 seconds (9 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 114692; the largest |III \ F_0| met 48620
- `t-l193-def-flat.out`: l193 on built multisets, mode def, seed 24: 145 multisets in 100 seconds (21 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 114692; the largest |III \ F_0| met 48620
- `t-l193-pairs-flat.out`: l193 on built multisets, mode pairs, seed 21: 483 multisets in 100 seconds (8 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 114692; the largest |III \ F_0| met 48620
- `t-l175-def.out`: l175 on built multisets, mode def, seed 2: 334 multisets in 150 seconds (44 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 100960; the largest |III \ F_0| met 38610
- `t-l175-pairs.out`: l175 on built multisets, mode pairs, seed 4: 1386 multisets in 131 seconds (13 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 100960; the largest |III \ F_0| met 38610
- `t-l175-def-flat.out`: l175 on built multisets, mode def, seed 25: 204 multisets in 100 seconds (35 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 100960; the largest |III \ F_0| met 38610
- `t-l175-pairs-flat.out`: l175 on built multisets, mode pairs, seed 22: 924 multisets in 100 seconds (6 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 100960; the largest |III \ F_0| met 38610
- `t-l157-def.out`: l157 on built multisets, mode def, seed 1: 346 multisets in 151 seconds (42 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 88888; the largest |III \ F_0| met 34320
- `t-l157-pairs.out`: l157 on built multisets, mode pairs, seed 3: 1680 multisets in 130 seconds (9 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 88888; the largest |III \ F_0| met 34320
- `t-l157-def-flat.out`: l157 on built multisets, mode def, seed 26: 211 multisets in 100 seconds (19 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 88888; the largest |III \ F_0| met 34320
- `t-l157-pairs-flat.out`: l157 on built multisets, mode pairs, seed 23: 1323 multisets in 101 seconds (9 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 88888; the largest |III \ F_0| met 34320
- `named_l22.py`: L193: II(C) has 48620 signings of sum +-3 and 544 others (C has no signing bad at a d with 27 | d: none divides 315); K has 2 signings bad at some d with 9 | d; |III(B) \ F_0| = 49708 by pairs, 49708 from the definition; expected 1*48620 + 2*544 = 49708
- `named_l22.py`: L175: II(C) has 12870 signings of sum +-3 and 136 others (C has no signing bad at a d with 27 | d: none divides 315); K has 6 signings bad at some d with 9 | d; |III(B) \ F_0| = 39426 by pairs, 39426 from the definition; expected 3*12870 + 6*136 = 39426
- `named_l22.py`: L157: II(C) has 3432 signings of sum +-3 and 34 others (C has no signing bad at a d with 27 | d: none divides 315); K has 20 signings bad at some d with 9 | d; |III(B) \ F_0| = 35000 by pairs, 35000 from the definition; expected 10*3432 + 20*34 = 35000
- `named_l22b.py`: U1 (L157): 3-splits (3, (13, 1, 1)) of C and (2, (5, 2)) of K: |III(B) \ F_0| = 21000 by pairs, 21000 from the definition; expected 6·3432 + 12·34 = 21000; the number of the case: 88888
- `named_l22b.py`: U2 (L157): 3-splits (2, (13, 2)) of C and (3, (5, 1, 1)) of K: |III(B) \ F_0| = 18480 by pairs, 18480 from the definition; expected 10·1848 = 18480; the number of the case: 87632
- `named_l22b.py`: U3 (L175): 3-splits (3, (15, 1, 1)) of C and (2, (3, 2)) of K: |III(B) \ F_0| = 26284 by pairs, 26284 from the definition; expected 2·12870 + 4·136 = 26284; the number of the case: 78472
- `named_l22b.py`: U4 (L175): 3-splits (2, (15, 2)) of C and (3, (3, 1, 1)) of K: |III(B) \ F_0| = 20592 by pairs, 20592 from the definition; expected 3·6864 = 20592; the number of the case: 90636
- `named_l22b.py`: U5 (L193): 3-splits (2, (17, 2)) of C and (3, (1, 1, 1)) of K: |III(B) \ F_0| = 25740 by pairs, 25740 from the definition; expected 1·25740 = 25740; the number of the case: 114692

*The rows* (`test_rows22.py`, moduli Z_135, Z_405, Z_945, Z_2835; every multiset counted over all 4194304 signings at every divisor):
- `t-rows-lem.out`: seed 31 kind lem moduli [135, 405, 945, 2835]: 188 multisets in 301 seconds; no assertion failed
- `t-rows-built.out`: seed 32 kind built moduli [135, 405, 945, 2835]: 369 multisets in 501 seconds; no assertion failed
- `t-rows-all.out`: seed 33 kind all moduli [135, 405, 945, 2835]: 219 multisets in 302 seconds; no assertion failed
- `t-rows-even.out`: seed 34 kind even moduli [135, 405, 945, 2835]: 190 multisets in 200 seconds; no assertion failed
- `named_rows22.py`: V1 (R5): first split (20, 1, 1): |II| = 48620 (expected 48620; column 62838); N' 0; bad outside F_0 48620 (row 71044)
- `named_rows22.py`: V2 (R6): first split (17, 3, 2): |II| = 12870 (expected 12870; column 16668); N' 0; bad outside F_0 12870 (row 94450)

*The table* (`tables22.py`, `rows_again.py`):
- twenty: the 44 first numbers of T20's printed table are reproduced (asserted)
- the planner's printed table by the Rules alone: 52 rows read, 0 differ from mine
- the 52 rows by the Rules, evaluated a second time from the text of the Rules: equal to tables22.py column by column (asserted)

The run `lem` (the six first splits that close by a lemma of this text, and (16,4,2); built multisets and neighbours of the planner's best multisets), its whole table:

| first split | multisets | II other: met / column | III: met / column | N': met | bad outside F_0: met / row |
|---|---|---|---|---|---|
| (19,3) | 17 | 0 / 0 | 34320 / 114692 | 0 | 34320 / 122898 |
| (17,5) | 20 | 0 / 0 | 38610 / 100960 | 6336 | 38610 / 109166 |
| (15,7) | 22 | 0 / 0 | 34320 / 97296 | 0 | 34320 / 105502 |
| (16,4,2) | 18 | 0 / 3264 | 0 / 28176 | 0 | 91520 / 131166 |
| (14,6,2) | 33 | 2240 / 2720 | 23712 / 29232 | 8172 | 123370 / 130248 |
| (12,8,2) | 41 | 2032 / 4262 | 21792 / 26552 | 7712 | 119520 / 127724 |
| (10,10,2) | 37 | 480 / 4064 | 21712 / 28368 | 8204 | 117604 / 128838 |

The run `even` (first splits with classes of even sizes only; pairs with residues from small palettes), the rows of (16,4,2) and of the six open rows (the whole table is in `t-rows-even.out`):

| first split | multisets | II other: met / column | III: met / column | N': met | bad outside F_0: met / row |
|---|---|---|---|---|---|
| (18,2,2) | 12 | 0 / 4356 | 25344 / 35936 | 0 | 112860 / 136014 |
| (16,4,2) | 12 | 0 / 3264 | 14976 / 28176 | 0 | 106496 / 131166 |
| (14,4,4) | 13 | 0 / 3264 | 11808 / 22104 | 6720 | 111908 / 133674 |
| (12,6,4) | 13 | 0 / 3400 | 5376 / 22224 | 7200 | 108180 / 134810 |
| (10,8,4) | 13 | 0 / 4532 | 0 / 21024 | 0 | 100800 / 134562 |
| (10,6,6) | 13 | 0 / 3808 | 1920 / 30496 | 7200 | 112350 / 145740 |
| (8,8,6) | 13 | 0 / 5202 | 1728 / 26344 | 6720 | 110336 / 143368 |

The runs `built` and `all` have 51 and 51 first splits with at least one multiset counted (all but (22)). In them the column "II other" was met above 0 only in these rows (met/column): `built`: none; `all`: (10,8,4): 128/4532. So for a first split with a single element ((R5)) or of mixed parity ((R6)) no random multiset of mine has a signing in II; the two built multisets of `named_rows22.py` (above) are the only probes of those two columns.

**Runs after the reports** (ADDED AFTER THE REPORTS; one process at a time; the first line of each output as above, and for the runs of `test_l22.py` and of the row (16,4,2) the line of the new assertion too).

*The pair lemmas, with the mended case function* (`test_pairs22.py`: whether O_K is empty is decided from the count, so each pair is held against the number of its OWN case; for P1010 the case numbers of Remark P1010′ and Lemma M10′, for P146 the top case by Remark P146′; moduli as before, then the extremal class C fixed as before):
- `a-p146.out`: p146: sizes (14, 6), seed 41: 4191 counts in 70 seconds, no assertion failed; the lemma's number 14216; the largest count met 11376
- `a-p128.out`: p128: sizes (12, 8), seed 42: 4509 counts in 70 seconds, no assertion failed; the lemma's number 13276; the largest count met 10512
- `a-p1010.out`: p1010: sizes (10, 10), seed 43: 5572 counts in 70 seconds, no assertion failed; the lemma's number 14008; the largest count met 10368
- `a-p146-seeded.out`: p146: sizes (14, 6), seed 44, the class C fixed (scaled from Z_945): 792 counts in 50 seconds, no assertion failed; the lemma's number 14216; the largest count met 12280
- `a-p128-seeded.out`: p128: sizes (12, 8), seed 45, the class C fixed (scaled from Z_45): 1880 counts in 50 seconds, no assertion failed; the lemma's number 13276; the largest count met 11216
- `a-p1010-seeded.out`: p1010: sizes (10, 10), seed 46, the class C fixed (scaled from Z_45): 1483 counts in 50 seconds, no assertion failed; the lemma's number 14008; the largest count met 10776

*A class of ten with the numbers of Lemma M10′* (`test_small22.py 47 40 10`):
- `a-small-10.out`: R = 10, seed 47: 44664 multisets in 40 seconds; no assertion failed.
  - (7,3) 3327 {'O': 20, 'N': 254, "N'": 2, 'II': 0, 'III': 40, 'bad': 272, 'M': 20}
  - (5,5) 1663 {'O': 18, 'N': 252, "N'": 0, 'II': 0, 'III': 36, 'bad': 270, 'M': 18}
  - (5,3,2) 2907 {'O': 12, 'N': 254, "N'": 2, 'II': 6, 'III': 24, 'bad': 264, 'M': 12}

*The rows of two odd classes* (`test_l22.py`, mode pairs, "flat"; l157 and l175 on Z_243, Z_729, Z_405, Z_1215, l193 on Z_243, Z_405, Z_1215; l157 against the case numbers of Remark L157′; every pair of classes also against the number of its case without "N with N", Remark NN):
- `a-l157.out`: l157 on built multisets, mode pairs, seed 48: 882 multisets in 51 seconds (5 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 87632; the largest |III \ F_0| met 34320
  - AFTER THE REPORTS: the pairs with a common d, 9 | d, and no common divisor e > 1 prime to 3: asserted at most the number of their case without "N with N"; the largest count met 34320
- `a-l175.out`: l175 on built multisets, mode pairs, seed 49: 546 multisets in 50 seconds (3 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 100960; the largest |III \ F_0| met 38610
  - AFTER THE REPORTS: the pairs with a common d, 9 | d, and no common divisor e > 1 prime to 3: asserted at most the number of their case without "N with N"; the largest count met 38610
- `a-l193.out`: l193 on built multisets, mode pairs, seed 50: 189 multisets in 40 seconds (3 starts ended with a signing of III outside F_0), no assertion failed; the lemma's number 114692; the largest |III \ F_0| met 48620
  - AFTER THE REPORTS: the pairs with a common d, 9 | d, and no common divisor e > 1 prime to 3: asserted at most the number of their case without "N with N"; the largest count met 48620

*The row (16,4,2)* (`test_rows22.py 51 90 r1642 945 2835 8505`: neighbours of the first referee's multiset with 2720 on Z_25515, and pairs from palettes; every multiset over all 4194304 signings):
- `a-rows-1642.out`: seed 51 kind r1642 moduli [945, 2835, 8505]: 47 multisets in 90 seconds; no assertion failed
  - (16,4,2) with the class of two congruent modulo the part of n prime to 3: 44 multisets, the largest rest of II met 2720, asserted at most 2720
  - | (16,4,2) | 47 | 2720 / 3264 | 28176 / 28176 | 8172 | 126768 / 131166 |

*The multisets that the referees name, counted by me* (`named_after22.py`; its whole output but for the lists of twenty-two elements, which are in the program):
- the second referee: the constants of Lemma S7 (3-split, |N|, |II|, |III|)
  - [0, 27, 54, 126, 63, 1, 1] on Z_135: 3-split (5, 2), |N| = 6, |II| = 4, |III| = 16
  - [96, 24, 57, 69, 9, 63, 60] on Z_105: 3-split (7,), |N| = 8, |II| = 0, |III| = 0
  - [0, 1, 2, 3, 7, 9, 11] on Z_15: 3-split (3, 2, 2), |N| = 0, |II| = 2, |III| = 0
- the third referee: Lemma M10 (b) at (7,3), (5,5), (5,3,2) (3-split, signings of sum 0 bad from the split level on)
  - [0, 0, 0, 0, 0, 1, 3, 4, 6, 7] on Z_9: 3-split (7, 3), M = 20 (Lemma M10 (b): 28; after the reports: 20)
  - [0, 1, 3, 10, 13, 24, 27, 34, 36, 37] on Z_45: 3-split (5, 5), M = 20 (Lemma M10 (b): 34; after the reports: 20)
  - [0, 0, 0, 1, 2, 2, 9, 10, 18, 19] on Z_27: 3-split (5, 3, 2), M = 12 (Lemma M10 (b): 24; after the reports: 12)
- the third referee: pairs of classes (pairs bad at one common divisor, not both of sum 0)
  - P146: Z_2835, 3-splits (1, (10, 2, 2)) and (4, (2, 2, 2)): 12536 pairs (the lemma, with what is added after the reports: at most 14216)
  - P128: Z_405, 3-splits (1, (8, 2, 2)) and (4, (4, 2, 2)): 11548 pairs (the lemma, with what is added after the reports: at most 13276)
  - P1010: Z_405, 3-splits (3, (6, 2, 2)) and (1, (6, 2, 2)): 11372 pairs (the lemma, with what is added after the reports: at most 14008)
  - P1010: Z_405, 3-splits (2, (6, 2, 2)) and (1, (4, 4, 2)): 11368 pairs (the lemma, with what is added after the reports: at most 14008)
- the second referee: two multisets on Z_945 for the rows (17,5) and (15,7)
  - (17,5): 3-split (17, 5) at level 1, classes (3, (15, 1, 1)) and (3, (3, 1, 1)): |III \ F_0| = 42042, of them in N'(B) 3432; N'(B) = 6006; bad outside F_0 = 44616; bad in all 750048
  - (15,7): 3-split (15, 7) at level 1, classes (3, (13, 1, 1)) and (3, (5, 1, 1)): |III \ F_0| = 37344, of them in N'(B) 3024; N'(B) = 6756; bad outside F_0 = 41076; bad in all 746508
- the first referee: the row (16,4,2)
  - eleven pairs on Z_280665: (16, 4, 2): 833798 bad signings = 705432 + 128366; equal sums 91520, the rest of II 2176, III outside F_0 26496, N' 8174
  - Z_25515 (27 times T16's best sixteen, four equal elements, two equal elements): (16, 4, 2): 832200 bad signings; equal sums 91520, the rest of II 2720 (2720 when the class of two is two congruent elements; column 3264), III outside F_0 28176 (column 28176), N' 7616
- the first referee: the rows (22), (21,1), (19,2,1) are exact
  - the record modulo 385, on Z_385: 3-split (22,), bad outside F_0 8206, N' 8206
  - lifted to Z_1155 with the classes [0, 1] modulo 3: 3-split (21, 1), bad outside F_0 8206, N' 8206
  - lifted to Z_1155 with the classes [0, 1, 2] modulo 3: 3-split (19, 2, 1), bad outside F_0 8206, N' 8206
- the first referee: the column III of (R2) is attained when the small classes have two or four elements
  - nine times a best multiset of 20 elements with [1, 1], on Z_25515: 3-split (20, 2), III outside F_0 68868 (column 68868), 778148 bad signings
  - nine times a best multiset of 18 elements with [1, 1, 1, 1], on Z_25515: 3-split (18, 4), III outside F_0 53904 (column 53904), 763720 bad signings
  - nine times a best multiset of 18 elements with [1, 1, 2, 2], on Z_25515: 3-split (18, 2, 2), III outside F_0 35936 (column 35936), 834420 bad signings
  - nine times a best multiset of 16 elements with [1, 1, 1, 1, 2, 2], on Z_8505: 3-split (16, 4, 2), III outside F_0 28176 (column 28176), 831176 bad signings
  - nine times a best multiset of 14 elements with [1, 1, 1, 1, 2, 2, 2, 2], on Z_8505: 3-split (14, 4, 4), III outside F_0 22104 (column 22104), 834062 bad signings
- no assertion failed

*Remark NN on the second referee's two multisets* (`named_nn22.py`):
- (17,5) on Z_945, classes (3, (15, 1, 1)) and (3, (3, 1, 1)): |III \ F_0| = 42042; of them with no common divisor e > 1 prime to 3 of the two parts: 38610 (the number of the case without "N with N": 39426)
- (15,7) on Z_945, classes (3, (13, 1, 1)) and (3, (5, 1, 1)): |III \ F_0| = 37344; of them with no common divisor e > 1 prime to 3 of the two parts: 34320 (the number of the case without "N with N": 35000)

*The numbers of the statements 16 to 24* (`after22.py numbers`, arithmetic only; its whole output is `after22-numbers.out`):
- P1010 after the reports: 14008
- the row (10,10,2) then: 128486 (3012 to spare)
- P146 after the reports: 14216; the top case (10,2,2): j_K > j_X 13528, j_K <= j_X 12984
- the row (14,6,2) then: 129448 (2050 to spare)
- L157 after the reports (E1): first form 97296, second form 87632; j_K < j_C: (5,2) 84080, (4,3) 65464, (3,2,2) 49252
- without the pairs "N with N" (E4): (17,5): 92064, row 100270; (15,7): 87680, row 95886
- os(17) <= 15344, os(19) <= 57346 (E6): PP(17,3) = 32738, the column III of (17,3,2) = 65476 (for 69576); PP(19,3) = 122872; PP(17,5) = 133002

**What the tests do not reach** (brought up to date after the reports; the second referee's changes 2 and 3 and the third's change 2 are made here). (1) *No lemma number is met.* The largest counts OF MY TESTS as returned against the numbers: P146: 12280 of 14616 (12280 = 614·20 is the exact count for T14's best fourteen with six equal elements: the case "O_K = ∅" of the proof at its number; another pair has 12252 against the 13412 of its case); P128: 11520 of 13276 (T12's best twelve fixed, the class of eight (4,2,2) splitting first: its case has 12688); P1010: 11112 of 14184 (N1's ten fixed, the other class (4,4,2) splitting first: its case has 12032; 10080 = 40·252 for N1's ten with ten equal elements); L193: 49708 of 114692; L175: 39426 of 100960; L157: 35000 of 97296 (88888). **Larger counts exist, by the referees' multisets, counted by me after the reports** (`named_after22.py`): 12536 for fourteen with six, 11548 for twelve with eight, 11372 for ten with ten (the third referee's pairs: so, in its words, "the three lemma numbers are at most 2080, 1728, 2812 above the truth"); 42042 for (17,5) and 37344 for (15,7) (the second referee's multisets on Z_945). The second referee's reason why my built multisets fell short, in its words: "the three built multisets of `named_l22.py` live on Z_315 with both split levels at 2, so the term "N with N" of the proofs (2·4448; 8·1202) is empty there by construction. With both split levels at 3 it is not." (Of its 42042 and 37344, 3432 and 3024 signings lie in N′(B): counted.) So the six numbers are bounds, probably far from sharp; the tests show that no case of a proof is exceeded and that the terms of the proofs occur. (2) *The largest cases of L193, L175, L157 are far from anything counted*: they need a large class that is NOT of the main 3-split and has many bad signings (57346 of nineteen, 15344 of seventeen, 4384 of fifteen are bounds of other texts, not counts), all of them at the split level of the small class. And the multisets of nineteen elements of `test_small22.py` have N = ∅ throughout (the moduli of the tests have 5 and 7 at most once), so of Lemma L193 (i) the 16668 is not probed at all; its 544 is (the built multiset of `named_l22.py` has 544 signings of II(C) with a sum other than ±3). What IS met exactly, by built multisets and from the definition: the term "II with II at equal split levels under the main 3-split of the large class" of each of the three proofs (49708 = 48620 + 2·544; 39426 = 3·12870 + 6·136; 35000 = 10·3432 + 20·34: `named_l22.py`), and five terms at unequal split levels (`named_l22b.py`: the lines above). (3) *Lemma S7 and Lemma M10 (b)* (changed after the second referee's report, its change 2: as returned this said that the 16 of S7 and the 8 of |N| "may not be sharp"): all eight constants of Lemma S7 are attained, by the second referee's three multisets (counted by me); in my own run of the lemma as it stands the 16 is met with 12, |N| ≤ 8 with 6 and the 2 of (3,2,2) with 0. Of Lemma M10 (b), 140, 120, 80, 72 are met; 28, 34, 24 at (7,3), (5,5), (5,3,2) are not sharp (Lemma M10′: 20, 20, 12, each attained); 26, 24, 36 at (8,1,1), (6,3,1), (4,3,3) are met from below only (0, 0, 12), and by the third referee's lead, not proved, they may be 0, 0, 12. (4) *The rows*: `test_rows22.py` counts every multiset over all 4194304 signings, so the runs are short: a few multisets for each first split (the tables of the runs say how many); the row (16,4,2), closed with 332 to spare, is met at 128366 of 131166 (the first referee's multiset with 833798, counted by me after the reports; my own best as returned was 124832, `named_1642.py`); its column 3264 for the rest of II is met with 2720 (Remark R1642′) and its column III exactly (Remark X); the columns II of (R5) and (R6) are probed only by the two built multisets of `named_rows22.py` (48620 of 62838; 12870 of 16668): no random multiset of mine has a signing in II for a first split with a single element or of mixed parity. (5) *Lemma N22's 8206* is asserted on every multiset counted and met by the record, and after the reports by the three multisets of Remark X (i). (6) Moduli of the tests of the lemmas: 3^a·m with m | 35; no test of mine of a row lemma on a modulus with 25, 49, 11 or 13 (the scans have them; by its report the third referee's pair tests have such moduli).

**Files** (all in `round22/t22/`): the table and the case lists `tables22.py` (output `tables22.out`), `rows_again.py`; the counters `lib22.py`, `fast22.py`, `tlib22.py`; the tests `test_small22.py`, `test_pairs22.py`, `named_pairs22.py`, `test_l22.py`, `named_l22.py`, `named_l22b.py`, `test_rows22.py`, `named_rows22.py`, `named_1642.py` (outputs `t-*.out`, `named_*.out`); the searches `mix22.py` (`s-A-10-2-odd.out`, `s-B-9-4-seed.out`), `nbhd22.py` (`nbhd-*.out`; `nbhd-record.first-run.out` is the first run of the scan on Z_93555, before the program counted the ties that break the pair); the text is put together from `part*.md`, `p3_*.md` by `make_part3.sh` and `assemble.sh`. AFTER THE REPORTS: `after22.py` (the sharper case numbers of the statements 16 to 24; output `after22-numbers.out`), `named_after22.py` (the referees' multisets counted; `named_after22.out`), `named_nn22.py` (Remark NN on two of them), the runs `a-*.out`; `test_pairs22.py`, `test_l22.py`, `test_small22.py`, `test_rows22.py` were extended after the reports, and their forms as returned are kept as `*.as-returned.py`; the parts as returned as `*.as-returned.md`; the text as returned is `result.as-returned.md`.
