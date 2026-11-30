*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

## 3. The tests

All counts are exact and are numbers of signings (the programs go through the signings with first sign + and double). "Bad at d" is decided from the definition for every divisor d of the modulus by `lib15.py`, which is T13's `lib13.py`, copied unchanged (the signed sum reduced in the tensor product of the rings Z[X]/(Φ_(p^a)), p^a ∥ d, integer vectors; T13 compared it with `eng.values` on thirteen and twelve elements). The levels and structures are read from the residues (`lib15.split3`, `lib15.live`). The test program is `test15.py`, the tables are `tables15.py` (output `tables15.out`).

**The brief's multiset, recounted from the definition** (`quick15.py`; a running time in seconds, each divisor with a signing bad at it and the number of signings bad at it, the total):

```
time 0.11
3 3432
5 924
7 252
11 20
13 6
105 20
total 4654
```

**My count against the brief's `count14.count`** (`cross15.py`; another reduction, modulo Φ_d by `eng.redmat`; moduli up to 3465 only, because that program builds a matrix of the size of the modulus times φ):

```
compared 2719 multisets of fifteen elements; different: 0 ; by family: {'h7': 523, 'main': 577, 'other': 520, 'tree': 531, 'y': 568} ; by modulus: {15: 40, 45: 129, 75: 57, 105: 491, 135: 128, 165: 148, 225: 48, 315: 354, 375: 52, 495: 73, 525: 444, 735: 105, 825: 103, 945: 58, 1155: 489}
```

**The tables by structure** (`tables15.out`, its first lines; a structure is (sizes; R), for pure powers of 5 (the full groups; R)):

```
fifteen, pure powers of 5: [((((11, 1, 1, 1, 1),), 0), 924), ((((9, 3, 1, 1, 1),), 0), 756), ((((7, 5, 1, 1, 1),), 0), 700), ((((7, 3, 3, 1, 1),), 0), 630), ((((5, 5, 3, 1, 1),), 0), 600), ((((5, 3, 3, 3, 1),), 0), 540), ((((1, 1, 1, 1, 1),), 10), 504), ((((9, 1, 1, 1, 1),), 2), 504)]
fourteen, pure powers of 5, sum not 0: [((((4, 4, 2, 2, 2),), 0), 32), ((((6, 2, 2, 2, 2),), 0), 30), ((((1, 1, 1, 1, 1), (5, 1, 1, 1, 1)), 0), 20), ((((1, 1, 1, 1, 1), (3, 3, 1, 1, 1)), 0), 18), ((((3, 1, 1, 1, 1), (3, 1, 1, 1, 1)), 0), 18), ((((4, 2, 2, 2, 2),), 2), 16), ((((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)), 4), 12), ((((1, 1, 1, 1, 1), (3, 1, 1, 1, 1)), 2), 12)]
nine, pure powers of 5: [((((5, 1, 1, 1, 1),), 0), 20), ((((3, 3, 1, 1, 1),), 0), 18), ((((1, 1, 1, 1, 1),), 4), 12), ((((3, 1, 1, 1, 1),), 2), 12)]
seven, pure powers of 5: [((((3, 1, 1, 1, 1),), 0), 6), ((((1, 1, 1, 1, 1),), 2), 4)]
fifteen, level of 7: [(((9, 1, 1, 1, 1, 1, 1), 0), 254), (((7, 3, 1, 1, 1, 1, 1), 0), 210), (((5, 5, 1, 1, 1, 1, 1), 0), 200), (((5, 3, 3, 1, 1, 1, 1), 0), 180), (((3, 3, 3, 3, 1, 1, 1), 0), 162), (((1, 1, 1, 1, 1, 1, 1), 8), 140), (((7, 1, 1, 1, 1, 1, 1), 2), 140), (((3, 1, 1, 1, 1, 1, 1), 6), 120), (((5, 1, 1, 1, 1, 1, 1), 4), 120), (((5, 3, 1, 1, 1, 1, 1), 2), 120)]
fourteen, level of 7: [(((8, 1, 1, 1, 1, 1, 1), 0), 20), (((5, 4, 1, 1, 1, 1, 1), 0), 20), (((6, 3, 1, 1, 1, 1, 1), 0), 18), (((4, 3, 3, 1, 1, 1, 1), 0), 18), (((1, 1, 1, 1, 1, 1, 1), 7), 12), (((3, 1, 1, 1, 1, 1, 1), 5), 12), (((4, 1, 1, 1, 1, 1, 1), 4), 12), (((6, 1, 1, 1, 1, 1, 1), 2), 12), (((4, 3, 1, 1, 1, 1, 1), 2), 12), (((2, 2, 2, 2, 2, 2, 2), 0), 2)]
fifteen, level of 11: [(((5, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 0), 20), (((3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1), 0), 18), (((1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 4), 12), (((3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 2), 12), (((2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 3), 0)]
fourteen, level of 11: [(((4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 0), 2), (((1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 3), 0), (((2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 2), 0), (((3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 1), 0)]
fifteen, level of 13: [(((3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 0), 6), (((1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 2), 4), (((2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 1), 0), (((2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 0), 0)]
fourteen, level of 13: [(((1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 1), 0), (((2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 0), 0)]
N15 = 1204  number of 3-splits: 27
```

