*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*


**(4) On twenty-four elements** (`test_row24.py`; all 16777216 signings in bit arrays; the sets of bad signings at each divisor by `exactn`). For every multiset B of the row, **ASSERTED:** the cover as an equality of sets, Bad(B) \ F_0 = E ∪ S′ ∪ III° ∪ N′(B); |E| = 384384 and E ⊂ II; a signing bad at a level below j_0 is bad at SOME divisor prime to 3 (as returned this line said "is bad at the part of d prime to 3"; the first two forms of the program assert only the weaker form, and every multiset that they met has split level 1, so that the clause met no case; the third form asserts the clause itself, on two multisets of split level 2: (7); referee r1464b's change 1); **Lemma III**: the parts on X and Y of every signing of III° are a pair of 𝒫(X, Y) (formed on the two classes alone), its part on Z has sum 0, |III°| ≤ 6·(the number of pairs that occur) ≤ 6·|𝒫| ≤ 6·11896, and all assertions of (1) for (X, Y) (the fourth form in the runs as returned, the fifth in the runs of (7)); **Lemma S (1)**: every signing of S′ with σ(Y) = σ(Z) has η′ ∈ N′(A); every other one has η′ ∈ N′(A) (kind (b1)) or θ ∈ N′(A′) with σ(X) = σ(Z) (kind (b2)); |S′| ≤ W⁺(A) + |N′(A′)| with the actual numbers; **Lemma S (2)**: W⁺(A) ≤ 9576; |N′(A)| ≤ 544, |N′(A′)| ≤ 2178, |N′(B)| ≤ 30928; and the theorem's 498442. Named multisets (`test_row24.py named`, output `test_row24-named.out`) and the built variants of (5) (`test_row24.py file variants.txt`, output `test_row24-variants.out`): for each the pieces are printed; the lines of the best multiset known:

```
@@CMD:sed -n '1,4p' test_row24-named.out | cut -c1-330@@
```

Random multisets of the row (`test_row24.py random 41 240`, second form; two kinds: residues modulo 5, 7, 25, 35 by palettes or by lists near the heavy ones, single elements among them; and "aligned": A = X ∪ Z one full group at 5 with one of the five lists of eighteen, Z a class of four, or inside the largest class, or anywhere, Y in the class of Z, or Y ∪ Z one full group (2,2,2,2,2), or anywhere). Its output:

```
@@CMD:cut -c1-150 test_row24-random-41.out@@
```

(`Sp` is |S′|, `S` is |S′ \ N′(B)|, `IIIo` is |III°|, `Np` is |N′(B)|, `Wp` is W⁺(A), `NA`, `NA2` are |N′(A)|, |N′(A′)|, `kb1`, `kb2` the numbers of signings of the kinds (b1), (b2), `pairs` is |𝒫(X, Y)|, `out` the number of bad signings outside F_0.)

**(5) The row's best structure with a second level of 5 and of 7, with 11, and with single elements** (`mkvariants.py`: built multisets, each counted exactly by the coordinator's `exactmulti.py`; output `mkvariants.out`; then all assertions of (4) on each, `test_row24-variants.out`). The residues modulo 3^5 of the best multiset stay in every variant, so the first split and the tree of classes at 3 stay.

```
@@CMD:sed 's/ *Z_/  Z_/; s/ below 3206110).*/ below 3206110)/' mkvariants.out@@
```

The pieces of the largest (from `test_row24-variants.out`):

```
@@CMD:grep -A3 '^V3 = V1 with eleven classes modulo 11, the two pairs of Z in one class' test_row24-variants.out | cut -c1-330@@
```

Multisets of twenty-four elements built on the named pair with 11896 pairs (their classes modulo 3 are 3X, 3Y + 1 and four equal elements, which are put in each of the five classes modulo 5 in turn; `named2.py` writes them into `variants2.txt`; output `test_row24-variants2.out`; all assertions of (4) on each); the lines with their pieces:

```
@@CMD:grep 'bad signings' test_row24-variants2.out | sed 's/^ *//' | cut -c1-230@@
```

So |III°| = 71376 = 6·11896 is attained. A second level of 7 under a class of ten modulo 7 does not exist as a full group with equal sums: seven classes with equal sums of signs need sizes of one parity, and ten is neither a sum of seven odd numbers nor of seven even numbers of at least two; V7 is the nearest thing (the fourteen elements of X in the seven classes modulo 49 above one class modulo 7) and loses. Walks with single elements (`walk24.py`: from the best multiset on Z_8505 and from V1 on Z_42525; one element at a time, or a pair together, gets another residue modulo 5, 7 or 25; the residues modulo 3^5 stay; every count exact; a step is kept if the count does not fall):

```
@@CMD:grep -h '^start\|^end\|step' walk24-best-61.out walk24-best25-62.out | cut -c1-230@@
```

**(6) What is met and what is not.** Met exactly: |E| = 384384 (every multiset); **11896 pairs and |III°| = 71376 = 6·11896** (Lemma P's and Lemma III's numbers); 11856 pairs for X of 3-split (6,4,4) and of 3-split (10,2,2), and |III°| = 71136 = 6·11856; the case numbers 11496 and 10600 of (6,6,2). Probed from below only: 11844 and 11784 (Lemma P) and 498442 (the theorem); 11872 and 11840 cannot be met (Lemma P⁺ (O1), (O3)), nor 9576 and 11754 given T18's Remark N18′ (Remark S⁺ (i)) (brought up to date after the second looks); the largest values met for each are in the tables and outputs above. What the tests cannot show: no modulus is exhausted; the built families follow the proofs (pairs on trees of classes at 3, palettes modulo 5 and 7); the walks are short and start from one structure. (After the reports, (7): met also the number 11600 of case (C1), 11856 in a second sub-case of (10,2,2), and |N′(B)| = 30928 and |N′(A′)| = 2178 inside the row; 11872 is not only not met: by Lemma P⁺ (O1) the case (10,2,2) has exactly 11856.)
