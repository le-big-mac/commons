*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

## 2. Theorem T26 in two statements, each with its "Given"

*(Restated after the reports. Statement (II) is the theorem of the text as returned, with no number changed. Statement (I) is new: its "Given" is referee tb's "form C", its numbers are formed by my program and agree with the referee's; read by nobody.)*

**Theorem T26 (I) (no value for eighteen to twenty-four elements given).** *Given (each with its standing in the words of its own text; part 6 has the longer quotations, all cut by program):*
- *(1) R (`below/r/result.final.md`), Statement 4: the Rules (R0), (R1), (R2), (R3), (R4), (R4′), (R5), (R6), (R6″) for every even number of elements with the clauses (Cover), (Rows), (os), (Halves); Statement 1 (rule D, (D3)); these given the Facts (Lemma T, (G), (H)), which R proves from the definitions. R on who has read it: "@@Q_R@@" Statement 4 was added at R's first revision; in the words of its head, "@@Q_S4HEAD@@" (the changed "Given" is what the clause (os) takes).*
- *(2) R, Statement 2: (O1) to (O5) and the rule for os (O6), with Remark O7 (which rests on Remark F4); Statement 3: |N(B)| ≤ U(r) for odd r, with U(25), U(27), …, U(37) = 1241204, 4664560, 17713138, 67629926, 259283380, 996494992, 3844076506, given lemmas of `quarter/two` and `root/three` that R quotes and did not prove again.*
- *(3) J (`below/j/result.final.md`), (J3): NP(26), …, NP(38) = 311082, 1244332, 4977330, 19909320, 79637282, 318549134, 1274196536; J is, in its words, "@@Q_JV@@", and "@@Q_J@@"*
- *(4-I) Of the paragraph "Given" of T24 (`round24e/t24/result.final.md`) these numbers and no others. b(1), …, b(17), the first seventeen of its list; T24: "β(2), …, β(17) and β(19) = T19's Theorem 1 as T22 lists them"; of the same values J18's head says: "@@Q_J18NONE@@". NP(2), …, NP(24), in T24's words (bold marks left out): "@@Q_T24NP@@"; so NP(16), …, NP(24), which the seven largest rows take, are T16's Lemma N16 (e), T18's Lemma N18, T20's Lemma N20, N22's Lemma N22 and N24's Lemma N24. NU(1), …, NU(23): "@@Q_T24NU@@". os(3), …, os(13), the first six of: "@@Q_T24OS@@". T24 was read so: "@@Q_T24READ@@". Whether the lemma texts for eighteen to twenty-four elements (NP(18), …, NP(24), NU(19), NU(21), NU(23)) are themselves given a value for eighteen or more elements I did not trace (part 6).*

*No numbered hypothesis. Nothing else is given; in particular no b(r) and no os(r) for r ≥ 18, no os(15), os(17), and no joined statement.*

Let n be odd. **(a)** For m = 26, 28, 30, 32, 34, 36, 38 every multiset of m elements of Z_n has at most X_I(m) bad signings, where

@@XLIST_I@@;

and X_I(m)²·m < 4^m for each of the seven. So β(m) ≤ X_I(m)/2^m < 1/√m for m = 26, 28, …, 38. **(b)** For r = 18, 20, 22, 24 every multiset of r elements of Z_n has at most b_I(r) bad signings, with b_I(18), b_I(20), b_I(22), b_I(24) = @@EVEN_I@@. For r = 19, 21, …, 37 every multiset of r elements has at most b_I(r) bad signings, at most os_I(r) with a sum other than ±3, and |N| ≤ NU(r), with (b_I(r), os_I(r), NU(r)):

@@BLIST_I@@.

And every multiset of fifteen (seventeen) elements has at most 3538 (13072) bad signings with a sum other than ±3.