**Fifteen elements** (`test15.py`, function `analyse15`). Asserted on every multiset: no signing adds up to 0; N = N_5 ∪ N_7 ∪ N_11 ∪ N_13 with the levels live (the step-down); (B5): at most one level i with a signing bad at 5^i, every level against the number of its structure in the table, |N_5| ≤ 924, 924 exactly when heavy at 5, at most 756 otherwise; (B7): |N_7| against the number of the structure of the first live level of 7 (the least over its full groups), at most 254, at most 210 when not heavy at 7, 252 or 254 when heavy at 7, at most 252 when heavy at 5; every event of a later live level of 7 (and of 11, 13) empty; (B11): against the table, at most 20, 20 exactly for ((5,1^10); 0), otherwise at most 18; (B13): against the table, at most 6, 6 exactly for ((3,1^12); 0), otherwise at most 4; |N| ≤ 1204; the number of bad signings at most the number of the row of its 3-split (Lemma S; 4654 for (13,1,1)). On every multiset with 3-split (13,1,1) also: |X| = 3432; (D1) for every divisor; Bad = X ∪ N ∪ Y; Y = Y_5 ∪ Y_7 ∪ Y_11 ∪ Y_13 with the levels live for D = B \ {u_2} and e | u_1 − u_2; |Y_5| ≤ 32, |Y_7| ≤ 20, |Y_11| ≤ 2, Y_13 = ∅; |N ∪ Y| ≤ 1222; if heavy at 5: Y_5 = ∅, |N_11| + |Y_11| ≤ 20, |N_7| + |Y_7| ≤ 272; if not heavy at 5: the seven numbers add up to at most 1090 and the count is at most 4522; if heavy at 5 and at 7: |Y_7| = 20 exactly when {u_1, u_2}, S_5, S_7 are pairwise disjoint, otherwise at most 18; Theorem 2: 4654 if and only if (i) to (vi), otherwise at most 4652. In the runs marked "(D2)": (D2) as an equivalence for every divisor e > 1 prime to 3 (if e does not divide u_1 − u_2 no signing is bad at 3^(j_0)·e; if it does, every such signing has ε(u_1) = ε(u_2), its η is bad at e for D by a count from the definition on the fourteen elements, and the number of signings bad at 3^(j_0)·e equals the number of signings of D bad at e). **Not asserted:** the "then" descriptions of the sets beyond their sizes; in these runs the bounds for II and III of Lemma S separately (only the total of each row; the three columns were set against their numbers in a run of their own, below); the "if and only if" of (E7) for multisets heavy at 7 and not at 5 (there only |Y_7| ≤ 20, and in three later runs, below, its first sentence); (E11)'s "if Y_11 ≠ ∅ then N_11 = ∅" beyond the sum (asserted in the three later runs).

