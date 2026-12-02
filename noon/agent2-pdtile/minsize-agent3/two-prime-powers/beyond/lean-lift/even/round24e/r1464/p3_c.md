*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*


**(7) After the two referees' reports** (programs: `t_pairs24.py`, fifth form, the fourth kept as `t_pairs24.fourth-form.py`; `named3.py`; `test_row24.py`, third form, the second kept as `test_row24.second-form.py`; `hc24b.py`. The runs were launched as two chains of runs, one run after another, `chain5.sh` and `chain6.sh`, one process at a time, the longest run 200 seconds; two outputs, `t_pairs24-named-5.out` and `named2-5.out`, were made by single runs outside the chains, before `chain5.sh` was written (both are complete and younger than `t_pairs24.py`: said after referee r1464b's second report, its change 6); no assertion failed; the error files have 0 bytes.)

*The fifth form of the pair test* has every assertion of the fourth and, on the pairs themselves, what referee r1464a drew. With ρ the number of the pairs of 𝒫 that have no divisor of the definition at the level j_X (case (C2b)), **ASSERTED, the two inequalities for ρ and (O1) to (O4) for every pair of case (C2b), which is the statement's own scope, and (O5) and (O6) for every pair (X, Y)** (worded after referee r1464b's second report, its change 4; as revised: "ASSERTED for every pair (X, Y)"): |𝒫| − ρ ≤ ω·|Z_II(X)|, and ρ at most the frame's part of III; **(O1)** for X of 3-split (10,2,2): the larger set of R1064's Lemma A for (X_10, Y) has at most 828 pairs, |𝒫(X_10, Y)| ≤ 824, and ≤ 816 if v_Y ≤ j_10, ρ ≤ 4·|𝒫(X_10, Y)|, and |𝒫(X, Y)| ≤ 11856; **(O2)** for (6,6,2): ρ ≤ 2·1248 and |𝒫| ≤ 11496; **(O3)** for (8,4,2): the pairs of T16's Remark P86′ for (X_8, Y) number at most 208, ρ is at most 12 times their number, |𝒫| ≤ 11696, T16's Lemma S8's "M ≤ 40" where v_Y ≥ j_8, and the frame's part of III is at most 12·204, 12·160 in the split of sub-case (iii); **(O4)** for (6,4,4): the pairs of T16's Statement 66⁺ for (X_6, Y) number at most 56 (40 if O(X_6) = ∅) and ρ is at most 36 times their number; **(O5)**: |𝒫| > 11856 only if X is (6,4,4), |II(X) \ F_0| > 492, N′(X_6 ∪ D) ≠ ∅ and N′(X_6 ∪ D′) ≠ ∅; **(O6)**: |II(X)| is at most the number of its row, and at most 2178, for three classes. **Not asserted:** T18's Lemma 666 as a count of triples (only its consequence ρ ≤ 2496); the "at most 2 partners" of R1064's Lemma A⁺ signing by signing (only its sum 816); (U10). The runs are the six last rows of the table of (1): @@TOTAL5@@ pairs (X, Y), generators as before. By case, the largest met (the first 24 rows by the largest count):

@@FILE:tableC.md@@

The pairs of the large class of X with Y: @@CMD:cat fifthmax.txt | tr '\n' ';' | sed 's/;$/./; s/;/; /g'@@

*The referee's two pairs of its R5, recounted* (`named3.py`, output `named3.out`):

```
@@CMD:sed -n '1,2p' named3.out | cut -c1-300@@
```

So **the number 11600 of case (C1) is attained** (T14's multiset with Y six equal elements), and **the sub-case "(10,2,2), X_10 = (6,2,2), v_Y < j_6" has 11856**, as the sub-case "v_Y ≥ j_6, v_Y ≠ v_6" has; both pairs and both counts are the referee's, confirmed by mine. The named pairs of (2) under the fifth form (`t_pairs24-named-5.out`, `named2-5.out`) have the same counts as before.

*On twenty-four elements, the third form of `test_row24.py`.* Added, on every multiset: **the clause on the levels below j_0 as the text states it** (a signing bad at d with 0 < v_3(d) < j_0 is bad at the part of d prime to 3; referee r1464b's change 1); |N′(Y ∪ Z)| ≤ 2; **Remark S⁺ (ii)**: if N′(Y ∪ Z) = ∅, there is no signing of kind (b1) or (b2) and |S′| ≤ W⁺(A) − |N′(A)| ≤ 9120; **Remark S⁺ (i)**: W⁺(A) ≤ 9024. The referee's two multisets of its change 6 and two multisets of split level 2 (`test_row24.py after`, output `test_row24-after.out`; the lines of the classes left out):

```
@@CMD:grep -v '^   classes' test_row24-after.out | cut -c1-440@@
```

So **|N′(B)| = 30928 is reached inside the row** (the referee's multiset on Z_1155, with |N′(A′)| = 2178 beside it), and **|S′| = 8352 and W⁺(A) = 8864 occur** (its multiset on Z_105; the text as returned had met 8160 and 8704): the referee's counts, confirmed by mine. The two multisets of split level 2 give the clause on the levels below j_0 its cases (the numbers of the divisors and of the signings are in their lines). The named multisets and the built variants again under the third form (`test_row24-named-3.out`, `test_row24-variants-3.out`, `test_row24-variants2-3.out`): the same pieces as before, no failure. (The pair test inside every run of the third form is the fifth form of `t_pairs24.py`: so the assertions of Lemma P⁺ were held on the classes X, Y of these multisets too.) Random multisets of the row (`test_row24.py random 43 150`), its first line: "@@CMD:sed -n '1p' test_row24-random-43.out@@".

*The hand counts of the added statements* (`hc24b.py`, output `hc24b.out`; every number is asserted, none is only printed):

```
@@FILE:hc24b.out@@
```

*What is met of the added numbers.* Met: 11856 for (10,2,2) and 11496 for (6,6,2) (both exact now); 11600 of (C1); 30928, 2178 (for N′(A′)), 544, 71376 and 384384 inside the row, each alone; equality in the first inequality of Remark S⁺ (ii) (the coordinator's best multiset on Z_8505, where N′(Y ∪ Z) = ∅: 8160 = 8704 − 544; and, as referee r1464a notes, on referee r1464b's multiset on Z_105 too: 8352 = 8864 − 512). Not met: 11696 for (8,4,2) (the largest met is 11616, by me in the table of (1) and by the referee); 816, 204 and 160 (sub-case numbers, held from below only); 2178 of Fact II14; 11202 and 9120.

*Above 11856 in a run of the old generators.* The run `t_pairs24-climb-75.out` (generator `climb`, fifth form) met **11880** pairs in the case (6,4,4) (X seven pairs on Z_2835; its line is in that output), the first run of the five generators of `t_pairs24.py` to pass 11856; `deep644-36.out` met 11896 again. Both are within Lemma P⁺ (O5), which the program asserts on them: X of 3-split (6,4,4) with more than 492 signings in II(X) \ F_0 and both unions with a signing in N′.