**(c)** (The recursion.) These numbers are formed size after size from 18 to 38, each size from numbers of smaller sizes and its own NP or NU only:
- *odd r, 19 ≤ r ≤ 37:* NU(r) := the NU(r) of T24's "Given" for r = 19, 21, 23 and U(r) for r ≥ 25 (R, Statement 3). b_I(r) := the largest, over the first splits of r, of the row's number of R's Statement 2: NU(r) by (O1); NU(r) + b(a)·b(c) by (O2); NU(r) + |E| + (the bound for S′ of (O3), which is (D3) of Statement 1) + b(x)·b(y)·b(z) by (O3); NU(r) + min((R6), (R6″)) + b(x)·b(y)·b(z) by (O4); for a class of one element NU(r) + the smaller of the (R5) number of (O5) and the number of (O3) or (O4), whichever of the two holds beside it. os_I(r) := the largest number of (O6), with Remark O7 in the rows (a, 2) and (a, 4). These take: NP(s) for even s ≤ r − 1; NU(s) for odd s ≤ r − 2; b(s) for s ≤ r − 2; os(r − 2) and os(r − 4).
- *even m, 18 ≤ m ≤ 38:* NP(m) := the NP(m) of T24's "Given" for m ≤ 24 and J's number for m ≥ 26. X_I(m) := Z(m) + the largest, over the first splits of m, of the number of the clause (Rows) of R's Statement 4, where the bound for S′ is the least of (R4), (R4′) and rule D, and the bound for II in a row of one even and two odd classes is the smaller of (R6) and (R6″); then b_I(m) := X_I(m), O(m) = X_I(m) − Z(m). These take: NP(s) for even s ≤ m; NU(s) for odd s ≤ m − 1; b(s) for s ≤ m − 2; os(s) for odd s ≤ m − 3.
- *below 18:* b(s), NP(s), NU(s) of T24's "Given"; os(s) of T24's "Given" for s ≤ 13; os(15) = 3538 and os(17) = 13072 by (O6) with Remark O7 at fifteen and seventeen (the rows (10,5) and (12,5)), each beside the b(s) of the "Given".
- No size takes b or os of itself or of a larger size, and no NP or NU of a larger size; its own NP(m) or NU(r) is a lemma text's, J's or R's and not the table's.
- *Halves:* as the clause (Halves) says: ⌊P·P′/2⌋ in t_X, t_Y, t_Z; 2·⌊NU(a+1)/2⌋·⌊NU(c+1)/2⌋ in (R5); ⌊NU(x+z)/2⌋ and ⌊NP(y+z)/2⌋ in (R6); in PP the whole expression rounded down. Every number that enters is even, so no half has a remainder.

*What (I) takes of T24's "Given", by the program's log (`formc26.out`):* b(r) for r = 1, …, 17; NP(r) for r = 2, 4, …, 24; NU(r) for r = 3, 5, …, 23; os(r) for r = 3, 5, …, 13. *With os(3), …, os(13) formed by (O6) and Remark O7 as well (0, 2, 18, 74, 268, 954), so that no os is given at all, every number of (a) and (b) is the same* (`formc26.out`).

**Theorem T26 (II) (with the values for eighteen to twenty-four elements; the theorem of the text as returned).** *Given: all that (I) is given, and in addition:*
- *(4-II) b(24) = 3206110, in the coordinator's line: "@@Q_BRIEF24@@" (= 3206110/16777216); the four heads are quoted in part 6. So four joined statements are taken: Theorem J24, and under it Theorems J18, J20, J22, which state the b(18), b(20), b(22) of T24's "Given".*
- *(5-II) b(18), …, b(23) of T24's "Given", as they stand there: "@@Q_T24B@@" (the last clause is T24's, of its own table; in this table b(23) enters 56 rows of the sizes 25 to 38, the first (23,2) of 25 and (23,3) of 26, none of them a largest row or a largest os row: both referees, each alone; the count is referee ta's, formed again by my program).*

Let n be odd. **(a)** For m = 26, 28, 30, 32, 34, 36, 38 every multiset of m elements of Z_n has at most X_II(m) bad signings, where

@@XLIST@@;

and X_II(m)²·m < 4^m for each of the seven. **(b)** For r = 25, 27, …, 37 every multiset of r elements of Z_n has at most b(r) bad signings, at most os(r) bad signings with a sum other than ±3, and |N| ≤ NU(r), with (b(r), os(r), NU(r)):

@@BLIST@@.

**(c)** (The recursion.) As (I) (c), started at 25: the odd r from 25 to 37 and the even m from 26 to 38 are formed by the same sentences; below 25 the b(s), NP(s), NU(s) of T24's "Given" and b(24) of (4-II); os(s) of T24's "Given" for s ≤ 13; and os(15), os(17), os(19), os(21), os(23) = 3538, 13072, 49036, 184582, 701110 by (O6) with Remark O7, each beside the b(s) of the "Given" (the clause (os) of Statement 4: "the smaller for each size"). *With T24's os(s) for all s ≤ 21 instead (the list of R's Remark T26), no number of (a) or (b) of (II) changes*; only os(23) is then 737202 (`table26.out`).

**Which numbers differ between (I) and (II).** X(38): 44519516880 in (I), 44392644048 in (II). os(23): 713014 and 701110. os(25), os(27), os(29): 3039348, 11554192, 44093906 in (I) and 2994724, 11360000, 43503242 in (II). And b(18), …, b(24): 59092, 65832, 224768, 249772, 861204, 953916, 3297596 by the rules in (I), against the 57604, 65526, 219190, 248462, 836930, 947100, 3206110 that (II) is given. Nothing else: X(26), …, X(36), every b(r) and NU(r) for r ≥ 25 and os(31), …, os(37) are the same numbers (`formc26.out`). **β(m) < 1/√m for the seven sizes follows from (I) already;** (II) adds only the smaller numbers.