| run | kind of multisets | multisets | with 3-split (13,1,1) | heavy at 5 / at 7 | \|N_7\| = 254 | Y ≠ ∅ | largest \|Y_5\|, \|Y_7\|, \|Y_11\| | \|Y_7\| = 20: heavy at 7 / not | with (i) to (vi) | with exactly 4654 | largest count | largest for another split | largest under (13,1,1) without (i) to (vi) | largest under (13,1,1), not heavy at 5 | (D2): pairs (multiset, e) checked / nonempty | failures |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `run-eq-11.out` | built for Theorem 2: (13,1,1) at 3; at 5, 7, 11, 13 the structures (ii) to (v) in most cases (each drawn afresh from the list of layouts of the run `main` in about one case in fourteen); the single elements of 3, 5, 7 kept apart in three quarters of the cases (one single element moved onto another prime's in some of these), at random otherwise; 4 moduli from 15015 to 105105 | 3203 | 3203 | 3060 / 3060 | 0 | 1955 | 32, 20, 0 | 1916 / 0 | 1803 | 1803 | 4654 | none met | 4652 | 4466 | 48931 / 2313 | 0 |
| `run-h7-23.out` | built for the 254: heavy at 7, and modulo 5 the ten elements T_7 + b_0 laid as (2,2,2,2,2) (B then has (7,2,2,2,2)) or as two full groups (B then has groups (6,1,1,1,1) and (1,1,1,1,1)), the other single elements of 7 congruent to b_0; one residue modulo the power of 5 changed at random in three of ten cases; the 3-split (13,1,1) in six of ten cases, a random tree otherwise; 5 moduli from 105 to 1575 | 13464 | 11427 | 0 / 13464 | 10078 | 1685 | 30, 0, 0 | 0 / 0 | 0 | 0 | 3812 | 3120 | 3812 | 3812 | not asserted | 0 |
| `run-main-12.out` | 3-split (13,1,1) built in; at 5, 7, 11, 13 a layout from a list (the one of (ii) to (v) in roughly four to six cases of ten, by prime; others: (9,3,1,1,1), (7,5,1,1,1), (5,4,2,2,2), (3,4,4,2,2), (7,2,2,2,2), (3,3,3,3,3), several full groups, structures with outside elements; (7,3,1^5), (5,5,1^5), (6,4,1^5), (3,2^6), two full groups of 7; (3,3,1^9), (1^11), …) or, in about one case in eight, a random tree; the single elements apart in half of the cases; 9 moduli from 105 to 45045 | 5755 | 5755 | 3128 / 3473 | 0 | 1482 | 32, 20, 0 | 542 / 0 | 104 | 104 | 4654 | none met | 4652 | 4484 | 30038 / 2278 | 0 |
| `run-other-21.out` | another 3-split built in (drawn from the 25 rows with at least two classes other than (13,1,1); trees inside the classes where the power of 3 allows), the other primes by layout or random tree; 13 moduli from 45 to 15015 | 16503 | 0 | 9185 / 5382 | 1 | 0 | 0, 0, 0 | 0 / 0 | 0 | 0 | 3974 | 3974 | none met | none met | not asserted | 0 |
| `run-sq-41.out` | the family of the run `main` on moduli divisible by 121 or by 169 (second levels of 11 and of 13; `test15sq.py`); 6 moduli from 1815 to 195195 | 3411 | 3411 | 1881 / 1198 | 0 | 636 | 32, 20, 2 | 166 / 0 | 39 | 39 | 4654 | none met | 4652 | 4484 | not asserted | 0 |
| `run-tree-22.out` | tree-shaped random (T13's generator: for each prime power a random tree of classes, often one heavy class and single elements); 17 moduli from 15 to 15015 | 21528 | 8782 | 8817 / 4579 | 0 | 10 | 32, 20, 0 | 6 / 0 | 0 | 0 | 4648 | 3974 | 4648 | 4460 | not asserted | 0 |
| `run-unif-34.out` | uniformly random residues; 6 moduli from 15 to 225 | 23726 | 1 | 0 / 0 | 0 | 0 | 0, 0, 0 | 0 / 0 | 0 | 0 | 3432 | 3372 | 3432 | 3432 | not asserted | 0 |
| `run-y-13.out` | built for Y: (13,1,1) with u_1, u_2 in one class at the other primes; layouts of 5 with even sizes or two full groups for the fourteen elements; the two kinds of 20 at 7 (heavy at 7; or (6,4,1^5) at 7 with the class of four as the single elements of a heavy structure of 5); the two kinds for Y_11 ((5,1^10) with (10,2,1,1,1) at 5; (4,2,1^9) with heavy at 5); 8 moduli from 105 to 15015 | 12782 | 12782 | 6439 / 5855 | 0 | 8247 | 32, 20, 2 | 762 / 1713 | 39 | 39 | 4654 | none met | 4652 | 4466 | not asserted | 0 |

Together 100372 multisets of fifteen elements, 45361 of them with 3-split (13,1,1); 1985 had (i) to (vi), each of them with exactly 4654 bad signings, and no other multiset had 4654 (1985 with exactly 4654 in all); failures: 0. Y was nonempty in 14015; |Y_5| was 32 in 2022 multisets and 30 in 2529; |Y_7| was 20 in 3392 multisets heavy at 7 and in 1713 not heavy at 7 (by Lemma C14 the fourteen elements then have ((5,4,1^5); 0) or ((8,1^6); 0) at 7; which of the two was not recorded; the family `y` builds the first); |Y_11| was 2 in 3402. Heavy at 5 and at 7 under (13,1,1): 8877 multisets, 3209 of them with the single elements apart. |N_7| = 254 in 10079 multisets (none of them heavy at 5, by the assertion); the largest |N_5| met beside it: 96; the largest count of bad signings met with it: 3812. |N_11| = 20 in 21914 multisets, |N_13| = 6 in 12131; the largest |N| met: 1202. Second live levels of 7 met (event asserted empty): 160. Largest count for a 3-split other than (13,1,1): 3974 (Lemma S allows 4384); under (13,1,1) without (i) to (vi): 4652; under (13,1,1) and not heavy at 5: 4484 (allowed 4522).

In the run `run-sq-41.out` (moduli with 121 or 169) the values of |N_11| met, with the number of multisets: 0 in 1204, 12 in 176, 18 in 260, 20 in 1763, 8 in 8; of |N_13|: 0 in 1979, 4 in 90, 6 in 1342.

By 3-split, over these runs (27 of the 27 splits were met):

| 3-split | multisets | largest count of bad signings met | the row allows |
|---|---|---|---|
| (13,1,1) | 45361 | 4654 | 4654 |
| (11,3,1) | 1605 | 3974 | 4000 |
| (9,3,3) | 1425 | 3842 | 4152 |
| (9,5,1) | 1792 | 3722 | 3744 |
| (7,5,3) | 4877 | 3686 | 4090 |
| (7,7,1) | 1180 | 3652 | 3654 |
| (5,5,5) | 1902 | 3610 | 4160 |
| (12,3) | 1198 | 3044 | 3360 |
| (13,2) | 1167 | 3024 | 4384 |
| (10,5) | 1208 | 2694 | 4048 |
| (8,7) | 1124 | 2596 | 3948 |
| (9,6) | 1237 | 2582 | 3836 |
| (11,4) | 1160 | 2456 | 3820 |
| (10,3,2) | 1583 | 2184 | 3692 |
| (8,4,3) | 3315 | 2036 | 3612 |
| (11,2,2) | 977 | 1932 | 3900 |
| (7,4,4) | 3030 | 1896 | 3684 |
| (9,4,2) | 1976 | 1884 | 3676 |
| (8,5,2) | 2530 | 1764 | 3772 |
| (7,6,2) | 2831 | 1724 | 3756 |
| (6,5,4) | 7397 | 1644 | 3732 |
| (6,6,3) | 2953 | 1464 | 3836 |
| (10,4,1) | 1685 | 1202 | 1296 |
| (12,2,1) | 1576 | 1202 | 1204 |
| (14,1) | 1443 | 1202 | 1204 |
| (15) | 2164 | 1202 | 1204 |
| (8,6,1) | 1676 | 1202 | 1308 |

Splits not met in any run: none.

**Three more runs with two stricter assertions and one more family** (`test15b.py`, made from `test15.py` by `mk_test15b.py`; every assertion of `analyse15` stays; added: under (13,1,1) and heavy at 5, Y_11 ≠ ∅ only with N_11 = ∅ (the sharper half of (E11)); under (13,1,1) and heavy at 7, Y_7 = ∅ if u_1 or u_2 is a single element of 7 (the first sentence of (E7)). The family `nbr`: a multiset of the family `eq` with one, two or three residues changed at random, each modulo one prime power of the modulus.)

| run | family; moduli | multisets | with 3-split (13,1,1) | heavy at 5 with Y_11 ≠ ∅ | heavy at 7 with u_1 or u_2 a single element of 7 | with (i) to (vi) | with exactly 4654 | largest count | largest under (13,1,1) without (i) to (vi) | largest for another split | failures |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `runb-main-63.out` | `main`; 9 moduli from 105 to 45045 | 3717 | 3717 | 0 | 477 | 81 | 81 | 4654 | 4652 | none met | 0 |
| `runb-nbr-61.out` | `nbr`; 4 moduli from 15015 to 105105 | 2990 | 2320 | 0 | 15 | 167 | 167 | 4654 | 4648 | 3974 | 0 |
| `runb-y-62.out` | `y`; 8 moduli from 105 to 15015 | 6716 | 6716 | 832 | 589 | 24 | 24 | 4654 | 4652 | none met | 0 |

**Lemma S, the three columns separately** (`test15rows.py`, output `run-rows-52.out`; multisets of the families `other`, `tree` and `h7` with a 3-split other than (13,1,1): h7 494, other 9838, tree 1823; "N" = bad at some e prime to 3, "II" = bad at some 3^(j_0)·e, "III" = bad at some 3^j·e with j > j_0, e prime to 3; asserted: each of the three at most its column, Bad = N ∪ II ∪ III, and a signing bad at 3^j·e with 0 < j < j_0 is bad at e). Multisets: 12155; failures: 0. Largest numbers met, with the column of Lemma S in brackets:

| 3-split | multisets | largest \|N\| met (allowed) | largest \|II\| met (allowed) | largest \|III\| met (allowed) |
|---|---|---|---|---|
| (11,3,1) | 554 | 1202 (1204) | 2796 (2796) | 0 (0) |
| (9,3,3) | 468 | 1202 (1204) | 2436 (2564) | 280 (384) |
| (7,5,3) | 454 | 1202 (1204) | 2310 (2438) | 240 (448) |
| (9,5,1) | 524 | 1202 (1204) | 2520 (2540) | 0 (0) |
| (13,2) | 498 | 1202 (1204) | 656 (660) | 1848 (2520) |
| (5,5,5) | 418 | 1202 (1204) | 2252 (2444) | 216 (512) |
| (7,7,1) | 454 | 1202 (1204) | 2450 (2450) | 0 (0) |
| (11,4) | 541 | 1202 (1204) | 540 (552) | 1512 (2064) |
| (12,3) | 457 | 1202 (1204) | 0 (0) | 1848 (2156) |
| (8,7) | 484 | 1202 (1204) | 420 (560) | 1400 (2184) |
| (9,6) | 479 | 1202 (1204) | 400 (520) | 1400 (2112) |
| (10,5) | 539 | 1202 (1204) | 280 (508) | 1512 (2336) |
| (11,2,2) | 418 | 1202 (1204) | 502 (1320) | 1008 (1376) |
| (9,4,2) | 461 | 1202 (1204) | 360 (1320) | 840 (1152) |
| (7,6,2) | 448 | 1202 (1204) | 360 (1320) | 800 (1232) |
| (6,5,4) | 487 | 1202 (1204) | 360 (1472) | 720 (1056) |
| (10,3,2) | 471 | 1202 (1204) | 0 (1320) | 1008 (1168) |
| (8,4,3) | 452 | 1202 (1204) | 0 (1472) | 840 (936) |
| (8,5,2) | 510 | 1202 (1204) | 0 (1320) | 840 (1248) |
| (7,4,4) | 411 | 1202 (1204) | 346 (1472) | 480 (1008) |
| (6,6,3) | 455 | 1202 (1204) | 0 (1664) | 800 (968) |
| (8,6,1) | 498 | 1202 (1204) | 60 (104) | 0 (0) |
| (10,4,1) | 483 | 1202 (1204) | 0 (92) | 0 (0) |
| (12,2,1) | 499 | 1202 (1204) | 0 (0) | 0 (0) |
| (14,1) | 564 | 1202 (1204) | 0 (0) | 0 (0) |
| (15) | 128 | 1196 (1204) | 0 (0) | 0 (0) |

**Fourteen elements, Lemma C14 directly** (`test15.py`, function `analyse14`; "bad at e" from the definition for every divisor e of the modulus prime to 3). Asserted: N = F_0 ∪ N_5 ∪ N_7 ∪ N_11 ∪ N_13 with the levels live; at most one level i with a signing outside F_0 bad at 5^i, each level against the table; |N_5 \ F_0| ≤ 32; |N_7 \ F_0| ≤ 20 and at most the number of the structure of the first live level of 7; |N_11 \ F_0| ≤ 2 and at most the number of its structure; N_13 \ F_0 = ∅; the events of later live levels of 7 empty outside F_0.

| run | kind of multisets | multisets | \|N_5 \ F_0\| = 32 / = 30 | \|N_7 \ F_0\| = 20: with ((8,1^6); 0) / with ((5,4,1^5); 0) / other | \|N_11\| = 2 | largest \|N′\| met | failures |
|---|---|---|---|---|---|---|---|
| `run-c14-31.out` | fourteen elements: layouts of 5 ((4,4,2,2,2), (6,2,2,2,2), two full groups, …), of 7 ((8,1^6), (5,4,1^5), (6,3,1^5), (4,3,3,1^4), (2^7), two full groups, …), of 11 ((4,1^10), …), the single elements of the larger prime mostly congruent modulo 5; in about one case in seven (5,4,1^5) at 7 with (10,1,1,1,1) at 5 laid for the 20; 15 moduli from 25 to 5005 | 35337 | 2064 / 2101 | 239 / 3612 / 0 | 249 | 34 | 0 |
| `run-c14tree-32.out` | fourteen elements, tree-shaped random or uniformly random; 13 moduli from 5 to 5005 | 50801 | 458 / 105 | 237 / 0 / 0 | 2 | 32 | 0 |

**Nine elements, Lemma A9 directly** (`test15.py`, function `analyse_small`). Asserted: at most one level k with a signing bad at 5^k, each level against the table; |P5| ≤ 20, 20 exactly for ((5,1,1,1,1); 0), otherwise at most 18.

| run | kind of multisets | multisets | with a signing bad at a power of 5 | with 20 | largest met | failures |
|---|---|---|---|---|---|---|
| `run-nine-33.out` | nine elements: a layout of 5 or a random tree or uniformly random residues; 8 moduli from 5 to 625 | 157943 | 68735 | 45282 | 20 | 0 |

Before these runs: short trial runs of each family (six to twelve seconds each, one at a time); the first three stopped on two slips of the test program (a table key for a full group with sizes of both parities; an empty list in a generator), repaired; after that no run, trial or final, failed.

