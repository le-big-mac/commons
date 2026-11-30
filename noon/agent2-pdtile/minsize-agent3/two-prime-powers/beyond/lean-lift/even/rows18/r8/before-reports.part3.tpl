## 3. The tests

All counts are exact, from the definition, over all signings (the half with first sign +, doubled). 'Bad at d' is computed by `lib18.py`, T18's counter, copied unchanged into my folder (the tensor basis of Z[ζ_d], one random integer functional as a screen, then the whole integer vector; I read it). `r8lib.py` (mine) builds from it the pieces E, S′, III \ F_0, N′, Bad \ F_0 of a multiset and |N′(A)| of a sub-multiset. **Second counter:** `named864.py` counts each named multiset also with `rcount.py`, the counter of T18's third referee (copied unchanged), and ASSERTS that the two totals are equal and equal to 48620 + Bad \ F_0 of the pieces:

@@named864.out@@

(The first line confirms what Remark R8′ (d) says of the third referee's multiset; the third is the largest that my own built multisets reached, in the first run of the mode `tree` below.)

**What `test864.py` ASSERTS for every multiset B with 3-split (8,6,4)** (function `check18`; X, Y, Z found from the multiset; n_X, n_Y, n_Z counted from the definition as |N′| of the ten, twelve, fourteen elements; T_X, T_Y, T_Z as sets of signings):
- G1: |E| = 7056 exactly (the signings with three equal sums other than 0, and those of them in II: the same number); a signing bad at a d with 0 < v_3(d) < j_0 lies in N.
- G2: n_X ≤ 2, n_Y ∈ {0, 4, 6, 8}, n_Z ≤ 34.
- G3: **Lemma E864 (1)**: S′ = T_X ∪ T_Y ∪ T_Z and |T_X| ≤ n_Y·n_Z/2, |T_Y| ≤ n_X·n_Z/2, |T_Z| ≤ n_X·n_Y/2.
- G4: |S′| ≤ 178; |N′| ≤ 544; **|S′| + |N′| ≤ 662 (Lemma E864 (4))**; |III \ F_0| ≤ 1248; **Bad \ F_0 ≤ 8966 (Theorem R8)**.
- G5: Lemma N18 as used: with P5 = the number of signings outside F_0 bad at a power of 5: P5 ≤ 168 ⇒ |N′| ≤ 456; 168 < P5 ≤ 256 ⇒ |N′| ≤ 288; P5 > 256 ⇒ B is one full group of one of the five structures at a level of 5 and |N′| ≤ 544, 512, 482, 480, 484.
- If B is one full group (4,4,4,4,2) at level 1 or 2 of 5: H1: (A); H2: (B) (n_Y ∈ {0, 8}; the vector; and N′(X ∪ Z) = "bad at 5^i outside F_0" as sets); H3: (C) (the vector if n_Z > 2; and N′(X ∪ Y) ⊂ "bad at 5^i" ∪ {fourteen equal signs} as sets); H4: |S′| ≤ 34, and |S′| ≤ 20 if n_X = 0.
- If B is one full group (6,4,4,2,2): K1: (A′); K2: (B′); K3: (C′), n_Z ≤ 2; K4: |S′| ≤ 142.
- For every multiset A of fourteen elements met (the X ∪ Y of each B on Z_(3m); those of the mode `n14`; and, with the same two assertions in `exh14.py`, every multiset of fourteen elements on Z_35 that meets all seven classes modulo 7) (function `check14`): M1: without a live level of 5 every signing of N′(A) has fourteen equal signs (Statement N14⁺⁺ (i)); M2: if no class of A modulo 5^(i_1) has six or more elements, every signing of N′(A) is bad at 5^(i_1) or has fourteen equal signs (Statement N14⁺⁺ (iii)).
- Mode `pairs` (a class of eight and a class of six on one modulus, the pairs counted over all 256·64 pairs of signings): at most 160 pairs if O_8 or O_6 is empty; at most 128, 208, 204 if both are not empty and j_6 = j_8, j_6 > j_8, j_6 < j_8 (T16's Remark P86′ with its cases); |O_8| ≤ 8, |O_6| ≤ 2.

**NOT asserted by any program of mine:** Statement N14⁺⁺ (ii) as such (no program computes N_7x by its definition; asserted is its consequence (iii), M2); the three sub-bounds 18, 34 of (2) and 18 of (3) as such (they follow from G3 with the asserted values of the n_C); "n_Y ≤ 6 or 8" is asserted as G2; anything for split levels above 2, and for split level 2 only the multisets of the kind h5 (those of h1 to h4 moved one level of 3 down; no 3-trees inside the classes there); the nine structures of Lemma N14; Lemma C18 (5) beyond "more than 256 only for the five structures".

%%met.md%%

**The runs.** (A few lines of each output, chosen by program: the title, the numbers of multisets by kind, the last lines; the largest values are in the paragraph above; the whole outputs are the files named.)

1. `test864.py exh15 1 600`, output `t-exh15.out`: **every** triple of vectors (k_X, k_Y, k_Z) of the five heavy structures on Z_15 (nothing but one level of 5), one from each orbit of the permutations of the classes of equal size (on Z_15 the counts do not change under such a permutation: badness at 5 and at 15 depends only on the five sums of each class and their differences):

@@t-exh15.out@@^mode|complete rounds|vector triples|no assertion

2. `test864.py exh105 1 480`, output `t-exh105-1.out`: the same triples on Z_105, each with residues modulo 7 drawn anew (structures of 7 placed at random or pair by pair; X ∪ Y in seven pairs; few classes; random), in rounds over all triples until the clock (two rounds complete, the third cut):

@@t-exh105-1.out@@^mode|in round|count  fourteen as|no assertion

3. `test864.py rand 1 480`, output `t-rand-1.out`: multisets on Z_(3m), m ∈ {5, 7, 25, 35, 55, 65, 175, 245, 275, 385}: the residues modulo 5 or 25 by the five heavy structures or by seventeen other arrangements or random, at level 1 (with random, grouped or constant second digits) or at level 2; modulo 7 or 49 by structures, X ∪ Y in seven pairs, few classes or random; modulo 11, 13 with a full group of single elements or few classes (a second run, `test864.py rand 2 420`, output `t-rand-2.out`, passed too; its two lines follow the first run's):

@@t-rand-1.out@@^mode|count  eighteen on|count  eighteen, |no assertion
@@t-rand-2.out@@^mode|count  eighteen on|no assertion

4. `hand864.py KIND 1 SECONDS` for the kinds h1 to h6, outputs `t-h1-1.out` to `t-h6-1.out`: the rare cases, built by hand and put through the same `check18`: h1: (6,4,4,2,2) with k_X = (0,3,3,1,1) and n_X ≠ 0 (the ten elements Y ∪ Z are ((6,1,1,1,1); 0) at 5 and (4,1^6) at 7); h2: (4,4,4,4,2) with n_Y = 8 and n_Z > 2 (the case of the count 16 + 4), X ∪ Y in seven pairs modulo 7 in half of them; h3: the case (C′) on Z_75 and Z_525 with the class of six split at level 2 of 5; h4: the middle range, the structures of T18's Lemma N18 (d) at level 2 of 5; h5: one of h1 to h4 at random with every element b replaced by 3b + 1 on the modulus 3n (split level 2; on Z_315, Z_225, Z_1575); h6: (6,4,4,2,2) with k_Y = (0,1,3,1,1) and n_Y = 6 (the twelve elements X ∪ Z have a class of six at 5 and (6,1^6) at 7: the signings of N′(X ∪ Z) with largest prime 7; the other builders never made n_Y = 4 or 6 under (6,4,4,2,2)):

@@t-h1-1.out@@^hand|count  \(|count  eighteen (built|with)|count  eighteen, (at|between)|no assertion
@@t-h2-1.out@@^hand|count  \(|count  eighteen (built|with)|count  eighteen, (at|between)|no assertion
@@t-h3-1.out@@^hand|count  \(|count  eighteen (built|with)|count  eighteen, (at|between)|no assertion
@@t-h4-1.out@@^hand|count  \(|count  eighteen (built|with)|count  eighteen, (at|between)|no assertion
@@t-h5-1.out@@^hand|count  \(|count  eighteen (built|with)|count  eighteen, (at|between)|no assertion
@@t-h6-1.out@@^hand|count  \(|count  eighteen (built|with)|count  eighteen, (at|between)|no assertion

5. `test864.py tree 1 420`, output `t-tree-1.out`: the whole row on moduli with 9, 27, 81, 243 (Z_27, Z_81, Z_135, Z_405, Z_315, Z_945, Z_1215, Z_2835): random 3-trees inside the three classes, in half of the multisets the tree that has III = 1248 (X = [0,0,0,0,1,1,2,2] and Y = three pairs one level deeper) with one of its classes redrawn at times; residues at 5 and 7 by the heavy structures, placed pair by pair or at random (a second run, `test864.py tree 2 420`, output `t-tree-2.out`, passed too; its lines follow the first run's):

@@t-tree-1.out@@^mode|count  eighteen with a|count  eighteen, |equality met  III|largest met  (BAD|III): |no assertion|the largest
@@t-tree-2.out@@^mode|count  eighteen with a|largest met  (BAD|III): |equality met  III|no assertion|the largest

6. `test864.py n14 1 300`, output `t-n14-1.out`: Statement N14⁺⁺ on multisets of fourteen elements on Z_5, Z_7, Z_25, Z_35, Z_55, Z_175, Z_245, Z_385: modulo 7 the structures of case (C) of T14's proof ((8,1^6), (6,1^6), (5,4,1^5), (6,3,1^5), (4,3,3,1^4), (4,3,1^5), (4,1^6), (3,1^6), (1^7) with elements outside), (2^7), two (1^7); modulo 5 or 25 random, or the single elements of the group of 7 in one class, or arrangements with classes of at most five, or with a class of six to ten. (The line "neither bad at 5^(i_1) nor of fourteen equal signs" counts multisets WITH a class of six or more that have such a signing: the builder does make signings of the kinds N_7x and N_11, and only there.)

@@t-n14-1.out@@^mode|count  fourteen|count     of them|largest met|no assertion

6b. `exh14.py 840 …`, four runs, outputs `t-exh14-A.out` to `t-exh14-D.out`: **Statement N14⁺⁺ exhaustively on Z_35**: for each of the fifteen partitions of fourteen into seven parts as the sizes of the classes modulo 7 (so that the fourteen are one full group at level 1 of 7), every way to give the elements residues modulo 5, one from each orbit of the affine maps of Z_5 and of the permutations of the classes of 7 of equal size; M1 and M2 asserted for each. (These orbits are all multisets with that structure of 7: an affine map of Z_5 comes from one of Z_35; and badness at 5, at 7 and at 35 does not change when the seven classes modulo 7 are permuted, since a signing is bad at 35 exactly if the seven slices of the classes at a fifth root of unity are equal.) The first lines of the fifteen structures:

@@t-exh14-A.out@@^structure
@@t-exh14-B.out@@^structure
@@t-exh14-C.out@@^structure
@@t-exh14-D.out@@^structure

7. `test864.py pairs 2 240`, output `t-pairs-2.out` (and a first run with seed 1 of 20 seconds, which passed with the same four largest values; its output is not kept): T16's Remark P86′ on classes of eight and six on Z_9, Z_27, Z_81, Z_243, Z_729, Z_45, Z_135, Z_405, Z_63, Z_189, Z_315 (random 3-trees, the trees (4,2,2) and (2,2,2), pushed down by up to two levels; other residues constant, random or two-valued):

@@t-pairs-2.out@@

**The exact counting asked for first, and the searches.** On Z_(3m) with X ≡ 0, Y ≡ 1, Z ≡ 2 modulo 3 the set III is empty and Bad \ F_0 = E ∪ S′ ∪ N′ with |E| = 7056 (asserted in every count), so the count of a multiset there is 7056 + |S′ ∪ N′|; and E and III depend only on the residues modulo the power of 3, S′ and N′ only on the residues modulo the rest. So a multiset with more than 57604 bad signings and this first split would need |S′ ∪ N′| > 8984 − 7056 − 1248 = 680 for its residues prime to 3. `fam864.py heavy` counts multisets whose residues modulo 5 are one of the five heavy structures dealt to the classes at random, pair by pair, or targeted (s − k_Y a permutation of (4,2,2,2,2), s − k_Z of (4,4,2,2,2) or (6,2,2,2,2)), with a structure of 7 or none; `fam864.py climb` climbs on |S′ ∪ N′| from random and structured starts, moving one residue component of one or two elements. **Nothing above 572 was met** (as |S′| = 120, |N′| = 452, the pieces of the third referee's multiset; the climb on Z_105 came to it from a start of its own). No count came near 680, so I recounted nothing with two programs except the named multisets above.

`fam-heavy35-2.out` (Z_105, 300 seconds; a first run of 20 seconds with seed 1 gave the same five best values, its output is not kept; triples are (|S′ ∪ N′|, |S′|, |N′|)) and `fam-heavy175-3.out` (Z_525, 150 seconds: the same with random second digits modulo 25 for half of the elements):

@@fam-heavy35-2.out@@multisets; best|largest \|S
@@fam-heavy175-3.out@@multisets; best|largest \|S

`fam-climb35-3.out` (Z_105, 600 seconds), `fam-climb175-5.out` (Z_525, 300 seconds), `fam-climb385-6.out` (Z_1155, 300 seconds), their last lines:

@@fam-climb35-3.out@@^mode climb
@@fam-climb175-5.out@@^mode climb
@@fam-climb385-6.out@@^mode climb

(The climbs on Z_525 and Z_1155 are short, with the numbers of starts that their lines show, and reached less than the family counts. The last line of the outputs of `fam864.py heavy` names 680, the number that the row needs: the program was written before Lemma E864 (4) had its 662.)

