## 3. The tests

Every count is exact, from the definition, in integers. Programs, all in my folder: `r1284lib.py` (R1084's library, copied: badness at a divisor d by "Φ_d divides Σ ε_b x^b exactly if the product with the polynomials x^(d/p) − 1, p the primes of d, vanishes modulo x^d − 1"; the split level and the classes; the set Π(X, Y) from its definition); `t_pairs.py` (Lemma A128 and the facts it uses on pairs of a class of twelve and a class of eight: R1084's test with this text's case list); `t_named.py` (six named pairs: five built ones and the two classes of the known multiset); `t_weights.py` (the weights of Lemmas S1284 and S1284⁺ on twelve and on sixteen elements alone); `pieces1284.py` (the pieces E, S_X, S_Y, S_ZD, III°, N′ of a multiset of twenty-four elements over all 16777216 signings, on the rows of the sums at the residues, badness by the integer forms of `exactn.py`, a counter that shares no routine with `r1284lib.py`); `t_row.py` (the row's statements on multisets of twenty-four elements); `lift25.py`, `lift25b.py` (the known multiset and its lifts); `second.py` (a second count of four totals by `twenty-four/exactmulti.py`); `cross.py` (the two criteria against each other on one lift); `hc.py` (the arithmetic of the proofs); `assemble.py` (puts this text together from `parts/` and the outputs, so that no count of the tables and blocks below is typed). (`t_pairs-try.out` is a first run of forty seconds, not in the tables.) **What the helper scripts changed, and which outputs are older than the program they came from** (said after the reports, referee r1284b's change 4; the times are those of my own files, by command; as returned the text said only that `edit_named.py` and the files `fix_*.py` "are helpers of the writing and compute nothing that is claimed"): `fix_pairs2.py` added the family *x75* to `t_pairs.py` (the file's time is 06:12:37) after the four runs `pairs-top-2`, `pairs-top5-3`, `pairs-forced5-4`, `pairs-forced-5` (05:49:44 to 06:04:45; 53574 of the 139472 pairs of classes); `fix_weights.py` added the family *twelve-built* to `t_weights.py` (06:12:37) after `weights-twelve` and `weights-sixteen` (06:08:23, 06:12:23); `fix_row.py` added one statistic to `pieces1284.py` and to `t_row.py` (06:12:50) after the five outputs of `lift25.py` (`lift-base`, `lift-pairs25`, `lift-eleven`, `lift-seven49`, `lift-singles25`: 06:05:01 to 06:06:22). None of these three changes touches an assertion or a count; I kept no earlier versions of the programs. The other helpers: `fix_lift.py` (the "spec" in what `lift25.py` prints, before its first run); `fix_hc.py` and `fix_final.py` (more sums asserted in `hc.py`; `hc.out` is of the last version); `edit_named.py` and `fix_named2.py` (the pairs (e) and (k) of `t_named.py`; `named.out` is of the last version); `fix_asm*.py` (`assemble.py`); `fix_parts.py` and `fix_final.py` (two parts of the text). The runs did not overlap. After the reports the programs of the text as returned were not changed (the new counts are by new programs, (7) below), but for `hc.py`, which has more sums, and `assemble.py`. Every run went through the 2 GB wrapper, one process at a time; every `.err` file is empty.

**What is asserted, clause by clause.**

