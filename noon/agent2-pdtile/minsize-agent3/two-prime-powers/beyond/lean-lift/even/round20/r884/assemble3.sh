#!/bin/bash
# R884: builds part3.md (the tests, with the programs' own output lines) and result.md from the parts.  No Python.
cd /home/agent3/lean/lift-check/even/round20/r884/ || exit 1
W=215
{
cat <<'T'
## 3. The tests

Every count is exact, from the definition, over all signings (1048576 for a multiset of twenty; half of them are formed, first sign +, and doubled; 256 × 256 for a pair of classes of eight). Programs, all in my folder: `lib20.py` and `fast20.py` (T20's, copied unchanged: integer vectors of the elements at each divisor; candidates by a float product with exact integer values, each candidate then tested with the whole integer vector); `pieces.py` (the pieces E, S′, III, N′ of a multiset and their overlaps); `tables884.py` with `tables884.out` (no counting: the sums of the row and its variants, the list for Lemma P88⁺, the numbers F_X, F_Y of Lemma G884, the count of Lemma Q (3) over all triples of vectors; each is an `assert`); `test_p88.py`, `test_q15.py`, `test_s884.py`, `test_row884.py`, `cand12.py`, `explore1.py`, `srch_sn.py`, `climb_row.py`, `srch_rows.py`, `lead21.py`. **No assertion failed in any run reported here.** The lines below are the programs' own output lines (long lines cut; what is cut off stands in the output files).

**(1) The counting asked for first, and the multiset with 33456.** `explore1.py` (300 seconds; classes (8,8,4) modulo 3 on Z_105, the residues modulo 5 and modulo 7 by lists of sizes, pairs or single elements): the structure of the brief's multiset has |S′| = 72 and |N′| = 2178; under the other heavy lists of 5 the largest |S′| met was 224, 180, 96, 80, 64, 0 (the lines "maxS" of `explore1-1.out`: the list of 5, then (|S′|, |N′|, their sum)):

```
T
grep "counts" explore1-1.out | cut -c1-90
grep "maxS" explore1-1.out | grep -E "\((10, 4, 2, 2, 2|12, 2, 2, 2, 2|4, 4, 4, 4, 4|6, 4, 4, 4, 2|6, 6, 4, 2, 2|8, 4, 4, 2, 2|8, 6, 2, 2, 2)\)\)" | cut -c1-62
cat <<'T'
```

The first long run of `test_s884.py` then met |S′| = 448 under (12,2,2,2,2) (the line "largest B not (4,4,4,4,4): S" in (4) below), and 448 + 1840 is more than 72 + 2178. `cand12.py` builds twelve multisets on Z_4725 = Z_(27·25·7) from that structure (ten pairs; the class of twelve modulo 5 is one class of eight with Z, and is itself (4,2,2,2,2) modulo 25, with Z as its class of four or as two of its pairs; the other class of eight is four pairs in the four classes of two; (4,4,4,2,2,2,2) modulo 7 dealt to the pairs at random; the 3-tree of the brief's multiset: one class of eight splits (4,2,2) at level 2, the other at level 3, Z never). **All twelve have 33456 bad signings outside F_0 (218212 in all), counted by `pieces.py` (through `fast20.bad_sets`); the first is counted again by `lib20.count`: equal.** The first multiset and the second count:

```
T
sed -n '1,2p' cand12.out | cut -c1-260
tail -1 cand12.out | cut -c1-260
cat <<'T'
```

So the brief's 33418 is not the largest count of this row; 218212 is 978 below 219190. A climb for |S′| + |N′| on Z_525 and Z_3675 (`srch_sn.py`, 280 seconds, few starts: from this structure, from the brief's multiset with random lifts to 25, from random heavy structures) met nothing above 2288; a climb for the count itself on Z_4725 from the multiset with 33456 (`climb_row.py`, 270 seconds, with the assertions of (5)) and the walks of the second run of `test_row884.py` ((5) below) met nothing above 33456:

```
T
tail -1 srch_sn-1.out | cut -c1-150
head -1 climb_row-1.out | cut -c1-300
cat <<'T'
```

**(2) Fact S8⁺ and Lemma P88⁺** (`test_p88.py`: two classes of eight on Z_27, Z_81, Z_243, Z_729, Z_45, Z_135, Z_405, Z_63, Z_189, Z_567, Z_315, Z_945; classes from random 3-trees, from the shape (4,2,2) at a chosen level, with blocks of equal elements and cosets of three, residues of 5 and 7 from palettes of at most three values; a climb of 30 steps for the number of pairs from one start in seven). ASSERTED for every class: |O| ≤ 8; no signing of O is bad at a d with v_3(d) below the split level; the numbers (|O|, M) of T16's Lemma S8 by 3-split; M ≤ 40 if O ≠ ∅; **for the 3-split (4,2,2): no signing of O is bad at a d with v_3(d) above the split level (Fact S8⁺)**. ASSERTED for every pair: **at most 752 pairs**, and the case bound (by the order of the split levels and the 3-split of the class with the lower level: 752, 672, 632, 624, 500, 468, 560; for equal levels 704 if both O are non-empty and 560 if not; the text's 576 for (4,2,2) at equal levels is not asserted by itself). The second run (the first, `test_p88-2.out`, before the generator was widened, passed too):

```
T
grep "^named\|^seed" test_p88-3.out | cut -c1-215; grep "^   " test_p88-3.out | cut -c1-125
cat <<'T'
```

A third run (100 seconds, `test_p88-4.out`) has two more named pairs, built so that the lower class has 3-split (6,1,1), respectively (4,3,1), with signings outside F_0 (seven different residues modulo 7 on the class of six with either single element; five different residues modulo 5 on the class of four with the single element):

```
T
grep "^named: Z_189\|^named: Z_135\|^seed" test_p88-4.out | cut -c1-$W
cat <<'T'
```

*Met or only bounded:* **752 is MET** (the two first named pairs; the second is the pair of the classes of eight of the brief's multiset, so 4512 = 6·752 is met by the brief's multiset: (5) below). The bounds of the unchanged cases (T18's) are probed from below only (the lines above: "largest … of …"); for a lower class of 3-split (6,1,1) or (4,3,1) only the two named pairs of the third run have pairs at all, and for a lower class of 3-split (7,1) or (5,2,1) no pair was met. (Changed after the report, its change 5: as returned this ended "those two lines test nothing". There is none to meet: such a class has no bad signing at any d with 3^(j_C) | d, so all three kinds are empty when j_C ≤ j_K, and the 560 there reads 0: Remark P88″ (a), asserted in the fifth and sixth runs, (8b) below.)

**(3) Lemma Q** (`test_q15.py`, `tables884.py`, and the family `q444` of `test_s884.py`). `tables884.py` goes through a list of 742 triples of vectors (k_X, k_Y, k_Z) that covers every triple (the list repeats triples; up to the order of the five classes they are 149: changed after the report, its change 3) and counts the signings that satisfy the conditions of Lemma Q (2): at most 72, by kind 32, 32, 8, 0, with the conditions on the vectors (asserted; its line stands in (6) below). `test_q15.py` takes for each of the 742 triples of the list the multiset on Z_15 with these vectors and counts S′ over all signings: **|S′| and its four kinds are EQUAL to the numbers of the description for every triple** (asserted), so on Z_15 the description (2) is exact; then two variants of each triple on Z_105 (residues modulo 7 by pattern, among them seven different residues on a class of four with three elements of another class, the pattern of "seven equal signs"): at most the description, and |S′| + |N′| ≤ 2250 (asserted):

```
T
cut -c1-400 test_q15-1.out
cat <<'T'
```

(The "742 triples", the "9 triples" with S′ not empty and the list [(0, 733), (8, 1), (32, 6), (72, 2)] of this output are counts over the list with repeats; up to the order of the five classes: 149 triples, 4 with S′ not empty, [(0, 145), (8, 1), (32, 2), (72, 1)]: `tables884.out` in (6), `census15r.out` in (8d).) *Met or only bounded:* **72, 32, 32, 8 are MET; "no signing with three different sums" held in every count.** Lemma Q (1) as stated (no signing of S′ is bad at a d with 3 ∥ d and another exponent of 5) is ASSERTED from the second run of `test_s884.py` on (its families put the five classes at level 2 of 5 on Z_525 and at level 1 on the other moduli). The alternative (3,3,3,3,4) of (γ) leads to no signing of S′ in this row (the proof of (3) excludes it), so its pattern is tested only as "at most the description".

**(4) Lemma G884 and the sum |S′| + |N′|** (`test_s884.py`: classes (8,8,4) modulo 3 on Z_105, Z_525, Z_735, Z_1155, Z_1365, Z_165, Z_195, where III is empty. Families: `q444` (B one full group (4,4,4,4,4), the vectors by type); `three` (X ∪ Y one full group (4,4,4,2,2), (6,4,2,2,2) or (8,2,2,2,2), Z placed so that X ∪ Z or Y ∪ Z is (4,2,2,2,2) where possible); `n7` (structures of 7 with a full group with single elements on X ∪ Y; residues of 5 from lists); `rand` (pairs, palettes); `climb` (25 moves for |S′|, every step counted and asserted); in the third run `n7x` (X ∪ Y built to have |N′(X ∪ Y)| = 70 WITHOUT one of the three structures: a full group (10,1^6) of 7 whose class of ten with a single element is (7,1,1,1,1) modulo 5; X ∪ Z one group (4,2,2,2,2) where the draw allows) and climbs from it). ASSERTED for every multiset: |S′| ≤ 800; |S_Z| + |S_all| ≤ 32; |S′| + |N′| ≤ 2876; |N′| ≤ 2178; under (4,4,4,4,4) the clauses of Lemma Q (3) and |S′| + |N′| ≤ 2250; |S′| ≤ 736 if X ∪ Y is one of the three structures. From the second run on also, with n_X, n_Y, n_Z counted over the signings of the sub-multisets: n_X, n_Y ≤ 8; n_Z ≤ 136; |T_Z| ≤ n_X·n_Y/2; |T_X| ≤ n_Z·n_Y/2; |T_Y| ≤ n_Z·n_X/2; |S′| ≤ 8·n_Z + 32; **n_Z ≤ 96 unless X ∪ Y is one of the three structures** (here T16's Lemma N16 (a), (e) and Remark N16′ enter); and Lemma Q (1). First run (before these were added; of its list of largest values the lines used here):

```
T
grep "^seed" test_s884-11.out | cut -c1-200; grep "not (4,4,4,4,4)\|S_Z\|one full group (\|q444: S + N" test_s884-11.out | cut -c1-105
cat <<'T'
```

Second run:

```
T
grep "^seed" test_s884-12.out | cut -c1-200; grep "not (4,4,4,4,4)\|S_Z\|one full group (\|q444: S + N\|n_Z\|n_X\|T_X" test_s884-12.out | cut -c1-105
cat <<'T'
```

In these two runs n_Z was 0 for every multiset in which X ∪ Y is not one of the three structures (the line "n_Z when …" of the second run), so the bound 8·n_Z + 32 with n_Z up to 96 was not exercised at all. The third run (family `n7x` and climbs from it only):

```
T
grep "^seed" test_s884-13.out | cut -c1-200; grep "n_Z\|n_X\|T_X\|S (all\|S_Z" test_s884-13.out | cut -c1-105
cat <<'T'
```

*Met or only bounded:* **800 and 976 are bounded from above only: the largest |S′| met is 448** (under (12,2,2,2,2), X ∪ Y one full group (8,2,2,2,2), where the program's list has 552 and the paper bound is 736). Outside the three structures the largest n_Z met is 70 (third run; the bound of Remark N16′ is 96), and there S′ was EMPTY in every multiset, with n_X or n_Y equal to 8 beside it: the product bound of the proof was 280 where the set has no signing. **So Lemma G884 (i), (ii) is tested as a bound with much room; nothing here says how sharp it is.** The 32 for the signings in which Z has the odd sum is not met in these three runs (the lines "S_Z + S_all"); after the report it was met, in the fourth run ((8c)).

**(5) The row** (`test_row884.py`: multisets with first split (8,8,4) on moduli with the full 3-tree, Z_2835, Z_945, Z_405, Z_8505, Z_2025, Z_4725; families: `walk` (random walks of twelve moves from the brief's multiset and, in the second run, from the multiset with 33456), `built` (classes from 3-trees or the shape (4,2,2), residues of 5 by vectors or lists, of 7 by lists), `climb` (15 moves for the count from a built multiset)). ASSERTED for every multiset: |E| = 26656; |III \ F_0| ≤ 4512; |S′| ≤ 800; |N′| ≤ 2178; |S′| + |N′| ≤ 2876; bad outside F_0 at most 34044 and at most |E| + |S′ ∪ N′| + |III \ F_0|; under (4,4,4,4,4): |S′| ≤ 72 and at most 33418. First run:

```
T
grep "^seed" test_row884-21.out | cut -c1-200; grep "bad outside F_0 (all)\|III outside F_0 (all)\|bad outside F_0 not\|S. + N. not" test_row884-21.out | cut -c1-105
cat <<'T'
```

Second run (with the multiset of (1) named and walked from):

```
T
grep "^the b\|^seed\|bad outside F_0 (all)\|III outside F_0 (all)\|bad outside F_0 not\|bad outside F_0 under\|S' + N' not" test_row884-22.out | cut -c1-200
cat <<'T'
```

*Met or only bounded:* **26656 (exact), 4512, 2178, 72 and 33418 (under (4,4,4,4,4)) are MET; 34044 is bounded from above only (33456 met).**

**(6) The arithmetic** (`tables884.out`, whole, as it stands after the report: the lines for the second form, for each lemma alone, for Remark X′, for the 149 triples and for Remark P88″ are new; long lines cut):

```
T
cut -c1-330 tables884.out
cat <<'T'
```

**(7) A look at the other rows: a by-product, nothing proved** (`srch_rows.py`: the same climb for |S′| + |N′| on Z_525 and Z_3675 with the classes of another row modulo 3, 200 seconds each, few starts; the question was whether a structure with a second level of 5, which a search on Z_2835 cannot see, gives one of them more than the table's leads assume). The last line of each run:

```
T
for f in srch_rows-1244.out srch_rows-1064.out srch_rows-866.out; do tail -1 "$f" | cut -c1-330; done
cat <<'T'
```

These are numbers already known: 2448 is what the short run of T20 for (12,4,4) met (its part 7), and 2292 = 1680 + 128 + 480 + 4 and 2244 = 2050 + 128 + 64 + 2 are the pieces outside E and III of the multisets of the brief for (10,6,4) and (8,6,6). So this look found nothing new for those rows. For comparison: by the part 7 of T20 such a row closes through a bound for |S′| + |N′| alone if that is at most 2556 for (12,4,4), 1938 for (10,6,4), 2082 for (8,6,6) (with T20's bounds for III; these runs say nothing about III in those rows, and they are a look of a few starts).

**(8) After the report: the runs for what was changed and added** (at the second looks this heading ended "READ BY NOBODY"; since then my referee has run `given20.py` and held lines of these output blocks against its own numbers, and both referees have counted with programs of their own; the second referee did not read part 3). No assertion failed in any of them. The programs: `given20.py`, `census15r.py`, `others2.py` (new); `tables884.py`, `test_p88.py`, `test_s884.py`, `test_row884.py` (changed; the earlier versions are kept as `tables884.v2.py`, `test_p88.v3.py`, `test_s884.v3.py`, `test_row884.v2.py`).

*(8a) My "Given" against the final table text* (`given20.py`; its output, long lines cut). ASSERTED: the hash of the final text; that (R0), (R4) with the formula for |E|, the 2178, the numbers of Lemma N20 (b), the 2076 of (c) and its last bullet stand word for word in the final text AND in the text as returned; that the sentences of Remarks R1 and R2, of its Theorem R884, of the table "40 closed and 4 open" and of the upper end 220294 stand in the final text; |E| = 26656 and 1120 = 544 + 544 + 32 recomputed from (R4):

```
T
cut -c1-215 given20.out
cat <<'T'
```

*(8b) Remark P88″* (`test_p88.py`, fifth and sixth runs, with two more named pairs). ASSERTED for every class: M ≤ 40 for every 3-split; M ≤ 36 for (4,4); for (7,1) and (5,2,1) no signing at all bad at a d with 3^j | d. ASSERTED for every pair: 0 pairs if a class (7,1) or (5,2,1) is at the lower or at the same level; at most 288 for a lower class (4,4); at most 320 if the lower class has O empty, and at equal levels with an O empty; at equal levels with both O non-empty at most 576 or 704 (fifth run), at most 448 (sixth run); the bounds of Lemma P88⁺ otherwise. The fifth run (its two new named pairs, its head line, its list by case), then the lines of the sixth for equal levels:

```
T
grep "^named\|^seed" test_p88-5.out | tail -3 | cut -c1-215; grep "^   " test_p88-5.out | cut -c1-118
grep "^seed" test_p88-6.out | cut -c1-215; grep "equal levels" test_p88-6.out | cut -c1-175
cat <<'T'
```

*Met or only bounded:* **0 (equal: no pair in any of the cases with a class (7,1) or (5,2,1)), 320, 288 and 448 are MET**; 752 is met again.

*(8c) Statement E2 and the second form of Theorem R884 (ii)* (`test_s884.py`, fourth and fifth runs; `test_row884.py`, third run). ASSERTED for every multiset from the fourth run on: no signing of S′ is bad at a d with 3 ∥ d and 5 ∤ d; S′ = ∅ on a modulus that 5 does not divide (family `no5`: Z_21, Z_147, Z_231, Z_273, residues of 7, 11, 13 by pattern). ASSERTED in the fifth run of `test_s884.py` and the third of `test_row884.py` for every multiset that is not one full group (4,4,4,4,4): |N′| ≤ 2048, |S′| + |N′| ≤ 2848, and (row test) at most 34016 bad signings outside F_0:

```
T
grep "^seed" test_s884-14.out | cut -c1-200; grep "family no5\|S (all\|S_Z + S_all\|n_Z = " test_s884-14.out | cut -c1-105
grep "^seed" test_s884-15.out | cut -c1-200; grep "not (4,4,4,4,4)\|family no5" test_s884-15.out | cut -c1-105
grep "^seed" test_row884-23.out | cut -c1-200; grep "bad outside F_0 (all)\|bad outside F_0 not\|S' + N' not" test_row884-23.out | cut -c1-105
cat <<'T'
```

*Met or only bounded:* Statement E2 has no constant; it held on every multiset, and S′ was empty on every multiset of the family `no5`. **2048, 2848 and 34016 are bounded from above only in my runs** (the largest |N′| met outside (4,4,4,4,4) stands in the line "B not (4,4,4,4,4): N" of the fifth run; 2288 and 33456 are met; by T20's Remark R1 the 2048 occurs under (6,4,4,4,2) at 5 with (4,4,4,2,2,2,2) at 7). In the fourth run the 32 of |T_Z| and n_Z = 136 were met (its lines "S_Z + S_all" and "n_Z").

*(8d) Statement Z15 and Remark Z15′* (`census15r.py`, its whole output; long lines cut). Every multiset of twenty elements of Z_15 with classes (8,8,4) modulo 3, up to the order of the five classes: |S′| by Statement Z15, |N′| and S′ ∩ N′ by (F1). ASSERTED: for every triple, no signing with the differences (2,−2); for the 149 triples under (4,4,4,4,4) the numbers of Lemma Q (3); the list 72, 64, 128, 128, 192, 240, 448; and, for a sample of 175 triples (the largest of every heavy list for S′ and for the union, the largest outside the heavy lists, 80 random triples with S′ ≠ ∅, 80 random triples), that |S′|, its three kinds, |N′|, |S′ ∩ N′| and |S′ ∪ N′| by the formulas are EQUAL to the counts over all 2^20 signings:

```
T
cut -c1-330 census15r.out
cat <<'T'
```

So on Z_15 the description is exact on everything counted; the numbers of the referee's census (160029 triples, 192 lists, 448, 252, 240, the list by heavy list, 2122 and 2032 for the union) are all found again. These are counts on Z_15.

*(8e) Remark O2* (`others2.py`, its whole output): the referee's two multisets of other rows, each counted by `pieces.py` (through `fast20.bad_sets`) and by `lib20.count`; ASSERTED equal to each other and to the referee's numbers:

```
T
cut -c1-300 others2.out
cat <<'T'
```

*(8f) Clause by clause: which program of mine asserts it, and whether its constant was met* (all runs, before and after the report):

| Clause | Asserted by | Constant |
|---|---|---|
| Fact S8⁺ | `test_p88.py`, every class of 3-split (4,2,2), every run | no number |
| Lemma P88⁺: at most 752 pairs | `test_p88.py`, every pair | **MET** |
| its case bounds 672, 632, 624, 500, 468 for a lower class (5,3), (6,2), (6,1,1), (3,3,2), (4,3,1) | `test_p88.py`, every pair | not met: 420, 416, 140, 280, 420 |
| its 576 at equal levels | `test_p88.py`, fifth run | not met, and cannot be: 448 (Remark P88″ (c)) |
| \|III \ F_0\| ≤ 4512 | `test_row884.py`, `climb_row.py` | **MET** |
| Lemma Q (1) | `test_s884.py` from its second run on, family q444 | no number |
| Lemma Q (2) | `test_q15.py`: equality on Z_15 for every triple; "at most" on Z_105 | exact on Z_15 |
| Lemma Q (3): 72; 32, 32, 8; none with three different sums; the conditions on the vectors | `tables884.py`, `test_q15.py`, `census15r.py`, `test_s884.py`, `test_row884.py` | **MET** (72, 32, 32, 8) |
| Lemma G884: n_X, n_Y ≤ 8; n_Z ≤ 136 | `test_s884.py` from its second run on | 8 and 136 **MET** |
| \|T_X\| ≤ n_Z·n_Y/2, \|T_Y\| ≤ n_Z·n_X/2, \|T_Z\| ≤ n_X·n_Y/2, \|S′\| ≤ 8·n_Z + 32 | the same | not met |
| \|T_Z\| ≤ 32 | `test_s884.py`, every run (as \|S_Z\| + \|S_all\| ≤ 32) | **MET** (fourth run) |
| n_Z ≤ 96 outside the three structures | `test_s884.py` from its second run on | not met: 70 |
| (i) 976 | by no program as such (800 is asserted) | not met |
| (ii) 800 | `test_s884.py`, `test_row884.py`, `climb_row.py` | not met: 448 |
| (iii) 736 under the three structures; F_X + F_Y ≤ 80 | `test_s884.py`; `tables884.py` | not met: 448; 57 |
| Theorem R884: \|E\| = 26656 | `test_row884.py`, `tables884.py`, `given20.py` | exact |
| (i) 2250 and 33418 under (4,4,4,4,4) | `test_s884.py`, `test_q15.py`; `test_row884.py` | **MET** |
| (ii) 2876 and 34044 | `test_s884.py`, `test_row884.py`, `climb_row.py` | not met: 2288; 33456 |
| (ii′) 2048, 2848 and 34016 | `test_s884.py` fifth run; `test_row884.py` third run | not met by my runs: 1928; 2288; 33456 |
| \|N′\| ≤ 2178 | `test_s884.py`, `test_row884.py` | **MET** |
| Remark V, the sums; Remark X′, the differences | `tables884.py` | arithmetic |
| Remark X: 33456 on Z_4725 | `cand12.py` (two programs); `test_row884.py` | a count |
| Corollary C: the sentences of T20's final form | `given20.py` | quotations |
| Remark P88″ (a), (b), (c) | `test_p88.py`, fifth and sixth runs; `tables884.py` | 0, 320, 288, 448 **MET** |
| Statement E2 | `test_s884.py` from its fourth run on | no number |
| Statement Z15 | `census15r.py`, 175 triples; `test_q15.py` for the triples under (4,4,4,4,4) | exact on Z_15 |
| Remark Z15′ | `census15r.py` | counts on Z_15 |
| Remark O2: 218728 and 218824 | `others2.py` (two programs) | counts |
T
} > part3.md
{ cat part0.md; echo; echo "Written, counted and tested between 08:37 UTC on 30 November 2026 (my first command) and 09:30 UTC (by command, when the text as returned was put together). Revised after the referee's report between 10:22 UTC (my first command of the revision) and 10:38 UTC (by command, when the text for the second looks was put together). The last replacements after the second looks were made between 10:55 UTC (my first command of that round) and $(date -u +%H:%M) UTC (by command, when this text was put together)."; echo; cat part1.md; echo; cat part2.md; echo; cat part3.md; echo; cat part4.md; echo; cat part5.md; echo; cat part6.md; echo; cat part7.md; echo; cat part8.md; } > result.md
wc -c result.md part?.md
