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

*Met or only bounded:* **752 is MET** (the two first named pairs; the second is the pair of the classes of eight of the brief's multiset, so 4512 = 6·752 is met by the brief's multiset: (5) below). The bounds of the unchanged cases (T18's) are probed from below only (the lines above: "largest … of …"); for a lower class of 3-split (6,1,1) or (4,3,1) only the two named pairs of the third run have pairs at all, and **for a lower class of 3-split (7,1) or (5,2,1) (where O_C = ∅ and the bound comes from the other class) no pair was met: those two lines test nothing.**

**(3) Lemma Q** (`test_q15.py`, `tables884.py`, and the family `q444` of `test_s884.py`). `tables884.py` goes through the 742 triples of vectors (k_X, k_Y, k_Z) (up to the order of the five classes) and counts the signings that satisfy the conditions of Lemma Q (2): at most 72, by kind 32, 32, 8, 0, with the conditions on the vectors (asserted; its line stands in (6) below). `test_q15.py` takes for each of the 742 triples the multiset on Z_15 with these vectors and counts S′ over all signings: **|S′| and its four kinds are EQUAL to the numbers of the description for every triple** (asserted), so on Z_15 the description (2) is exact; then two variants of each triple on Z_105 (residues modulo 7 by pattern, among them seven different residues on a class of four with three elements of another class, the pattern of "seven equal signs"): at most the description, and |S′| + |N′| ≤ 2250 (asserted):

```
T
cut -c1-400 test_q15-1.out
cat <<'T'
```

*Met or only bounded:* **72, 32, 32, 8 are MET; "no signing with three different sums" held in every count.** Lemma Q (1) as stated (no signing of S′ is bad at a d with 3 ∥ d and another exponent of 5) is ASSERTED from the second run of `test_s884.py` on (its families put the five classes at level 2 of 5 on Z_525 and at level 1 on the other moduli). The alternative (3,3,3,3,4) of (γ) leads to no signing of S′ in this row (the proof of (3) excludes it), so its pattern is tested only as "at most the description".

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

*Met or only bounded:* **800 and 976 are bounded from above only: the largest |S′| met is 448** (under (12,2,2,2,2), X ∪ Y one full group (8,2,2,2,2), where the program's list has 552 and the paper bound is 736). Outside the three structures the largest n_Z met is 70 (third run; the bound of Remark N16′ is 96), and there S′ was EMPTY in every multiset, with n_X or n_Y equal to 8 beside it: the product bound of the proof was 280 where the set has no signing. **So Lemma G884 (i), (ii) is tested as a bound with much room; nothing here says how sharp it is.** The 32 for the signings in which Z has the odd sum is not met (the lines "S_Z + S_all").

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

**(6) The arithmetic** (`tables884.out`, whole; long lines cut):

```
T
cut -c1-250 tables884.out
cat <<'T'
```

**(7) A look at the other rows: a by-product, nothing proved** (`srch_rows.py`: the same climb for |S′| + |N′| on Z_525 and Z_3675 with the classes of another row modulo 3, 200 seconds each, few starts; the question was whether a structure with a second level of 5, which a search on Z_2835 cannot see, gives one of them more than the table's leads assume). The last line of each run:

```
T
for f in srch_rows-1244.out srch_rows-1064.out srch_rows-866.out; do tail -1 "$f" | cut -c1-330; done
cat <<'T'
```

These are numbers already known: 2448 is what the short run of T20 for (12,4,4) met (its part 7), and 2292 = 1680 + 128 + 480 + 4 and 2244 = 2050 + 128 + 64 + 2 are the pieces outside E and III of the multisets of the brief for (10,6,4) and (8,6,6). So this look found nothing new for those rows. For comparison: by the part 7 of T20 such a row closes through a bound for |S′| + |N′| alone if that is at most 2556 for (12,4,4), 1938 for (10,6,4), 2082 for (8,6,6) (with T20's bounds for III; these runs say nothing about III in those rows, and they are a look of a few starts).
T
} > part3.md
{ cat part0.md; echo; echo "Written, counted and tested between 08:37 UTC on 30 November 2026 (my first command) and $(date -u +%H:%M) UTC (by command, when this text was put together). Read by nobody."; echo; cat part1.md; echo; cat part2.md; echo; cat part3.md; echo; cat part4.md; echo; cat part5.md; echo; cat part6.md; echo; cat part7.md; } > result.md
wc -c result.md part?.md