| statement | clause | asserted by a program of mine? | on what |
|---|---|---|---|
| Lemma A128 | the number of each case: (C1); (C2) by the 3-split of Y; (C3) by the 3-split of X with the sub-cases of (8,2,2), (6,4,2), (7,5); (C3′) | yes, as the largest value of the case by the 3-split (`C2TAB[spY] + 32*nN`, `SUB822[spY]` and so on), NOT as the formula in the pair's own numbers (said after the reports, referee r1284a's change 3; the referee's programs assert both forms: its counts, 216662 pairs of classes, no failure). For (7,5) the numbers as returned; the finer ones in `t_pairs75.py`, (7) below (`t_pairs.py`, every pair) | @@TOTALPAIRS@@ pairs of classes, and the six named pairs |
| Lemma A128 | at most 11152; at most 10988 if N′(X) = ∅ | yes (`t_pairs.py`) | the same |
| Lemma A128 | above 10896 only in the two exceptions | in a weaker literal form only (said after the reports: r1284a's change 3, r1284b's change 3): the program's line is `P <= 10896 or nN > 0 or (spX == (8, 2, 2) and nII > 112)`; it asks neither for "(C2) with Y of 3-split (4,2,2)" nor for "(C3) holds". The clause as worded follows from the case numbers that the program does assert; r1284a's programs assert it as worded (its counts) | the same |
| Lemma A128 | "140 less if \|II(X) \ F_0\| ≤ 112" | yes (`t_pairs.py`) | the same |
| Lemma A128 | "\|II(X) \ F_0\| > 112 only if N′(X_8 ∪ P) ≠ ∅ and N′(X_8 ∪ P′) ≠ ∅" (R1264's) | no; by their second reports the referees' programs assert it (their counts): r1284a's on 2823 classes of 3-split (8,2,2), 758 of them with \|II\| > 112; r1284b's on 5415 classes, 2801 of them with \|II(X) \ F_0\| = 114 | |
| used in its proof | \|N′(X)\| ∈ {0, 4, 6, 8}; T12's two columns; Fact II12; \|O(Y)\| by the 3-split; one level for each signing of O(Y), two levels only for (3,3,2); \|W(Y)\| ≤ 24; Remark W (1); no pair of type B1 in case (C3); one level of O(X_6); one level of the signings of sum ±3 of X_5 and none of sum ±1 | yes (`t_pairs.py`) | the same |
| Lemma III1284 | \|III°\| ≤ 6·\|Π(X, Y)\| | yes (`t_row.py`) | the multisets of twenty-four elements of (4) |
| Lemma S1284 | \|S_ZD\| ≤ 544, \|S_X\| ≤ 9520, \|S_Y\| ≤ 6336 | yes (`t_row.py`) | the same |
| Lemma S1284 | the step for S_Y on twelve elements: W_Y ≤ 6336, and W_Y ≤ 5544 unless \|N′\| = 8; then every signing of N′ has sum ±10 and τ ≠ 0; every signing outside F_0 that is bad at a power of 5 has sum ±10 | yes (`t_weights.py twelve`, `twelve-built`; the first two also `t_row.py`) | twelve elements alone; Y ∪ Z of the multisets of (4) |
| Lemma S1284⁺ | \|S_X\| ≤ Wt(X ∪ Z) | yes (`t_row.py`) | the multisets of (4) |
| Lemma S1284⁺ | Wt ≤ 7728 (so ≤ 8260); on Z_5, for the two lists, 7168 exactly if Z is a class of four of (4,4,4,2,2), or lies in the class of six of (6,4,2,2,2) | yes (`t_weights.py sixteen`; the first also `t_row.py`) | sixteen elements alone; X ∪ Z of the multisets of (4) |
| Lemma S1284⁺ | the weights 3584, 3584, 3360 and where they are largest | yes (`hc.py`, arithmetic) | |
| Theorem R1284 | \|E\| = 382536, E ⊂ II; Bad \ F_0 = E ∪ S′ ∪ III° ∪ N′(B); \|N′(B)\| ≤ 30928; at most 497832 outside F_0 (the program's line 104; NOT 496776, which follows from the four asserted pieces but is not asserted itself: said after the reports, referee r1284b's change 3; the referee's own counter checks 496776 on every multiset that it counted) | yes (`pieces1284.py` for E ⊂ II and the cover; `t_row.py` for the rest; \|E\| = 382536 is asserted by `t_row.py` only: for the lifts of (5) it is printed, not asserted) | the multisets of (4) and of (5) (the cover and E; the lifts are held against no bound but "no fewer than 3186660") |
| Theorem R1284 | the sums of the theorem and of its variants; the sums of Remark L | yes (`hc.py`) | |

**(1) Lemma A128 on the two classes alone** (`t_pairs.py family seed seconds`). For multisets X (twelve) and Y (eight) on Z_n it forms Π(X, Y) from the definition and holds it against the number of its own case. Families: *top*, *forced* (the first splits of X and Y drawn from lists, the split levels drawn at random; n = 3^K, K = 4, 5, 6; in *top* X is (8,2,2), (6,4,2), (7,5) or (4,4,4) and Y mostly (4,2,2)); *top5*, *forced5* (the same on n = 3^K·5, K = 3, 4, 5, with residues modulo 5 by several rules, in six of ten cases X as (4,2,2,2,2) modulo 5, so that N′(X) has 8 signings); *x75* (X of 3-split (7,5) at level 1 on 3^3 and 3^4, few levels, so that the levels of the classes meet); *tree*, *tree5*, *tree7* (random 3-trees, on 3^K, 3^K·5, 3^K·7); *small* (few distinct residues). No assertion failed in any run.

@@PAIRSTABLES@@

(Marked after the second looks, both referees: the rows of (7,5) (iii) carry the numbers as returned; the numbers now are 6336, 8112, 6816, 8592.)

The case numbers met exactly by a pair of these families: @@METLIST@@ (the rows marked MET; the rows with 0 and "MET" are cases whose number is 0). (10080 here is case (C1) with |O\*(X)| = 144 and (8,2,2) (i) with |II(X) \ F_0| ≤ 112; the 10080 of (7,5) is not met (4200 is the most): referee r1284a's words, added after the second looks.) The largest |Π| met by a family is @@MAXPIRANDOM@@. Not met by the families: 10988 for (8,2,2) (10896 is the most they met with |II(X) \ F_0| > 112; the built pair (a) below has 10988); anything above 10960 in case (C2); the case numbers of case (C3) for the 3-splits of X other than (8,2,2), (6,4,2), (4,4,4) (those with a class of odd size, and (10,2), (6,6), (8,4)), where nothing near the number was seen, and the numbers of case (C2) for the 3-splits of Y other than (4,2,2). (After the reports, referee r1284a's change 4: several of these are met by pairs that the referee built, counted again in (7) below: case (C2) with Y = (6,2): 6032; with Y = (6,1,1): 7392; with Y = (4,3,1): 5544; case (C2) with Y = (4,2,2) and N′(X) = ∅: 10896; case (C3) with X = (8,2,2), sub-case (ii): 10988, also with N′(X) = ∅; case (C3) with X = (7,4,1): 4900. Still far below their numbers, by the table of the referee's report: case (C2) for (5,3) and (3,3,2), where 5544 is the most against 8268 and 6128 (the list of its first report; its table there has 5592 against 8524 for (5,3) with N′(X) ≠ ∅), and case (C3) for the other 3-splits of X with a class of odd size and for (10,2), (6,6), (8,4): those numbers stand on the proof alone. After the second looks: this list of what is not met is short; Remark C (4) quotes the two tables of the referee's reports, as its counts.)

**(2) Named pairs** (`t_named.py`; every assertion of `t_pairs.py` on each):

@@BLOCK:named.out@@

So 10988 (case (C3), (8,2,2), sub-case (iii)) and 10896 are attained, and |Π| = 11008 occurs in case (C2): 10896 + 64 + 48 (the 64 pairs of type A with η ∈ N′(X), and 48 pairs of type B1). The pair (k), the two classes of the known multiset, lies in case (C3) with (6,4,2), sub-case (iii), and has its case number 10896. (After the reports: |Π| = 11152 occurs, and 10988 with N′(X) = ∅: (7) below.)

**(3) The weights on the unions alone** (`t_weights.py`; "cuts": the ways in which the multiset was cut into the large class and Z; *twelve-built*: the structures of Lemma N12's statement with |N′| = 4 or 6, which the random family did not meet):

@@BLOCK:weights-twelve.out@@

@@BLOCK:weights-twelve-built.out@@

@@BLOCK:weights-sixteen.out@@

**(4) The row on twenty-four elements** (`t_row.py family seed seconds`; twelve pairs; all 16777216 signings by `pieces1284.py`; Π(X, Y) and the weights by `r1284lib.py`). Families: *sx* (X ∪ Z one full group (4,4,4,2,2) modulo 5 with Z a class of four, Y by four rules); *sy* (Y ∪ Z one full group (4,2,2,2,2) with Z the class of four, X by four rules); *heavy* (B one full group (6,6,4,4,4), (8,4,4,4,4) or (12,4,4,2,2) modulo 5, the pairs dealt at random); *rand*; moduli 3^K·m with K = 2, 3 and m = 5, 7, 35, and 9·25; *known*: the multiset known on Z_8505. ("largest … met" is the largest value of that one quantity over the family, each at its own multiset.)

@@BLOCK:row-known.out@@

@@BLOCK:row-sx.out@@

@@BLOCK:row-sy.out@@

@@BLOCK:row-heavy.out@@

@@BLOCK:row-rand.out@@

So |S_Y| = 6336 is met (family *sy*, on Z_45: six pairs at 0 and one pair at each of 5, 13, 19, 20, 31, 37; X is twelve equal elements in the class of Z modulo 5, and Y ∪ Z is one full group (4,2,2,2,2) with Z its class of four), and |S_X| = 7200 (the structure of the known multiset at 5). The largest |S_ZD| met by these families is 256 (|S_ZD| = 512 occurs: referee r1284b's multiset on Z_15, (7) below), the largest weight Wt(X ∪ Z) 7616, the largest |S′| + |N′(B)| 34592; |N′(B)| = 30920 occurs in each of the four families (30928 needs 11, which these moduli do not have).

**(5) The known multiset and its lifts** (`lift25.py`, `lift25b.py`; Remark L; "spec" is the multiset as modulus:residue*multiplicity):

@@BLOCK:lift-base.out@@

@@BLOCK:lift-pairs25.out@@

@@BLOCK:lift-singles25.out@@

@@BLOCK:lift-singles25b.out@@

@@BLOCK:lift-seven49.out@@

@@BLOCK:lift-eleven.out@@

A second count of four of these totals by another routine (`second.py`: `twenty-four/exactmulti.py`, the residues met in the middle):

@@BLOCK:second.out@@

The two criteria against each other on the lift with 25 and 11 (`cross.py`: for every divisor d ≤ 500 of 467775 the set of the rows that are bad at d, by the forms of `exactn.py` and by the criterion of `r1284lib.py`):

@@BLOCK:cross.out@@

**(6) The arithmetic** (`hc.py`):

@@BLOCK:hc.out@@
