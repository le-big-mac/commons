
### Tests of the second row, (12,4,4)

`t_1244.py` (mine; it uses `an.py`, `t_iii.class_facts`, `t_s.nprime`). ASSERTED for every multiset with 3-split (12,4,4): the cover and |E| = 26334; every signing of III° has its part on X in O\*(X) (found by brute force on X alone) and parts of sum 0 on Y and Z; |O\*(X)| ≤ 146; |III°| ≤ 36·|O\*(X)| ≤ 5256; every signing of S′ has σ(Y) = σ(Z) ≠ σ(X) and (ε|X, −ε|Y) ∈ N′(A) (N′(A) by brute force on the sixteen elements); |S′| ≤ W(A) ≤ 708; |N′(A)| ≤ 136; |N′(B)| ≤ 2178, and ≤ 2076 unless (4,4,4,4,4); under (4,4,4,4,4) |S′| ≤ 572 (the theorem has 560; the program was written with 572); the count outside F_0 ≤ 34374. Kinds: `named` (the brief's multiset of this row: 218722 = 184756 + 26334 + 5184 + 544 + 1904, with |O\*(X)| = 144 and W(A) = 544 = |S′|; T20's best at level 1 on Z_105: 26334 + 544 + 1904); `heavy` (ten pairs on Z_105, Z_1155, Z_1365, Z_735, one full group of 5 with one of the seven heavy lists at level 1, the classes spread at random); `tree` (random 3-trees as in `t_iii.py`, with a class of twelve). **Met or bounded:** 26334 exact; the three weights of `hc2.py` are met as values of |S′| = W(A) (512, 552, 520 in the run heavy-61); 708 bounded; 146 and 5256 are met (after the second referee's report, its change 3: the multiset on Z_135 that it names, which by its word is the other text's on this row, counted by me: |III°| = 5256 with |O\*(X)| = 146; my runs had 144 and 5184, the table); 34374 bounded. `hc2.py` (its output), then the table of the runs:

```
@FILE:o-hc2.txt@
```

@FILE:tbl-1244.md@

**What these tests do not reach.** The case N_5(A) = ∅ with many signings in N′(A) (the 708 = 118·6); the 3-splits of the class of twelve that give |O\*| = 146 by T16's sentence ((8,2,2) with 114 + 32) only as far as the random trees reach them; the runs were short (150 and 200 seconds).
