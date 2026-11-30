
### Tests added after the two referees' reports

(Everything in this block was added after the reports. The outputs printed above are those of the text as returned and are left as they were.)

**The referees' multisets, counted here.** `named864.py named864b.txt` (both counters, asserted equal; output `named864b.out`):

@@named864b.out@@

So the second referee's multiset on Z_4725 has 57528 bad signings and 8908 = 7056 + 120 + 1248 + 484 outside F_0, as its report says; and the first referee's multiset on Z_105 has |S′| = 18 with n_X ≠ 0 under (6,4,4,2,2) (the text as returned says, of its own runs, "16 with n_X ≠ 0": true of those runs, and no bound is touched: 18 = n_X·n_Z/2 ≤ 34). `pairsref.py named864b.txt` (output `pairsref.out`) gives for the same two multisets the pair counts of Remark E864″ (a):

@@pairsref.out@@

`planted.py` (output `planted.out`): the second referee's planted pair on Z_189, two multisets with the same residues modulo 27 and different |III \ F_0| (its change 2):

@@planted.out@@

**The added assertions.** `after864.py` runs `test864.py` and `hand864.py` unchanged (it executes their text) with the function `check18` wrapped: after every assertion of `test864.py` it ASSERTS for the same multiset:
- S1: **Fact (S), signing by signing**: for every signing of S′ and every two classes with different sums, the pair (ε|C, −ε|C′) lies in N′(C ∪ C′), counted from the definition.
- S2: **Remark E864″ (a), signing by signing**: for every signing of S′ there is one divisor e > 1 prime to 3 at which all three pairs are bad; and |T_X| ≤ P_X, |T_Y| ≤ P_Y, |T_Z| ≤ P_Z with the pair counts computed from the definition.
- R1: **Lemma E864⁺ (2⁺)**: under (4,4,4,4,2): |S′| ≤ 16; ≤ 8 if n_X ≠ 0 and n_Y = 0; ≤ 4 with T_X = T_Y = ∅ if both are not 0; |S′| + |N′| ≤ 560.
- R2: **Lemma E864⁺ (3⁺)**: under (6,4,4,2,2): |S′| ≤ 136; if n_X ≠ 0: |S′| ≤ 34 and n_Y ∈ {0, 8}; |S′| + |N′| ≤ 648.
- R3: T18's Remark N18′ (i), (ii) as used: P5 is not one of 141, …, 159, 163, …, 168; P5 ≤ 140 ⇒ |N′| ≤ 428; 140 < P5 ≤ 256 ⇒ |N′| ≤ P5 + 32.
- R4: **Remark E864″ (b)**: |III \ F_0| > 1224 ⇒ X has 3-split (4,2,2) and Y splits at a deeper level. (NOT asserted: that Y then has a bad signing outside its F_0.)

NOT asserted by these runs: the 606 as a sum (only |N′| ≤ 428, with |S′| ≤ 178 from before); "the first live level of A^Y is i" and the other steps of the proof of (3⁺) one by one (asserted is its conclusion, n_Y ∈ {0, 8}); the 8864 as a count (asserted are its three pieces 7056, 1248, 560).

%%met2.md%%

**The runs** (the title, the numbers by kind, the last lines; the whole outputs are the files named). `after864.py test exh15 3 420` (`a-exh15.out`: every triple of vectors of the five heavy structures on Z_15, complete), `test exh105 3 170` (`a-exh105.out`), `test tree 3 230` (`a-tree.out`: 3-trees inside the classes), `test rand 3 170` (`a-rand.out`), `hand h1 … h6 3 40` (`a-h1.out` to `a-h6.out`; h5 has split level 2):

@@a-exh15.out@@^after864|^mode|complete rounds|count  \(4,4,4,4,2\): |count  \(6,4,4,2,2\): n_X|eighteen through|no assertion
@@a-exh105.out@@^after864|^mode|in round|count  \(4,4,4,4,2\): |count  \(6,4,4,2,2\): n_X|eighteen through|no assertion
@@a-tree.out@@^after864|^mode|count  \(4,4,4,4,2\): |count  \(6,4,4,2,2\): n_X|eighteen through|III above|largest met  (BAD|III): |no assertion
@@a-rand.out@@^after864|^mode|count  \(4,4,4,4,2\): |count  \(6,4,4,2,2\): n_X|eighteen through|no assertion
@@a-h1.out@@^after864|count  \(6,4,4,2,2\): n_X|eighteen through|no assertion
@@a-h2.out@@^after864|count  \(4,4,4,4,2\): |eighteen through|no assertion
@@a-h3.out@@^after864|count  \(6,4,4,2,2\): n_X|eighteen through|no assertion
@@a-h4.out@@^after864|eighteen through|no assertion
@@a-h5.out@@^after864|count  \(4,4,4,4,2\): |count  \(6,4,4,2,2\): n_X|eighteen through|split level 2|no assertion
@@a-h6.out@@^after864|count  \(6,4,4,2,2\): n_X|eighteen through|no assertion

`climb864.py` (the structure of 5 held; Z_525, so that a second level of 5 is there; outputs `c-102222.out`, `c-66222.out`, `c-84222.out`), their last lines:

@@c-102222.out@@^climb864|values at which
@@c-66222.out@@^climb864|values at which
@@c-84222.out@@^climb864|values at which

`climb864b.py` (the same with two more kinds of start: a structure of 7 dealt pair by pair, and the largest class of 5 in pairs at level 2; written because the first climbs drew the residues modulo 7 at random and did not find the second referee's 604 again; outputs `c2-102222.out`, `c2-66222.out`, `c2-84222.out`), their last lines:

@@c2-102222.out@@^climb864b|values at which
@@c2-66222.out@@^climb864b|values at which
@@c2-84222.out@@^climb864b|values at which

**What stays unprobed** (the referees name it for their runs; it holds for mine too): the three sums 662, 660, 658 from near (above); the 484 of T18's Lemma N18 (b) beyond the one family of the second referee's multiset (its T; my runs made no multiset with T′); N_11 for the fourteen elements X ∪ Y inside an eighteen (the kind needs a class of ten and (4,1^10) at 11; none of my builders makes it); two live levels of 7 (only the few multisets on Z_735 of the mode `rand`); the prime 13 together with 7; split levels above 2 (level 2 only by the kind h5, level 1 with 3-trees by the mode `tree`); the proof of (3⁺) step by step.
