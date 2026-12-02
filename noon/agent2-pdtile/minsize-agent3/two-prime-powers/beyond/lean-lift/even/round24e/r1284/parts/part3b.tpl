**(7) After the two referees' reports** (new programs; of the programs of the text as returned only `hc.py` and `assemble.py` were changed). `pairs_forms.py`: Π(X, Y) from its definition, split into the types A, B1, B2, with badness by the integer forms of `exactn.py`: a second criterion for the pairs, which can hold a modulus of six primes (`r1284lib.py` cannot). `t_named2.py`: referee r1284a's built pairs, and one of mine with a class of my own of the kind of (g1), with every assertion of `t_pairs.py`. `t_added.py`: the two multisets of referee r1284b with every assertion of `t_row.py`; the lifts of five pairs to twenty-four elements; the formula of Remark Y. `t_pairs75.py` and `t_pairs755.py`: the finer numbers of the 3-split (7,5) and their premise, with `t_pairs.py` unchanged underneath. `t_v5.py`: the computation of Remark V. Launched as: `pairs_forms.py lead` and `t_named2.py` each alone, then one chain of six runs, one after another (the three modes of `t_added.py`, `pairs_forms.py named`, the two runs of `t_pairs75.py`), then `t_pairs755.py` (a try of twenty seconds, `pairs755-try.out`, which is not in the blocks, and one run), then `hc.py` again, and after it `t_v5.py` twice (its first run held the formulas against counts on structures drawn at random, all but the first of which had no signing in S′; I changed the choice of the structures and ran it again; `v5.out` is the second run). (The order of these last runs is corrected after the second looks, referee r1284b's change 8: the text had "and `hc.py` again at the end", and by the file times `hc.out` was older than `v5.out`.) The helper scripts of the revision, by name: `edit_after.py` and `edit_after2.py` (the replacements in the parts of the text), `fix_hc2.py` (the sums of the revision in `hc.py`), `fix_asm8.py` and `fix_asm9.py` (`assemble.py`), `fix_v5.py` (the choice of the structures in `t_v5.py`, before its second run). Every `.err` file is empty.

| statement | clause | asserted by a program of mine? | on what |
|---|---|---|---|
| Lemma A128 | "11152 is attained" | yes (`pairs_forms.py lead`: \|Π\| = 11152) | the referee's pair, counted by the second criterion |
| Lemma A128 | "10988 is attained with N′(X) = ∅" | \|Π\| = 10988 is asserted (`t_named2.py`, pairs (g1) and (a3)); that N′(X) is empty is printed, not asserted (said after the second looks, referee r1284b's change 4; its own counter has N′(X) = ∅ for (g1)) | the referee's class (g1) |
| Lemma A128 | "\|Π\| ≤ 10896 if N′(X) = ∅ and, for (8,2,2), N′(X_8 ∪ P) = ∅ or N′(X_8 ∪ P′) = ∅" | no: `t_pairs.py` asserts it with "\|II(X) \ F_0\| ≤ 112" in the place of the two sets, and R1264's sentence, which joins the two, is asserted by no program of mine (by referee r1284a's `ref_fam.py`, "on few classes") | |
| Lemma A128 | the finer numbers of (7,5); the premise a_N ≤ 56, a_N + a_S ≤ 128 | the premise: yes; the numbers: as the numbers by the 3-split of Y, NOT as 5040 + 72·M_Y + 168·\|O(Y)\| in the pair's own numbers, nor the step 70·a_N + M_Y·a_S (said after the second looks, referee r1284b's change 4); both referees' programs assert those forms too, on pairs of the case that they counted (their counts) (`t_pairs75.py`, `t_pairs755.py`) | the pairs of the three runs below |
| the two criteria | \|Π\| by `r1284lib.py` equals \|Π\| by the forms of `exactn.py` | yes (`pairs_forms.py named`) | the sixteen named pairs |
| Lemma III1284, Remark C (3) | \|III°\| = 65928, 65760 in the lifts; \|III°\| ≤ 6·\|Π\| | yes (`t_added.py`) | six multisets of twenty-four elements |
| Lemma S1284, Remark C (5) | \|S_ZD\| = 512 | yes (`t_added.py row`) | one multiset |
| Remark Y | W_Y = 3960 + 594·a | yes (`t_added.py wy`) | all placings of Z on Z_5 |
| Remark V | the six largest values over every structure of 5, each attained; the formulas against the count over all signings | yes (`t_v5.py`) | every structure; twenty structures on Z_15 |
| Remark J, (V5), the sums told after the reports | the arithmetic | yes (`hc.py`) | |

The pair with 11152 (`pairs_forms.py lead`; referee r1284a's pair):

@@BLOCK:forms-lead.out@@

Referee r1284a's built pairs and the pair (g2), counted again (`t_named2.py`):

@@BLOCK:named2.out@@

The two criteria against each other on the named pairs of (2) and of this part (`pairs_forms.py named`):

@@BLOCK:forms-named.out@@

The two multisets of referee r1284b (`t_added.py row`):

@@BLOCK:added-row.out@@

The lifts of five pairs to twenty-four elements (`t_added.py lifts`: X times 3, Y times 3 plus 1, Z four equal elements at 2; the referee put Z elsewhere, so the totals and N′ differ from its `lifts.out`, and |III°| does not):

@@BLOCK:added-lifts.out@@

Remark Y (`t_added.py wy`):

@@BLOCK:added-wy.out@@

The finer count of (7,5) (`t_pairs75.py`):

@@BLOCK:pairs75-x75-41.out@@

@@BLOCK:pairs75-top-42.out@@

In these two runs the moduli are powers of 3, where no part on X_5 with five equal signs is bad, so a_N = 0 throughout. `t_pairs755.py` has X of 3-split (7,5) on Z_45 and Z_135 with the class of five mostly in five classes modulo 5:

@@BLOCK:pairs755-44.out@@

Remark V (`t_v5.py`: every structure of 5, then the formulas against whole counts on Z_15):

@@BLOCK:v5.out@@

The arithmetic as it stands now is the block of (6): `hc.py` was run again after the last change (and once more after the second looks: (8)).
