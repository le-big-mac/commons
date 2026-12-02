*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

# The row (10,8,6) of twenty-four elements is closed: at most 500952 bad signings outside "sum 0" (3205108 in all; role R1086)

**This is the role's full statement: every multiset of twenty-four elements on an odd modulus whose first split is (10,8,6) has at most 500952 bad signings outside "sum 0", 1002 fewer than 501954, so the row is closed; the statement is given statements of final, refereed texts only and no hypothesis from round24d.** Of the two lemmas asked, the one for S′ comes out below what was asked (at most 14232 under (6,6,4,4,4), where 17010 less the excess of III was allowed and the Rules have 20400), and the one for III has the tree's number 60176 only when the class of ten has no signing in N′, and 61472, that is 1296 more, otherwise; **and the tree's number is not a bound for III°: a multiset of the row has 60416** (on Z_3645, one full group (16,2,2,2,2) at 5, 3184988 bad signings in all, far below the best of the row).

## 0. In short

*Proved, each piece tested by exact counts (part 3):* **Statement C86**, the cover Bad(B) \ F_0 ⊂ E ∪ S′ ∪ III° ∪ N′(B) with |E| = 393840 (R886's Statement C for this row). **Lemma III1086**: the signings of III outside F_0 and N′(B) number at most **60176 if the class of ten has no signing in N′** (the tree's number, attained) and at most **61472** always; behind it Lemma F86, R1066's frame with a class of eight for one class of six, and an evaluation over all orders of the levels of the three classes. **Lemma S1086**: for a heavy B, |S′| ≤ SX + SY + SZ, three numbers formed from the placement of the three classes in the five classes of B at its level of 5; over all 182141 placements of the thirteen heavy lists the sum is at most **14232** under (6,6,4,4,4) and (8,4,4,4,4), **14646** under nine lists, **18024** under (14,4,2,2,2), **18086** under (16,2,2,2,2) (the Rules have 20400 for every B). **Theorem R1086**: with N24's thirteen numbers and H24's 17440 the row has at most **500952** (under (14,4,2,2,2); 500472 under (6,6,4,4,4); 493152 if B is not heavy), and at most 499656 if the class of ten has no signing in N′. *Not proved:* the exact largest value of III° (between 60416, which occurs, and 61472); the exact maximum of the row, which lies **between 488352 and 500952 outside "sum 0" (3192508 and 3205108 in all)**. *Given:* no numbered hypothesis; N24's Lemma N24 (b), H24's Statement 6, R886's Statement U16 (i), (ii) (which rests on T16's Lemma N16 with Remark N16′), T14's Lemma N14 with Remark N14′, R1066's Lemmas L10 and L622, R866's Lemma L8, T16's Lemma S8, T18's Lemma K6, R1064's Fact K, and (P), (G), (H), (F1) as those texts quote them. Remark V says what stands without the two remarks N16′ and N14′. *The counting asked for first:* the row's best structure gains 1536 by a second level of 5 (the class of fourteen one full group (4,4,2,2,2) modulo 25, still pairs) and 8 by 11: **3192508 on Z_467775, 1544 above the count that the map has for the row and 13602 below 3206110**; with single elements at the second level of 5 and with a second level of 7 I met nothing more (Remark B).

The text was written between the time in `start-time.txt` (by the command that made my first program) and the time in `end-time.txt` (by command, when the text was put together), on 2 December 2026.

## 1. What is claimed (numbered statements, each with its "Given")

**Setting and words.** n odd; all counts are numbers of signings (16777216 in all for twenty-four elements, 2704156 of sum 0). Words as in T22's part 1 and in R1066's and R886's "Setting and words": F_0(A) ("sum 0"), N(A) (bad at some e prime to 3, e = 1 included), N′(A) = N(A) \ F_0(A), the 3-split, the split level j_A (∞ if A never meets two classes modulo a power of 3), II(A) (bad at some d with v_3(d) = j_A), III(A) (bad at some d with v_3(d) > j_A), σ, slice, group, full, live, "one full group at a level i of 5 with sizes s". For a divisor d = 3^v·e with 3 ∤ e, v is the *level* of d; "bad at level v" means bad at some d of level v. O(A) = the bad signings of A outside F_0(A); O\*(A) = the signings of O(A) that are bad at some level v ≥ j_A; Z_≥(A) = the signings of A of sum 0 that are bad at some level v ≥ j_A. "κ has the level a" (R866's words): κ is bad at some divisor, and every divisor at which κ is bad has level a. p(k, s) = the number of signings of k elements with sum s (C(k, (k+s)/2), or 0).

**The row.** B is a multiset of twenty-four elements with 3-split (10,8,6): j_0 its split level, **X** (ten elements), **Y** (eight), **Z** (six) its classes modulo 3^(j_0). **E** = the signings of B with σ(X) = σ(Y) = σ(Z) ≠ 0; **S′** = the signings of II(B) outside F_0(B) whose three class sums are not all equal; S_X = those of S′ with σ(Y) = σ(Z), S_Y = those with σ(X) = σ(Z), S_Z = those with σ(X) = σ(Y), D = those with three different sums (so S′ is the disjoint union of the four); **III°** = III(B) \ (F_0(B) ∪ N′(B)). n_XZ = |N′(X ∪ Z)| (sixteen elements), n_YZ = |N′(Y ∪ Z)| (fourteen). "Heavy" and the thirteen heavy lists are N24's words (B is one full group at a level i of 5 whose five sizes are even); for a heavy B the *placement* is the triple of vectors k_X, k_Y, k_Z of the numbers of elements of X, Y, Z in the five classes of B modulo 5^i (k_X + k_Y + k_Z is the list of B in some order).

**The three classes, each alone.** For a multiset X of ten elements: n′ = |N′(X)|; α(v) = the number of signings of X that are bad at level v; for η ∈ O\*(X), μ(η) = the least level v ≥ j_X at which η is bad. For a multiset Y of eight elements: a(κ) = the level of κ ∈ O(Y) (Lemma L8); m_Y the least of these levels; ZB_Y(w) = the number of signings of Y of sum 0 that are bad at some level ≥ w; **w_Y** = ZB_Y(j_Y) (0 if Y has no split level). For a multiset Z of six elements: v_Z = the level of O(Z) if O(Z) ≠ ∅ (Fact K (i)); qb_Z(w) = 8 if O(Z) ≠ ∅ and w ≥ j_Z, and 20 otherwise.

**Given** (by name and place; part 4 says what I read of each).
- From Q3, N1 in the form in which R1066's and R886's "Given" quote them: (F1) in both directions; Lemma T in the form **(P)** (if η is a signing of a multiset K, bad at d = 3^v·e, and y a root of order e, then: for v < j_K (or j_K = ∞) η is bad at e; for v = j_K the three slices of the classes of K at y are equal (0 for an empty class); for v > j_K every class of K modulo 3^(j_K) is bad at d under η); Lemma G ("(G)": if two slices at a root of order e are equal, the signing made of the one part and the negative of the other is bad at e) with (H) (N(A), N′(A) are closed under negating all signs); the two trivial facts (a single element has no bad signing; a bad signing of two elements has opposite signs); (8.2) to (8.8) (N of two elements: opposite signs; N of three elements is empty; N of four, six, eight elements lies in F_0; N of five elements: five equal signs); a bad signing of four elements has sum 0 (β(4)); three elements have at most 2 bad signings (the numbers 2, 2, 6, … of R1066's "Given").
- From R1066 (`round22/r1066/result.final.md`): **Lemma L622** (1) to (4) and **Lemma L10** as they stand (ten elements: the numbers (o\*, a_II, m_X) for each 3-split; α(v) ≤ 252 + n′ for v < j_X; n′ ≤ 2; the clause on (7,3); for (6,2,2) the sets R_30, R_8 with their levels and the numbers 80, 32, 40, 48).
- From R866 (`round20/r866/result.final.md`): **Lemma L8** as it stands (eight elements with O ≠ ∅: |O| ≤ 8; every signing of O has a level ≥ j; at most 24 signings of sum 0 are bad at some level ≥ m; of its list by the 3-split: "(6,2): |O(C)| ≤ 4, all at the level of O of the class of six (which is above j_C)"). **Lemma L6** is not used as such; in its place Fact K and Lemma K6, below.
- From T16 (`seventeen/t16/result.final.md`): **Lemma S8** as it stands, of which I use: for eight elements with the 3-split (6,2): |O| ≤ 4 and M ≤ 40; (4,2,2): M ≤ 24; (5,3): M ≤ 6; (6,1,1): |O| + M ≤ 8; (4,3,1): M = 0; (3,3,2): M ≤ 4; (7,1), (4,4), (5,2,1): O = ∅ (M is its name for my w_Y: the number of signings of sum 0 that are bad at some d with 3^(j) | d).
- From R1064 (`round20/r1064/result.final.md`): **Fact K (i), (iii)**; from T18 (`round19/t18/result.final.md`): **Lemma K6** (|O| ≤ 2; |Z_≥| ≤ 8 whenever O ≠ ∅). (These give the three facts (K1), (K2), (K3) on a class of six that stand at the head of R1066's proof of its Lemma F; I repeat them in the proof of Lemma F86.)
- From R886 (`round22/r886/result.final.md`): **Statement U16 (i), (ii)** (sixteen elements: |N′(A)| ≤ 96 unless A is large; if A is large at level i, N_5(A) is the set of the signings with five equal class sums ±2 and at most 8 signings of N′(A) are not in N_5(A)). U16 (i) is given T16's Remark N16′ (or, by the note under R1066's Theorem R1066⁺ (i), T17's Lemma C16).
- From T14 (`fifteen/t14/result.final.md`): **Lemma N14** as it stands (N′ = N_5 ∪ N_7c ∪ N_7x ∪ N_11; N_5 = {bad at 5^(i_1)} \ F_0 has more than 20 signings only for one full group (4,4,2,2,2) or (6,2,2,2,2) at the first live level i_1; N_7c lies in the two signings with fourteen equal signs; if N_5 ≠ ∅ then N_7x = ∅ and N_11 = ∅; |N′| ≤ 34) and **Remark N14′** (|N′| ≤ 22 if N_5 = ∅).
- From N24 (`round-n24/n24/result.final.md`): **Lemma N24 (b)**: the thirteen numbers 30928, 30784, 29800, 29056, 28936, 28552, 28216, 27616, 26984, 27256, 27144, 27096, 26696 for (6,6,4,4,4), (8,4,4,4,4), (10,4,4,4,2), (6,6,6,4,2), (8,6,4,4,2), (12,4,4,2,2), (10,6,4,2,2), (14,4,2,2,2), (16,2,2,2,2), (8,6,6,2,2), (8,8,4,2,2), (12,6,2,2,2), (10,8,2,2,2). From H24 (`round24b/h24/result.final.md`): **Statement 6** (a multiset of twenty-four elements that is not heavy has |N′| ≤ 17440).
- **Nothing of round24d** (no numbered hypothesis), nothing of the trees bound of section 43, and nothing of the planner's map but its leads.

**1. Statement C86 (the cover; T22's Rules (R0) and (R4) for this row).** *Given: Lemma T in the form (P); (G); (F1) with p = 3, x = 1.* For B with 3-split (10,8,6): Bad(B) \ F_0 ⊂ E ∪ S′ ∪ III° ∪ N′(B); E ⊂ II and **|E| = 2·(210·56·15 + 120·28·6 + 45·8·1) = 393840**; for ε ∈ S′ and two classes K_a, K_b with σ(K_a) ≠ σ(K_b): (ε|K_a, −ε|K_b) ∈ N′(K_a ∪ K_b); for ε ∈ III(B), bad at d with 3^(j_0+1) | d, every part ε|X, ε|Y, ε|Z is a bad signing of its class, bad at d. (Nothing here is mine: it is R886's Statement C, that is the proof of T20's Rules (R0) and (R4), read for three classes of ten, eight and six elements; the proof does not use the number of elements. The set III° in the place of III \ F_0 is R1066's.)

**2. Fact W8 (eight elements: the signings of sum 0 that are bad at or above the split level; in substance T16's Lemma S8, found after I had proved it: part 5).** *Given: (P); (G); the two trivial facts; (8.2) to (8.6); β(4); "three elements have at most 2 bad signings".* Let Y be a multiset of eight elements with a split level j_Y. Then w_Y, the number of signings of Y of sum 0 that are bad at some d with v_3(d) ≥ j_Y, is **at most 40**; by the 3-split of Y: (6,2): 40; (4,4): 36; (6,1,1): 30; (4,2,2): 24; (5,3): 20; (3,3,2): 8; (7,1), (5,2,1), (4,3,1): 0. And a multiset with 3-split (4,4) has O(Y) = ∅. (40, 36 and 24 are attained; for (5,3), (3,3,2), (6,1,1) the largest numbers met are 6, 4, 0, the numbers of T16's Lemma S8, which is sharper there: part 3. What this fact adds to Lemma S8 are the numbers for (4,4), (7,1), (5,2,1), where S8 says only that O = ∅.)

**3. Lemma F86 (the frame for a class of ten, a class of eight and a class of six).** *Given: (P); Fact K (i), (iii); Lemma K6 (|O| ≤ 2; |Z_≥| ≤ 8 if O ≠ ∅); Lemma L8 (every signing of O(Y) has a level).* Let X (ten elements), Y (eight), Z (six) be multisets on one odd modulus, and 𝒯 the set of the triples (η, κ, λ) of signings of X, Y, Z for which there is a divisor d = 3^v·e, v ≥ 1, 3 ∤ e, such that all three are bad at d and not all three are bad at e (a *witness*), and which are not all three of sum 0. Let 𝒯_A = the triples of 𝒯 with κ ∈ O(Y); 𝒯_B = those with σ(κ) = 0 and λ ∈ O(Z); 𝒯_C = those with σ(κ) = σ(λ) = 0. Then 𝒯 = 𝒯_A ∪ 𝒯_B ∪ 𝒯_C (disjoint) and
- |𝒯_A| ≤ Σ over κ ∈ O(Y) of α(a(κ))·(qb_Z(a(κ)) + 2·[O(Z) ≠ ∅ and a(κ) = v_Z]);
- |𝒯_B| ≤ 2·α(v_Z)·ZB_Y(v_Z), and 𝒯_B = ∅ if O(Z) = ∅;
- |𝒯_C| ≤ Σ over η ∈ O\*(X) of ZB_Y(μ(η))·qb_Z(μ(η)) + n′·(8·ZB_Y(v_Z)·[O(Z) ≠ ∅ and v_Z < j_X] + 20·w_Y·[j_Y < j_X]).

(The frame is R1066's Lemma F with a class of eight in the place of one class of six. What changes: a class of eight can have signings of O on two levels (Lemma L8: only for (3,3,2)), so 𝒯_A is a sum over the signings of O(Y); and a signing of eight elements of sum 0 that is bad at 3^v·e and not at e is not pinned to one level, as it is for six elements by Fact K (iii), so the last term has w_Y, the number of Fact W8.)

**4. Lemma III1086 (a class of ten, a class of eight, a class of six: 60176 if N′(X) = ∅, attained; 61472 always).** *Given: Lemma F86; Lemmas L10 and L622; Lemma L8 with its clause on (6,2); T16's Lemma S8 (the numbers M); Fact W8 for a class of eight without O; Lemma K6.* In Lemma F86: **|𝒯| ≤ 60176 = 30·70·20 + 8·80·20 + 8·24·20 + 2·32·24 if N′(X) = ∅**, and **|𝒯| ≤ 61472 = 60176 + 1296 for every X, Y, Z**. 60176 is attained (X = [0, 0, 9, 9, 18, 18, 1, 1, 2, 2], Y = [0, 0, 0, 0, 3, 3, 6, 6], Z = [0, 0, 27, 27, 54, 54] on Z_81: the order of levels j_X < a_Y < v_6 < v_Z; it is the number of the tree of classes of the planner's map). |𝒯| > 60176 can hold only if N′(X) ≠ ∅ and one of the levels of O(Y), of O(Z), or the split level of Y, is below j_X; **it occurs: |𝒯| = 60416 = 8·254·20 + 2·32·24 + 30·24·20 + 8·24·20** for X with 3-split (6,2,2) and five pairs in the five classes of 5 (so that ten equal signs are bad at 5), Y = (4,2,2) and Z = (2,2,2) each in one class of 5, in the order a_Y < j_X < v_6 < v_Z (and in the order a_Y < j_X < v_Z < v_6: the ten choices of the four levels among 1, …, 5 with these two orders), **and a multiset of the row on Z_3645, one full group (16,2,2,2,2) at 5, has |III°| = 60416** (40320, 320, 14400, 3840, 1536 signings first bad at 9, 45, 27, 243, 729; its III \ F_0 has 61376). So the tree's number is not a bound for III° in this row, and the largest value of III° lies between 60416 and 61472 (part 3 (2); I met nothing above 60416, in the family that has it and in a random search of a wider family, which did not find the 60416 itself). By the 3-split of X and the kind of Y the evaluation of the frame gives the numbers of the list in part 3 (`iiibound86.py`, which goes through all orders of the levels and asserts 60176 and 61472). So **a multiset with 3-split (10,8,6) has |III°| ≤ 61472, and |III°| ≤ 60176 if N′(X) = ∅.** (T20's Lemma P108 with the trivial rest has 112368 for III \ F_0, as the map says.)

**5. Lemma S1086 (the set S′ in the row (10,8,6)).** *Given: Statement C86; (H); Statement U16 (i), (ii); Lemma N14 with Remark N14′; (F1) in both directions with p = 5, x = 1.*
- (a) *Every B of the row.* |S_X| ≤ Σ over η′ ∈ N′(X ∪ Z) of p(8, σ(η′|Z)) ≤ 70·n_XZ; |S_Y| ≤ Σ over η″ ∈ N′(Y ∪ Z) of p(10, σ(η″|Z)) ≤ 252·n_YZ; |S_Z ∪ D| ≤ the number of pairs (η′, η″) ∈ N′(X ∪ Z) × N′(Y ∪ Z) with one common part on Z ≤ n_XZ·n_YZ/2. So |S′| ≤ 70·136 + 252·34 + 136·17 = **20400** (the number of the Rules; this clause is the Rules' (R4), in the three pieces that (c) sharpens).
- (b) *The two unions inside a heavy B* (one full group at level i of 5). If X ∪ Z does not lie in one class of B modulo 5^i: either the five entries of k_X + k_Z are positive and even, and then X ∪ Z is large at level i (N_5(X ∪ Z) is the set of the signings with five equal class sums ±2 at level i; at most 8 signings of N′(X ∪ Z) are outside it); or **n_XZ ≤ 96**. If Y ∪ Z does not lie in one class of B modulo 5^i: either the five entries of k_Y + k_Z are positive and even, and then Y ∪ Z is one full group (4,4,2,2,2) or (6,2,2,2,2) at level i (N_5(Y ∪ Z) is the set of the 32 or 30 signings with five equal class sums ±2; every other signing of N′(Y ∪ Z) has fourteen equal signs); or **n_YZ ≤ 22**. (X ∪ Z can lie in one class only under (16,2,2,2,2), Y ∪ Z only under (14,4,2,2,2) and (16,2,2,2,2).)
- (c) *The bound by the placement.* For a heavy B: |S_X| ≤ SX, |S_Y| ≤ SY, |S_Z ∪ D| ≤ SZ, where
  - SX = Σ_(u = ±1) Σ over (z_c) of ∏_c p(k_Z(c), z_c)·p(k_X(c), z_c + 2u) · p(8, Σ_c z_c) + 8·70 if X ∪ Z is large at level i; 136·70 if X ∪ Z lies in one class; 96·70 otherwise;
  - SY = Σ_(u = ±1) Σ over (z_c) of ∏_c p(k_Z(c), z_c)·p(k_Y(c), z_c + 2u) · p(10, Σ_c z_c) + 2·45 if Y ∪ Z is one full group at level i; 34·252 if Y ∪ Z lies in one class; 22·252 otherwise;
  - SZ = ν_XZ·ν_YZ/2 with ν_XZ = |N_5(X ∪ Z)| + 8, 136, 96 and ν_YZ = |N_5(Y ∪ Z)| + 2, 34, 22 in the three cases of each union; and, if both unions are full groups at level i, the smaller of this and P55 + 8·17 + 2·68, where P55 = Σ_(u, u′ = ±1) ∏_c Σ_z p(k_Z(c), z)·p(k_X(c), z + 2u)·p(k_Y(c), z + 2u′).
- (d) *By the list* (`sprime86.py`: all 182141 placements of the thirteen lists; the number of placements is the program's): the largest SX + SY + SZ is **14232** for (6,6,4,4,4) and (8,4,4,4,4); **14646** for (10,4,4,4,2), (6,6,6,4,2), (8,6,4,4,2), (12,4,4,2,2), (10,6,4,2,2), (8,6,6,2,2), (8,8,4,2,2), (12,6,2,2,2), (10,8,2,2,2); **18024** for (14,4,2,2,2) (Y ∪ Z the class of fourteen); **18086** for (16,2,2,2,2) (X ∪ Z the class of sixteen). So a heavy B has |S′| ≤ 18086, and |S′| ≤ 14646 unless B has a class of fourteen or sixteen elements at its level of 5.

(The largest |S′| that I met is 6720, under (14,4,2,2,2) with Y ∪ Z the class of fourteen, where (c) allows 18024; there S′ = S_X and (c) has SX = 7280 = 6720 + 8·70. The three pieces are bounds from above only; the sums of SY are attained up to the 2·45: part 3.)

**6. Theorem R1086 (the row (10,8,6) is closed).** *Given: Statement C86; Lemma III1086; Lemma S1086; N24's Lemma N24 (b); H24's Statement 6.* For every multiset B of twenty-four elements on an odd modulus with 3-split (10,8,6): Bad(B) \ F_0 ⊂ E ∪ S′ ∪ III° ∪ N′(B), |E| = 393840, and
- (i) **B has at most 393840 + 61472 + 18024 + 27616 = 500952 bad signings outside F_0 (3205108 in all): 1002 fewer than 501954 (3206110).**
- (ii) By the structure at 5: at most 393840 + 61472 + 14232 + 30928 = **500472** under (6,6,4,4,4); 500328 under (8,4,4,4,4); 499758, 499014, 498894, 498510, 498174 under (10,4,4,4,2), (6,6,6,4,2), (8,6,4,4,2), (12,4,4,2,2), (10,6,4,2,2); **500952** under (14,4,2,2,2); 500382 under (16,2,2,2,2); 497214, 497102, 497054, 496654 under (8,6,6,2,2), (8,8,4,2,2), (12,6,2,2,2), (10,8,2,2,2); and at most 393840 + 61472 + 20400 + 17440 = **493152** if B is not heavy.
- (iii) If the class of ten has no signing in N′ (N′(X) = ∅): at most 393840 + 60176 + 18024 + 27616 = **499656**, and each number of (ii) is 1296 smaller.

**7. Remark V (on fewer "Given"; each variant is proved as the theorem is).** *Given: what the theorem is given, with the change named; the numbers are those of `sprime86.py` with a second and a third argument (part 3 (3)).* (V1) *Without T16's Remark N16′ and without T17's Lemma C16* (Lemma N16 (e)'s 118 in the place of the 96 of Statement U16 (i)): the row has at most **501906**: still closed, with 48 to spare. (V2) *Without T14's Remark N14′* (Lemma N14's 30 in the place of 22): **this argument does not close the row**: under (6,6,4,4,4) and (8,4,4,4,4) the sum goes up to 393840 + 61472 + (7280 + 7560 + 1920) + 30928 = 503000, 1046 too many (every other list stays closed); if the class of ten has no signing in N′ (60176 for 61472) the row is closed without the remark, at 501704, with 250 to spare. (V3) *Without both:* 503830, with (6,6,4,4,4), (8,4,4,4,4), (10,4,4,4,2), (6,6,6,4,2) above 501954; with N′(X) = ∅: 502534, the first two lists above. (V4) *With the Rules alone for S′* (20400) the row is not closed: 393840 + 61472 + 20400 + 30928 = 506640 under (6,6,4,4,4), and 505344 with 60176 for 61472; *with Lemma S1086 and the earlier number for III* (112368 for III \ F_0) it is not closed either. So both lemmas are needed, and **the theorem leans on T14's Remark N14′** (the 22; by R886's "Given" it is the argument of T14's first referee, written out by T14's author, and read line by line by the second referee of R886).

**8. Remark B (from below; the second level of 5, single elements, the second level of 7, and 11: counts, no theorems).** *Given: the counts of part 3 (0); nothing here is a theorem.* The coordinator's twelve pairs on Z_8505 = Z_(3^5·5·7), at [20, 1460, 1701, 1704, 2997, 3430, 3890, 4293, 4915, 6815, 7296, 8020] (each element twice; first split (10,8,6); one full group (14,4,2,2,2) at 5 with Y ∪ Z the class of fourteen and X the four other classes; (4,4,4,4,4,2,2) at 7), have 3190964 bad signings = 2704156 + 393840 (E) + 6720 (S′ = S_X) + 60176 (III°) + 26072 (N′), the four pieces outside F_0 pairwise disjoint; III° has 42000, 12800, 3840, 1536 signings first bad at 9, 27, 81, 243: the four products of Lemma III1086. **With a second level of 5** (the class of fourteen one full group (4,4,2,2,2) modulo 25; pairs; Z_42525): **3192500**, that is 1536 more, all of them in N′ (27608) and first bad at 25; each of the 105 ways to put the seven pairs of the class of fourteen into subclasses of sizes (4,4,2,2,2) has 3192500, each of the 35 ways with sizes (6,2,2,2,2) has 3192404. **With 11 as well** (Z_467775; the twelve pairs in eleven classes): **3192508 = 2704156 + 393840 + 6720 + 60176 + 27616**, and 27616 is the largest value of N′ for the list (14,4,2,2,2) (N24 (b)). So **the largest number of the row lies between 488352 and 500952 outside F_0 (3192508 and 3205108 in all)**; the multiset is 1544 above the count that the map has for the row and 13602 below 3206110. **Single elements at the second level of 5** (elements with a second digit of 5 of their own; exact totals; walks, which bound nothing): from the best pairs — "walk25 seed 61: 586 multisets counted, start 3192500, largest 3192500 (0 above the start), 330 s"; from twenty-four random digits — "walk25 seed 62: 50 multisets counted, start 3190964, largest 3190964 (0 above the start), 113 s" and "walk25 seed 63: 40 multisets counted, start 3190964, largest 3190964 (0 above the start), 114 s". **The second level of 7** — "pairs49 seed 71: 100 multisets on Z_59535 (half pairs, half single elements at 49), the largest 3190964 (0 above); 236 s" (no class modulo 7 has seven elements, so no group at the level of 49 can be full). I met no multiset of the row above 3192508.

## 2. The proofs

**Proof of Statement C86** (R886's proof of its Statement C, which is T20's proof of (R0) and (R4); it uses of B only that it has three classes at its split level). By (P), a bad signing ε of B that is bad at d = 3^v·e, 3 ∤ e, is bad at e if v < j_0, so it lies in N(B); it lies in II if v = j_0 and in III if v > j_0; N(B) \ F_0 = N′(B). For v = j_0 the three slices of the classes at a root y of order e are equal (P), so by (G), for every two classes, (ε|K_a, −ε|K_b) ∈ N(K_a ∪ K_b) (bad at e); its sum is σ(K_a) − σ(K_b), so it lies in N′(K_a ∪ K_b) if the two sums differ. By (F1) with p = 3 at level j_0 and x = 1 a signing is bad at 3^(j_0) exactly if the three class sums are equal; so E ⊂ II, and |E| = Σ_(s ≠ 0) C(10, (10+s)/2)·C(8, (8+s)/2)·C(6, (6+s)/2) = 2·(210·56·15 + 120·28·6 + 45·8·1) = 2·196920 = 393840 (s = ±2, ±4, ±6). A signing of II \ F_0 outside E has three sums that are not all equal: it is in S′. For v > j_0 every class part is a bad signing of its class, bad at d (P). Last, III \ F_0 ⊂ III° ∪ N′(B) by the definition of III°. ∎

**Proof of Fact W8.** Let κ be a signing of Y of sum 0 that is bad at d = 3^v·e with v ≥ j_Y, y a root of order e; the 3-splits of eight elements with a split level are the four with two classes and the five with three.

*Two classes K_a, K_b.* If v = j_Y the third slice is 0, so by (P) both slices are 0: κ|K_a ∈ N(K_a), κ|K_b ∈ N(K_b). If v > j_Y both parts are bad at d (P). In both cases each part is a bad signing of its class, and σ(κ|K_a) = −σ(κ|K_b). (7,1): a single element has no bad signing: none. (6,2): the pair has opposite signs (2 ways), so the six have sum 0 (20 ways): at most 40. (5,3): for v = j_Y the part on three elements would lie in N of three elements, which is empty; for v > j_Y it is one of the at most 2 bad signings of three elements, and the part on five has a given sum (at most C(5,2) = 10 ways): at most 20. (4,4): each part is in N of four elements (v = j_Y; it lies in F_0) or a bad signing of four elements (v > j_Y; sum 0 by β(4)): at most 6·6 = 36; and the same argument for a signing that is not of sum 0, with (8.8) for v < j_Y, shows that every bad signing of Y has sum 0: O(Y) = ∅.

*Three classes, v > j_Y.* Every class is bad at d (P); a class of one element is not. So (6,1,1), (5,2,1), (4,3,1) have none; (4,2,2): each pair has opposite signs and the four have sum 0 (β(4)): the three class sums are 0; (3,3,2): at most 2·2·2 = 8.

*Three classes, v = j_Y.* The three slices at y are equal (P), so by (G) (κ|K_a, −κ|K_b) ∈ N(K_a ∪ K_b) for every two classes. (4,2,2): the unions have six, six and four elements, N of them lies in F_0, so the three class sums are equal, and they add up to 0: all three are 0. With the case v > j_Y: every κ has the three class sums 0, at most 6·2·2 = 24. (6,1,1): for the two single elements (8.2) gives opposite signs of (κ_u, −κ_u′), so κ_u = κ_u′ = s, and the six have sum −2s: at most 2·C(6,2) = 30. (5,2,1): the pair and the single element make three elements, whose N is empty: none. (4,3,1): the three and the single element make four elements (N lies in F_0): σ(κ|K_3) = κ_u = s; the four and the single element make five (five equal signs, (8.5)): κ|K_4 has four signs −s; the sum is −4s + s + s ≠ 0: none. (3,3,2): each class of three with the pair makes five elements: five equal signs t of (κ|K_3, −κ|P), so both classes of three have the signs t and the pair the signs −t: the sum is 4t ≠ 0: none. ∎

**Proof of Lemma F86.** *Facts on Z* (six elements; R1066's (K1) to (K3), from Fact K and Lemma K6): (K1) a signing of O(Z) is bad only at divisors of level v_Z, and |O(Z)| ≤ 2; (K2) a signing λ of Z of sum 0 that is bad at d = 3^v·e and not bad at e has O(Z) ≠ ∅ and v = v_Z, and lies in Z_≥(Z) (v ≥ j_Z, because for v < j_Z it would be bad at e by (P); then Fact K (iii)); (K3) the signings of Z of sum 0 that are bad at some level ≥ w number at most qb_Z(w): at most 20 always, and if O(Z) ≠ ∅ and w ≥ j_Z they lie in Z_≥(Z), at most 8 (Lemma K6). *Facts on Y* (eight elements): (Y1) every κ ∈ O(Y) is bad only at divisors of level a(κ) (Lemma L8); (Y2) a signing κ of Y of sum 0 that is bad at d = 3^v·e and not bad at e has v ≥ j_Y (for v < j_Y, or without a split level, it would be bad at e by (P)); so it is one of the w_Y signings of sum 0 that are bad at some level ≥ j_Y. A bad signing of Y or of Z lies in O or has sum 0; so the three sets 𝒯_A, 𝒯_B, 𝒯_C are disjoint and their union is 𝒯. Let (η, κ, λ) ∈ 𝒯 with a witness d = 3^v·e.

*𝒯_A.* κ ∈ O(Y), so v = a(κ) (Y1). η is one of the α(a(κ)) signings of X bad at level a(κ); λ is bad at level a(κ): of sum 0 (at most qb_Z(a(κ)) by (K3)) or in O(Z), which needs a(κ) = v_Z (K1) and gives at most 2.

*𝒯_B.* λ ∈ O(Z), so v = v_Z (K1); η is one of α(v_Z); λ one of at most 2; κ has sum 0 and is bad at level v_Z: at most ZB_Y(v_Z).

*𝒯_C.* σ(κ) = σ(λ) = 0, so σ(η) ≠ 0: η ∈ O(X). Fix η and count its partners (κ, λ). *Witnesses of level v ≥ j_X:* then η ∈ O\*(X), v ≥ μ(η), and κ, λ are signings of sum 0 bad at a level ≥ μ(η): at most ZB_Y(μ(η))·qb_Z(μ(η)) pairs in all. *Witnesses of level v < j_X* (or X without a split level): η is bad at e (P) and σ(η) ≠ 0, so η ∈ N′(X) (n′ signings); κ and λ are then not both bad at e. If λ is not: O(Z) ≠ ∅, v = v_Z < j_X and λ ∈ Z_≥(Z) (K2), at most 8; κ is a signing of sum 0 bad at level v_Z: at most ZB_Y(v_Z). If κ is not: j_Y ≤ v < j_X and κ is one of the w_Y signings of (Y2); λ is one of the at most 20 signings of Z of sum 0. ∎

**Proof of Lemma III1086.** *The numbers of the three classes.* X: by Lemma L10, α(v) ≤ 252 + n′ for v < j_X (and for every v if X has no split level, where O\*(X) = ∅); α(j_X) ≤ a_II; α(v) ≤ m_X for v > j_X; |O\*(X)| ≤ o\*; for (7,3): α(v) = 0 for every v ≥ j_X but v = j_3, and every η ∈ O\*(X) has μ(η) = j_3; for (6,2,2), by Lemma L622: O\*(X) ⊂ R_30 ∪ R_8 with μ = j_X on R_30 (at most 30) and μ = v_6 on R_8 (at most 8; R_8 = ∅ if O(X_6) = ∅), α(j_X) ≤ 110, α(v) ≤ 80 for j_X < v < j_6, and for v ≥ j_6: α(v) ≤ 40 if v = v_6, 32 if v ≠ v_6 and O(X_6) ≠ ∅, 48 if O(X_6) = ∅. Z: qb_Z(w) ≤ ζ_Z(w) := 20 for w < v_Z, 8 for w ≥ v_Z (v_Z ≥ j_Z; ζ_Z = 20 throughout if O(Z) = ∅). Y, three kinds: (Y0) O(Y) = ∅: 𝒯_A = ∅, ZB_Y ≤ 70, w_Y ≤ 40 (Fact W8). (Y1) O(Y) ≠ ∅ and the 3-split of Y is not (6,2): |O(Y)| ≤ 8 with levels a(κ) ≥ m_Y ≥ j_Y, ZB_Y(w) ≤ 24 for w ≥ m_Y and ≤ 70 below (Lemma L8), and w_Y ≤ 24 by T16's Lemma S8 (M ≤ 24, 6, 8, 0, 4 for (4,2,2), (5,3), (6,1,1), (4,3,1), (3,3,2); the 3-splits (7,1), (4,4), (5,2,1) have O = ∅; Fact W8 alone gives the 24 for every 3-split but (6,1,1), where it has 30). (Y2) the 3-split (6,2) with O(Y) ≠ ∅: |O(Y)| ≤ 4, all at one level b > j_Y, ZB_Y(w) ≤ 24 for w ≥ b (Lemma L8 has 16), w_Y ≤ 40 (Lemma S8; Fact W8).

*The reduction to one level for O(Y).* With these numbers the three bounds of Lemma F86 are at most a function Φ of the 3-split of X with its levels (j_X; j_6 ≤ v_6 or j_3), of the kind of Y with j_Y, m_Y and the levels a(κ), and of v_Z. In Φ the term of 𝒯_A is Σ_κ c(a(κ)) with c(v) = α(v)·(ζ_Z(v) + 2·[v = v_Z]), which does not depend on Y; every other term depends on Y only through ZB_Y, through w_Y and through the truth of j_Y < j_X, and does not decrease when ZB_Y is raised. Let a\* ≥ m_Y be a level at which c is largest among the levels ≥ m_Y. Putting all signings of O(Y) on a\* does not lower the first term, and replacing m_Y by a\* raises the bound of ZB_Y (to 70 on m_Y ≤ w < a\*) and lowers nothing. So Φ is at most its value with |O(Y)| = 8 (4 for (Y2)) signings on one level a_Y ≥ j_Y (a_Y > j_Y for (Y2)), ZB_Y(w) ≤ 70 for w < a_Y and ≤ 24 for w ≥ a_Y. (This is Steps 1 and 2 of R886's proof of its Lemma III886, for one class.) For a 3-split of X other than (6,2,2) and (7,3), ZB_Y(μ)·ζ_Z(μ) does not increase with μ, so the first term of 𝒯_C is largest with all of O\*(X) at μ = j_X.

*The evaluation.* `iiibound86.py` evaluates Φ in this form for the fourteen 3-splits of X ((10) included), the three kinds of Y and O(Z) empty or not, over all values of the at most six levels j_X, j_6, v_6 (or j_3), j_Y, a_Y, v_Z among seven (so over all their orders, with "no such level" for each), with n′ = 0 and with n′ = 2 (n′ ≤ 2: Lemma L10), and asserts that the largest value is 60176 for n′ = 0 and 61472 for n′ = 2. By hand, the two cases that carry the lemma, both for X with 3-split (6,2,2), O(X_6) ≠ ∅, Y of kind (Y1), O(Z) ≠ ∅:
- *j_X < a_Y < j_6 ≤ v_6 < v_Z (n′ plays no part if j_Y ≥ j_X):* 𝒯_A: 8·80·20 = 12800 (α(a_Y) ≤ 80, ζ_Z = 20); 𝒯_B: 2·32·24 = 1536 (α(v_Z) ≤ 32, ZB_Y(v_Z) ≤ 24); 𝒯_C: R_30 at j_X with 70·20 partners, R_8 at v_6 with 24·20: 42000 + 3840. Together **60176**. (The order j_X < a_Y < v_Z < j_6 ≤ v_6 has the same number: 12800 + 2·80·24 + 42000 + 8·24·8.)
- *a_Y < v_Z < j_X, n′ = 2:* 𝒯_A: 8·254·20 = 40640; 𝒯_B: 2·254·24 = 12192; 𝒯_C: 38·24·8 = 7296, and the terms with n′: 2·8·24 = 384 and 2·20·24 = 960. Together **61472**.

With n′ = 0 the two brackets of Lemma F86 vanish and α has no n′, and the evaluation gives 60176; so |𝒯| > 60176 needs n′ > 0 and a term with n′ that is not 0: α(v) = 252 + n′ at a level v < j_X that carries a signing of O(Y) or O(Z), or one of the two brackets, which need v_Z < j_X or j_Y < j_X.

*Attained.* The triple of the statement has |𝒯| = 60176 by exact count (`t_iii86.py … built`: part 3).

*The row.* Let ε ∈ III° be bad at d = 3^v·e, v > j_0, so v ≥ 1. By Statement C86 its parts η, κ, λ on X, Y, Z are bad at d; they determine ε; they are not all of sum 0, since σ(ε) ≠ 0. If all three were bad at e, ε would be bad at e and, its sum not being 0, ε ∈ N′(B). So the triple lies in 𝒯: |III°| ≤ |𝒯|. ∎

**Proof of Lemma S1086.** *(a)* By Statement C86, for ε ∈ S′ and two classes with different sums, (ε|K_a, −ε|K_b) ∈ N′(K_a ∪ K_b). Let ε ∈ S_X: σ(Y) = σ(Z) ≠ σ(X); η′ = (ε|X, −ε|Z) ∈ N′(X ∪ Z) fixes ε on X ∪ Z, and ε|Y has the sum σ(ε|Z) = −σ(η′|Z): p(8, σ(η′|Z)) ≤ 70 signings. Let ε ∈ S_Y: σ(X) = σ(Z) ≠ σ(Y); η″ = (ε|Y, −ε|Z) ∈ N′(Y ∪ Z) fixes ε on Y ∪ Z, and ε|X has the sum σ(ε|Z): p(10, σ(η″|Z)) ≤ 252 signings. Let ε ∈ S_Z ∪ D: σ(Z) differs from both other sums; η′ ∈ N′(X ∪ Z) and η″ ∈ N′(Y ∪ Z) have the common part −ε|Z on Z and determine ε. N′(Y ∪ Z) is closed under negation (H), so at most half of it has a given part on Z: at most n_XZ·n_YZ/2 pairs. n_XZ ≤ 136 (Statement U16: at most 128 + 8 if large, 96 if not), n_YZ ≤ 34 (Lemma N14).

*(b)* Let B be one full group at level i of 5 and A ⊂ B a sub-multiset that does not lie in one class modulo 5^i. Suppose A is one full group at some level i_A of 5 (A lies in one class modulo 5^(i_A − 1) and has five classes modulo 5^(i_A)). A meets two classes modulo 5^i, so i_A − 1 < i; A ⊂ B lies in one class modulo 5^(i−1), hence modulo 5^k for every k ≤ i − 1, so i_A > i − 1. So i_A = i: A meets the five classes of B, and its sizes are the entries of its vector. *A = X ∪ Z:* "large" is "one full group (4,4,4,2,2), (6,4,2,2,2) or (8,2,2,2,2) at a level of 5"; these are the three ways to write 16 as five positive even numbers; so X ∪ Z is large exactly if the five entries of k_X + k_Z are positive and even, and then at level i, with N_5 and the 8 as Statement U16 (ii) says; if it is not large, n_XZ ≤ 96 (Statement U16 (i)). *A = Y ∪ Z:* by Lemma N14, |N_5(A)| > 20 only if the structure of the first live level i_1 of A is one full group (4,4,2,2,2) or (6,2,2,2,2), which then is all of A (fourteen elements); these are the two ways to write 14 as five positive even numbers; so this holds exactly if the five entries of k_Y + k_Z are positive and even, and then at level i, which is the first live level of A (for k < i, A lies in one class modulo 5^k). In that case, by (F1) with x = 1 in both directions, N_5(A) is the set of the signings with five equal class sums other than 0, which are ±2 because of a class of two (32 = 2·4·4 or 30 = 2·15 signings), and N′(A) = N_5(A) ∪ N_7c(A) (N_7x = N_11 = ∅ since N_5 ≠ ∅), with N_7c in the two signings with fourteen equal signs. Otherwise |N_5(A)| ≤ 20, and n_YZ ≤ 20 + 2 if N_5(A) ≠ ∅ (N′ = N_5 ∪ N_7c), n_YZ ≤ 22 if N_5(A) = ∅ (Remark N14′). The parenthesis: a class of B that holds X ∪ Z has at least sixteen elements, one that holds Y ∪ Z at least fourteen.

*(c)* *SX.* By (a), |S_X| ≤ Σ over η′ ∈ N′(X ∪ Z) of p(8, σ(η′|Z)). If X ∪ Z is large at level i: a signing η′ = (ε|X, −ε|Z) of N_5(X ∪ Z) has, for u = 1 or −1, σ_c(ε|X) − σ_c(ε|Z) = 2u in every class c; with z_c = σ_c(ε|Z) there are ∏_c p(k_Z(c), z_c)·p(k_X(c), z_c + 2u) of them for each u and each vector (z_c), and each has σ(η′|Z) = −Σ z_c and p(8, ·) is even in its second argument: this is the double sum. The at most 8 other signings of N′(X ∪ Z) give at most 70 each. If X ∪ Z lies in one class: 136·70 by (a). Otherwise n_XZ ≤ 96 by (b). *SY.* The same with Y for X and p(10, ·): the double sum for N_5(Y ∪ Z); a signing η″ = (ε|Y, −ε|Z) with fourteen equal signs t has ε|Z = −t on all six elements, σ(η″|Z) = ±6, and p(10, 6) = 45: at most 2·45. If Y ∪ Z lies in one class: 34·252; otherwise 22·252 by (b). *SZ.* By (a), |S_Z ∪ D| ≤ ν_XZ·ν_YZ/2 with the bounds ν of n_XZ, n_YZ in each case (|N_5| + 8 ≤ 136; |N_5| + 2 ≤ 34). If both unions are full groups at level i: the pairs (η′, η″) with one part on Z and both in N_5 are the signings ε with σ_c(X) − σ_c(Z) = 2u and σ_c(Y) − σ_c(Z) = 2u′ in every class c, for some u, u′: P55 of them; the pairs with η′ ∉ N_5(X ∪ Z): at most 8 signings η′, each with at most n_YZ/2 ≤ 17 signings η″ of the same part on Z; the pairs with η″ ∉ N_5(Y ∪ Z): at most 2 signings η″, each with at most n_XZ/2 ≤ 68 signings η′.

*(d)* `sprime86.py` forms SX, SY, SZ for every placement of every heavy list (all vectors k_Z of sum 6 and k_Y of sum 8 below the list, k_X the rest) and prints the largest sum for each list; it asserts that a union whose vector has five positive even entries is one of the lists named, with |N_5| = 128, 120, 112 or 32, 30. ∎

**Proof of Theorem R1086.** Statement C86 gives the cover and |E|. Lemma III1086 gives |III°| ≤ 61472 (60176 if N′(X) = ∅). If B is heavy with the list s: |S′| = |S_X| + |S_Y| + |S_Z ∪ D| ≤ SX + SY + SZ, at most the number of Lemma S1086 (d) for s, and |N′(B)| is at most the number of Lemma N24 (b) for s; the sums are those of (ii) (asserted by `sprime86.py` for each list, and again by `chk86.py`); the largest is 393840 + 61472 + 18024 + 27616 = 500952, for (14,4,2,2,2). If B is not heavy: |S′| ≤ 20400 (Lemma S1086 (a)) and |N′(B)| ≤ 17440 (H24's Statement 6): 493152. 501954 − 500952 = 1002; 2704156 + 500952 = 3205108. (iii): 61472 − 60176 = 1296. ∎

## 3. The tests

All programs and outputs are in my folder; every run went through the wrapper (2 GB, one thread), one process at a time, none longer than fifteen minutes. The sets of bad signings by divisor are those of `exactn.py` (integer forms; the counter of the reader of section 37, not mine), called through `lib86.py`; the totals of (0) are by `twenty-four/exactmulti.py` (the coordinator's; it uses the same forms). **Every count in this part is a line of an output, copied by a script (`mkp3.sh`); lines are cut at 330 signs (at 470 for the lines of `t_s86.py`).** Random and built families probe a bound from below; only `sprime86.py`, `iiibound86.py` and `over86.py family` take every member of a family. No program of mine uses floating point but `second86.py`, a second method for the totals of four multisets.

**(0) The counting asked for first: the row's best structure with a second level of 5, with single elements, with a second level of 7 and with 11.** The pieces (`pieces86.py`, which ASSERTS for each multiset: E lies in II; a signing bad at a level below j_0 is bad at a divisor prime to 3; E ∪ S′ ∪ III° ∪ N′ is all of Bad \ F_0; |E| = 393840; the numbers of Lemma III1086, of Lemma S1086 (c) for the placement, of N24 (b) for the list, and the 500952 of the theorem; `Np` is N′, `Sp` is S′, `III` is III \ F_0, `IIIo` is III°, `union` the bad signings outside F_0). In this order: the coordinator's twelve pairs on Z_8505; the same with the class of fourteen one full group (4,4,2,2,2) modulo 25 (Z_42525); that with 11 (Z_467775):
```
the coordinator's twelve pairs: Z_8505 [20, 20, 1460, 1460, 1701, 1701, 1704, 1704, 2997, 2997, 3430, 3430, 3890, 3890, 4293, 4293, 4915, 4915, 6815, 6815, 7296, 7296, 8020, 8020]
  bad 3190964, F0 2704156, Np 26072, E 393840, Sp 6720 (SX 6720, SY 0, SZ 0, D 0), III 60176, IIIo 60176, union 486808; N'(X) has 0
  overlaps: Sp&Np 0, Sp&IIIo 0, E&Np 0, E&IIIo 0
  heavy: list (14, 4, 2, 2, 2) at 5, k_X (0, 4, 2, 2, 2) k_Y (8, 0, 0, 0, 0) k_Z (6, 0, 0, 0, 0) (X u Z full, Y u Z inclass); Lemma S1086: SX <= 7280, SY <= 8568, SZ + D <= 2176
  first bad at the divisor: 1: 2704156, 3: 393840, 5: 24024, 7: 2048, 9: 42000, 15: 6720, 27: 12800, 81: 3840, 243: 1536; 6 s; every assertion held
the pairs with the class of fourteen (4,4,2,2,2) at 25: Z_42525 [1701, 1701, 1704, 1704, 3430, 3430, 6815, 6815, 8020, 8020, 8525, 8525, 11502, 11502, 15801, 15801, 21303, 21303, 26975, 26975, 29405, 29405, 38935, 38935]
  bad 3192500, F0 2704156, Np 27608, E 393840, Sp 6720 (SX 6720, SY 0, SZ 0, D 0), III 60176, IIIo 60176, union 488344; N'(X) has 0
  overlaps: Sp&Np 0, Sp&IIIo 0, E&Np 0, E&IIIo 0
  heavy: list (14, 4, 2, 2, 2) at 5, k_X (0, 4, 2, 2, 2) k_Y (8, 0, 0, 0, 0) k_Z (6, 0, 0, 0, 0) (X u Z full, Y u Z inclass); Lemma S1086: SX <= 7280, SY <= 8568, SZ + D <= 2176
  first bad at the divisor: 1: 2704156, 3: 393840, 5: 24024, 7: 2048, 9: 42000, 15: 6720, 25: 1536, 27: 12800, 81: 3840, 243: 1536; 10 s; every assertion held
the same with 11 (one class of four, ten of two): Z_467775 [21303, 21303, 96552, 96552, 176915, 176915, 199505, 199505, 282125, 282125, 299376, 299376, 306200, 306200, 336610, 336610, 343630, 343630, 390745, 390745, 426954, 426954, 441051, 441051]
  bad 3192508, F0 2704156, Np 27616, E 393840, Sp 6720 (SX 6720, SY 0, SZ 0, D 0), III 60176, IIIo 60176, union 488352; N'(X) has 0
  overlaps: Sp&Np 0, Sp&IIIo 0, E&Np 0, E&IIIo 0
  heavy: list (14, 4, 2, 2, 2) at 5, k_X (0, 4, 2, 2, 2) k_Y (8, 0, 0, 0, 0) k_Z (6, 0, 0, 0, 0) (X u Z full, Y u Z inclass); Lemma S1086: SX <= 7280, SY <= 8568, SZ + D <= 2176
  first bad at the divisor: 1: 2704156, 3: 393840, 5: 24024, 7: 2048, 9: 42000, 11: 8, 15: 6720, 25: 1536, 27: 12800, 81: 3840, 243: 1536; 17 s; every assertion held
```
A second method for these three multisets and for the multiset of (2) (`second86.py`: for every divisor the sums of the signs at each residue times a primitive root, in complex floating point, zero below 1e-8; it shares no code with `exactn.py`; NOT exact arithmetic; it ASSERTS that its total and its numbers first bad at each divisor are those of the output of `pieces86.py`):
```
Z_8505: 3190964 bad signings (floating point); first bad at the divisor: 1: 2704156, 3: 393840, 5: 24024, 7: 2048, 9: 42000, 15: 6720, 27: 12800, 81: 3840, 243: 1536
  the same total and the same numbers by divisor as in pieces86-base.out (asserted)
Z_42525: 3192500 bad signings (floating point); first bad at the divisor: 1: 2704156, 3: 393840, 5: 24024, 7: 2048, 9: 42000, 15: 6720, 25: 1536, 27: 12800, 81: 3840, 243: 1536
  the same total and the same numbers by divisor as in pieces86-best25.out (asserted)
Z_467775: 3192508 bad signings (floating point); first bad at the divisor: 1: 2704156, 3: 393840, 5: 24024, 7: 2048, 9: 42000, 11: 8, 15: 6720, 25: 1536, 27: 12800, 81: 3840, 243: 1536
  the same total and the same numbers by divisor as in pieces86-best11.out (asserted)
Z_3645: 3184988 bad signings (floating point); first bad at the divisor: 1: 2704156, 3: 393840, 5: 22880, 9: 40320, 15: 3696, 27: 14400, 45: 320, 243: 3840, 729: 1536
  the same total and the same numbers by divisor as in pieces86-over.out (asserted)
```
All ways to put the seven pairs of the class of fourteen into five subclasses modulo 25 with sizes (4,4,2,2,2) or (6,2,2,2,2) (`lift86.py pairs25`, totals by `exactmulti.py`):
```
the pairs on Z_8505: 3190964 bad signings
  (2, 2, 1, 1, 1) digits (0, 0, 1, 1, 2, 3, 4): 3192500
partitions of the seven pairs counted: 140; the totals met: [3192500, 3192404]
  numbers of pairs in the five subclasses (2, 2, 1, 1, 1): 105 ways, their totals: [3192500]
  numbers of pairs in the five subclasses (3, 1, 1, 1, 1): 35 ways, their totals: [3192404]
best: 3192500 (1536 above the pairs on Z_8505) with the digits (0, 0, 1, 1, 2, 3, 4) of the pairs [20, 1460, 3430, 3890, 4915, 6815, 8020]; 20 s
```
With 11: the twelve pairs in eleven classes, each choice of the pair that shares a class (`lift86.py eleven`; the first and the last three lines):
```
  the pair 1701 with the pair 1704 in one class of 11: 3192508
  the pair 38935 with the pair 1701 in one class of 11: 3192508
eleven: the largest 3192508 on Z_467775; 4 s
```
Single elements at the second level of 5 (`lift86.py walk25`: each step gives one or two of the twenty-four elements a new second digit of 5 and keeps the multiset if its exact total is not smaller; the first walk starts at the best pairs, the two others at twenty-four random digits; a walk probes, it bounds nothing):
```
start 3192500
walk25 seed 61: 586 multisets counted, start 3192500, largest 3192500 (0 above the start), 330 s
single elements in the largest: 0 residues with one element
start 3190964
walk25 seed 62: 50 multisets counted, start 3190964, largest 3190964 (0 above the start), 113 s
single elements in the largest: 18 residues with one element
start 3190964
walk25 seed 63: 40 multisets counted, start 3190964, largest 3190964 (0 above the start), 114 s
single elements in the largest: 20 residues with one element
```
The second level of 7 (`lift86.py pairs49`: second digits of 7 at random, half of the multisets as pairs, half with every element its own digit; the structure (4,4,4,4,4,2,2) at 7 has no class of seven elements, so no group at the level of 49 can be full):
```
all second digits of 7 equal: 3190964
pairs49 seed 71: 100 multisets on Z_59535 (half pairs, half single elements at 49), the largest 3190964 (0 above); 236 s
```

**(1) The evaluation of the frame (Lemma III1086).** `iiibound86.py 0` and `iiibound86.py 2`: for each 3-split of X and each kind of Y the largest value over all orders of the levels (the first six lines of each list), then the largest values with their terms (in the lines "value": the total, the 3-split of X, the kind of Y, j_X, j_6, v_6, whether O(X_6) ≠ ∅, j_Y, a_Y, v_Z; then the terms 𝒯_A, 𝒯_B, the first term of 𝒯_C, and the two terms with n′; 8 stands for "no such level"):
```
n' = 0, levels 1..7, 83448 configurations
('(6,2,2)', 'Y1') 60176 {'jX': 1, 'j6': 3, 'v6': 3, 'o6': 1, 'jY': 1, 'mY': 2, 'aY': 2, 'vZ': 4, 'TA': 12800, 'TB': 1536, 'TC': 45840, 't2': 0, 't3': 0}
('(4,4,2)', 'Y1') 59776 {'jX': 1, 'j6': 8, 'v6': 8, 'o6': 0, 'jY': 1, 'mY': 2, 'aY': 2, 'vZ': 3, 'TA': 11520, 'TB': 3456, 'TC': 44800, 't2': 0, 't3': 0}
('(7,3)', 'Y1') 59328 {'jX': 3, 'j6': 4, 'v6': 8, 'o6': 0, 'jY': 1, 'mY': 1, 'aY': 1, 'vZ': 2, 'TA': 40320, 'TB': 12096, 'TC': 6912, 't2': 0, 't3': 0}
('(4,3,3)', 'Y1') 59328 {'jX': 3, 'j6': 8, 'v6': 8, 'o6': 0, 'jY': 1, 'mY': 1, 'aY': 1, 'vZ': 2, 'TA': 40320, 'TB': 12096, 'TC': 6912, 't2': 0, 't3': 0}
('(5,5)', 'Y1') 58752 {'jX': 2, 'j6': 8, 'v6': 8, 'o6': 0, 'jY': 1, 'mY': 1, 'aY': 1, 'vZ': 3, 'TA': 40320, 'TB': 3072, 'TC': 15360, 't2': 0, 't3': 0}
('(6,2,2)', 'Y2') 58704 {'jX': 1, 'j6': 2, 'v6': 2, 'o6': 1, 'jY': 1, 'mY': 4, 'aY': 4, 'vZ': 3, 'TA': 1024, 'TB': 4480, 'TC': 53200, 't2': 0, 't3': 0}
value (60176, '(6,2,2)', 'Y1', 4, 7, 7, 1, 5, 5, 6, 12800, 3840, 43536, 0, 0)
value (60096, '(6,2,2)', 'Y1', 5, 7, 7, 1, 4, 4, 6, 40320, 3840, 15936, 0, 0)
value (59856, '(6,2,2)', 'Y1', 4, 7, 7, 1, 6, 6, 5, 5120, 11200, 43536, 0, 0)
value (59776, '(4,4,2)', 'Y1', 5, 8, 8, 0, 6, 6, 7, 11520, 3456, 44800, 0, 0)
largest value of the frame: 60176
ASSERTED: with n' = 0 the largest value is 60176
```
```
n' = 2, levels 1..7, 83448 configurations
('(6,2,2)', 'Y1') 61472 {'jX': 3, 'j6': 4, 'v6': 4, 'o6': 1, 'jY': 1, 'mY': 1, 'aY': 1, 'vZ': 2, 'TA': 40640, 'TB': 12192, 'TC': 7296, 't2': 384, 't3': 960}
('(7,3)', 'Y1') 61088 {'jX': 3, 'j6': 4, 'v6': 8, 'o6': 0, 'jY': 1, 'mY': 1, 'aY': 1, 'vZ': 2, 'TA': 40640, 'TB': 12192, 'TC': 6912, 't2': 384, 't3': 960}
('(4,3,3)', 'Y1') 61088 {'jX': 3, 'j6': 8, 'v6': 8, 'o6': 0, 'jY': 1, 'mY': 1, 'aY': 1, 'vZ': 2, 'TA': 40640, 'TB': 12192, 'TC': 6912, 't2': 384, 't3': 960}
('(4,4,2)', 'Y1') 60736 {'jX': 2, 'j6': 8, 'v6': 8, 'o6': 0, 'jY': 1, 'mY': 3, 'aY': 3, 'vZ': 4, 'TA': 11520, 'TB': 3456, 'TC': 44800, 't2': 0, 't3': 960}
('(6,2,2)', 'Y2') 60584 {'jX': 2, 'j6': 3, 'v6': 3, 'o6': 1, 'jY': 1, 'mY': 4, 'aY': 4, 'vZ': 1, 'TA': 1024, 'TB': 35560, 'TC': 21280, 't2': 1120, 't3': 1600}
('(5,5)', 'Y1') 60320 {'jX': 3, 'j6': 8, 'v6': 8, 'o6': 0, 'jY': 1, 'mY': 1, 'aY': 1, 'vZ': 2, 'TA': 40640, 'TB': 12192, 'TC': 6144, 't2': 384, 't3': 960}
value (61472, '(6,2,2)', 'Y1', 6, 7, 7, 1, 4, 4, 5, 40640, 12192, 7296, 384, 960)
value (61376, '(6,2,2)', 'Y1', 5, 7, 7, 1, 4, 4, 6, 40640, 3840, 15936, 0, 960)
value (61192, '(6,2,2)', 'Y1', 6, 7, 7, 1, 5, 5, 4, 16256, 35560, 7296, 1120, 960)
value (61136, '(6,2,2)', 'Y1', 4, 7, 7, 1, 3, 5, 6, 12800, 3840, 43536, 0, 960)
largest value of the frame: 61472
ASSERTED: with n' = 2 the largest value is 61472
```
The same evaluation with the kind (Y1) taken without the reduction of the proof (`iiibound86.py 0 full`, `iiibound86.py 2 full`: the first and the last line of each):
```
n' = 0, levels 1..7, 165432 configurations (the kind Y1 without the reduction)
ASSERTED: with n' = 0 the largest value is 60176
n' = 2, levels 1..7, 165432 configurations (the kind Y1 without the reduction)
ASSERTED: with n' = 2 the largest value is 61472
```

**(2) Lemma F86, Lemma III1086, Fact W8 and the numbers of Lemmas L10, L622, L8, K6 on triples** (`t_iii86.py`: X, Y, Z from random trees of classes modulo the power of 3, with residues at 5 or 7 from small pools, a quarter of the X, where 5 divides the modulus, with two elements in each of the five classes of 5; for every triple the exact |𝒯_A|, |𝒯_B|, |𝒯_C| are ASSERTED to be at most the three bounds of Lemma F86 formed with the actual α, a(κ), ZB_Y, qb_Z, μ, n′, w_Y of the triple; |𝒯| ≤ 61472, and ≤ 60176 if N′(X) = ∅; and for the three classes: the numbers of Lemma L10 by the 3-split of X, of Lemma L622 for (6,2,2), the clause on (7,3), "every signing of O(Y) has one level ≥ j_Y", |O(Y)| ≤ 8 (≤ 4 for (6,2)), "at most 24 of sum 0 at levels ≥ m_Y", Fact W8 by the 3-split and "w_Y ≤ 24 if O(Y) ≠ ∅ and Y is not (6,2)", |O(Z)| ≤ 2 on one level, qb_Z). `np>0` is the number of triples with N′(X) ≠ ∅, `maxnp` the largest |𝒯| among them:
```
Z_27 seed 21 kind tree: {'triples': 20000, 'max': 53200, 'max0': 53200, 'np>0': 0, 'maxA': 40320, 'maxB': 35280, 'maxC': 48720}
Z_81 seed 22 kind tree: {'triples': 30000, 'max': 52240, 'max0': 52240, 'np>0': 0, 'maxA': 40320, 'maxB': 35280, 'maxC': 48720}
Z_243 seed 23 kind tree: {'triples': 30000, 'max': 56320, 'max0': 56320, 'np>0': 0, 'maxA': 40320, 'maxB': 35280, 'maxC': 44800}
Z_729 seed 24 kind tree: {'triples': 20000, 'max': 53200, 'max0': 53200, 'np>0': 0, 'maxA': 40320, 'maxB': 35280, 'maxC': 47760}
Z_135 seed 25 kind tree: {'triples': 20000, 'max': 54880, 'max0': 54880, 'np>0': 5065, 'maxA': 40640, 'maxB': 35440, 'maxC': 44800, 'maxnp': 46080}
Z_405 seed 26 kind tree: {'triples': 20000, 'max': 55680, 'max0': 55680, 'np>0': 4935, 'maxA': 40640, 'maxB': 35560, 'maxC': 44800, 'maxnp': 44800}
Z_1215 seed 27 kind tree: {'triples': 10000, 'max': 50560, 'max0': 50560, 'np>0': 2501, 'maxA': 40640, 'maxB': 35560, 'maxC': 44800, 'maxnp': 46464}
Z_189 seed 28 kind tree: {'triples': 8000, 'max': 53200, 'max0': 53200, 'np>0': 0, 'maxA': 40320, 'maxB': 35280, 'maxC': 48400}
Z_945 seed 29 kind tree: {'triples': 6000, 'max': 54800, 'max0': 54800, 'np>0': 264, 'maxA': 40320, 'maxB': 35560, 'maxC': 44800, 'maxnp': 40320}
Z_2835 seed 30 kind tree: {'triples': 4000, 'max': 51408, 'max0': 51408, 'np>0': 198, 'maxA': 40640, 'maxB': 35280, 'maxC': 44800, 'maxnp': 42000}
```
Fact W8: the largest w_Y met for each 3-split of Y (the line of the run on Z_81 and of the run on Z_1215):
```
  largest number of signings of sum 0 of Y bad at a level >= j_Y, by the 3-split of Y: {(6, 2): 40, (5, 2, 1): 0, (5, 3): 6, (4, 4): 36, (4, 3, 1): 0, (4, 2, 2): 24, (3, 3, 2): 4, (6, 1, 1): 0, (7, 1): 0}
  largest number of signings of sum 0 of Y bad at a level >= j_Y, by the 3-split of Y: {(4, 3, 1): 0, (7, 1): 0, (6, 2): 40, (6, 1, 1): 0, (5, 2, 1): 0, (4, 4): 36, (4, 2, 2): 24, (3, 3, 2): 4, (5, 3): 6}
```
Built triples (`t_iii86.py 81 1 1 built` and `… 405 1 1 built`): the triple of Lemma III1086; two other orders of the levels; on Z_405 the same three (where the first X happens to have five pairs in the five classes of 5) and four triples with N′(X) ≠ ∅ and the levels of Y and Z below j_X. "frame" is the bound of Lemma F86 with the actual numbers, term by term:
```
X [0, 0, 9, 9, 18, 18, 1, 1, 2, 2] (6, 2, 2) Y [0, 0, 0, 0, 3, 3, 6, 6] (4, 2, 2) Z [0, 0, 27, 27, 54, 54] (2, 2, 2)
  T = 60176 = 12800 + 1536 + 45840 (A, B, C); frame 12800 + 1536 + 45840 + 0 + 0; n' = 0
ASSERTED: the built triple has exactly 60176
X [0, 0, 27, 27, 54, 54, 3, 3, 6, 6] (6, 2, 2) Y [0, 0, 0, 0, 1, 1, 2, 2] (4, 2, 2) Z [0, 0, 9, 9, 18, 18] (2, 2, 2)
  T = 60096 = 40320 + 3840 + 15936 (A, B, C); frame 40320 + 3840 + 15936 + 0 + 0; n' = 0
X [0, 0, 27, 27, 54, 54, 9, 9, 18, 18] (6, 2, 2) Y [0, 0, 0, 0, 1, 1, 2, 2] (4, 2, 2) Z [0, 0, 3, 3, 6, 6] (2, 2, 2)
  T = 59712 = 40320 + 12096 + 7296 (A, B, C); frame 40320 + 12096 + 7296 + 0 + 0; n' = 0
Z_81 seed 1 kind built: {'triples': 3, 'max': 60176, 'max0': 60176, 'np>0': 0, 'maxA': 40320, 'maxB': 12096, 'maxC': 45840}
  largest number of signings of sum 0 of Y bad at a level >= j_Y, by the 3-split of Y: {(4, 2, 2): 24}
  every assertion held
```
```
X [0, 0, 9, 9, 18, 18, 1, 1, 2, 2] (6, 2, 2) Y [0, 0, 0, 0, 3, 3, 6, 6] (4, 2, 2) Z [0, 0, 27, 27, 54, 54] (2, 2, 2)
  T = 60176 = 12800 + 1536 + 45840 (A, B, C); frame 12800 + 1536 + 45840 + 0 + 0; n' = 2
ASSERTED: the built triple has exactly 60176
X [0, 0, 27, 27, 54, 54, 3, 3, 6, 6] (6, 2, 2) Y [0, 0, 0, 0, 1, 1, 2, 2] (4, 2, 2) Z [0, 0, 9, 9, 18, 18] (2, 2, 2)
  T = 60096 = 40320 + 3840 + 15936 (A, B, C); frame 40640 + 3840 + 15936 + 0 + 960; n' = 2
X [0, 0, 27, 27, 54, 54, 9, 9, 18, 18] (6, 2, 2) Y [0, 0, 0, 0, 1, 1, 2, 2] (4, 2, 2) Z [0, 0, 3, 3, 6, 6] (2, 2, 2)
  T = 59712 = 40320 + 12096 + 7296 (A, B, C); frame 40320 + 12096 + 7296 + 0 + 0; n' = 0
Y, Z = 0 modulo 5
X [0, 0, 351, 351, 297, 297, 333, 333, 99, 99] (6, 2, 2) Y [0, 0, 0, 0, 325, 325, 245, 245] (4, 2, 2) Z [0, 0, 165, 165, 330, 330] (2, 2, 2)
  T = 60128 = 40640 + 12192 + 7296 (A, B, C); frame 40640 + 12192 + 7296 + 384 + 960; n' = 2
Y with slices 1 - y at 5
X [0, 0, 351, 351, 297, 297, 333, 333, 99, 99] (6, 2, 2) Y [0, 81, 162, 162, 325, 1, 245, 326] (4, 2, 2) Z [0, 0, 165, 165, 330, 330] (2, 2, 2)
  T = 60032 = 40480 + 12096 + 7456 (A, B, C); frame 40640 + 12192 + 7296 + 384 + 960; n' = 2
Z with slices 1 - y at 5
X [0, 0, 351, 351, 297, 297, 333, 333, 99, 99] (6, 2, 2) Y [0, 0, 0, 0, 325, 325, 245, 245] (4, 2, 2) Z [0, 81, 165, 246, 330, 6] (2, 2, 2)
  T = 59904 = 40320 + 12192 + 7392 (A, B, C); frame 40640 + 12192 + 7296 + 384 + 960; n' = 2
both
X [0, 0, 351, 351, 297, 297, 333, 333, 99, 99] (6, 2, 2) Y [0, 81, 162, 162, 325, 1, 245, 326] (4, 2, 2) Z [0, 81, 165, 246, 330, 6] (2, 2, 2)
  T = 59712 = 40320 + 12096 + 7296 (A, B, C); frame 40640 + 12192 + 7296 + 384 + 960; n' = 2
Z_405 seed 1 kind built: {'triples': 7, 'max': 60176, 'max0': 59712, 'np>0': 6, 'maxA': 40640, 'maxB': 12192, 'maxC': 45840, 'maxnp': 60176}
  largest number of signings of sum 0 of Y bad at a level >= j_Y, by the 3-split of Y: {(4, 2, 2): 24}
  every assertion held
```
**Above the tree's number** (`over86.py family`: X = (6,2,2) with its class of six (2,2,2), five pairs in the five classes of 5; Y = (4,2,2) and Z = (2,2,2), each in one class of 5; all orders of the four levels among 1, …, 5 on Z_1215; then `over86.py multiset …` makes the multiset of twenty-four elements of the best order on Z_3645, counted by `pieces86.py`):
```
the family on Z_1215: 250 orders of the levels; the largest |T|:
  |T| = 60416 for j_X = 3, v_6 = 5, a_Y = 2, v_Z = 4
  |T| = 60416 for j_X = 3, v_6 = 5, a_Y = 1, v_Z = 4
  |T| = 60416 for j_X = 3, v_6 = 4, a_Y = 2, v_Z = 5
  |T| = 60416 for j_X = 3, v_6 = 4, a_Y = 1, v_Z = 5
  |T| = 60416 for j_X = 2, v_6 = 5, a_Y = 1, v_Z = 4
  |T| = 60416 for j_X = 2, v_6 = 5, a_Y = 1, v_Z = 3
  |T| = 60416 for j_X = 2, v_6 = 4, a_Y = 1, v_Z = 5
  |T| = 60416 for j_X = 2, v_6 = 4, a_Y = 1, v_Z = 3
orders with |T| > 60176: 10; every |T| is at most 61472 (asserted)
|T| = 60416 for the orders (j_X, v_6, a_Y, v_Z) = [(2, 3, 1, 4), (2, 3, 1, 5), (2, 4, 1, 3), (2, 4, 1, 5), (2, 5, 1, 3), (2, 5, 1, 4), (3, 4, 1, 5), (3, 4, 2, 5), (3, 5, 1, 4), (3, 5, 2, 4)]
```
```
|T| of the triple: 60416
the multiset of the triple (j_X, v_6, a_Y, v_Z) = (2, 4, 1, 5), levels one higher: Z_3645 [0, 0, 81, 81, 162, 162, 245, 245, 730, 730, 730, 730, 738, 738, 1460, 1460, 1465, 1465, 2675, 2675, 2920, 2920, 2934, 2934]
  bad 3184988, F0 2704156, Np 22880, E 393840, Sp 6496 (SX 6496, SY 0, SZ 0, D 0), III 61376, IIIo 60416, union 480832; N'(X) has 2
  overlaps: Sp&Np 2800, Sp&IIIo 0, E&Np 0, E&IIIo 0
  heavy: list (16, 2, 2, 2, 2) at 5, k_X (2, 2, 2, 2, 2) k_Y (8, 0, 0, 0, 0) k_Z (6, 0, 0, 0, 0) (X u Z full, Y u Z inclass); Lemma S1086: SX <= 7056, SY <= 8568, SZ + D <= 2040
  first bad at the divisor: 1: 2704156, 3: 393840, 5: 22880, 9: 40320, 15: 3696, 27: 14400, 45: 320, 243: 3840, 729: 1536; 3 s; every assertion held
```
A random search in a wider family (`over86.py random`: X five pairs in the five classes of 5, Y four pairs, Z three pairs, Y and Z in one class of 5, each class with a random tree of classes modulo 243; exact |𝒯| for each triple). It met nothing above 60176 and so did not find the 60416 of the family above either: it bounds nothing.
```
random pair trees on Z_1215, seed 92: 60000 triples with N'(X) not empty; the largest |T| = 60176; triples above 60176: 0, their values: []; 237 s
```

**(3) Lemma S1086 (c), (d) and the sums of the theorem** (`sprime86.py 61472`: every placement of every heavy list; the placement with the largest SX + SY + SZ of each list; ASSERTS the sums). Then the last lines of `sprime86.py 60176` (Theorem R1086 (iii)):
```
(6, 6, 4, 4, 4)  placements  34117  largest SX+SY+SZ  14232  at k_X, k_Y, k_Z = (2, 0, 4, 2, 2) (4, 0, 0, 2, 2) (0, 6, 0, 0, 0) (X u Z full, Y u Z small; 7280 + 5544 + 1408)  with N24's 30928: row at most 500472, 1482 below 501954
(8, 4, 4, 4, 4)  placements  28177  largest SX+SY+SZ  14232  at k_X, k_Y, k_Z = (0, 4, 2, 2, 2) (2, 0, 2, 2, 2) (6, 0, 0, 0, 0) (X u Z full, Y u Z small; 7280 + 5544 + 1408)  with N24's 30784: row at most 500328, 1626 below 501954
(10, 4, 4, 4, 2) placements  14698  largest SX+SY+SZ  14646  at k_X, k_Y, k_Z = (4, 2, 2, 2, 0) (0, 2, 2, 2, 2) (6, 0, 0, 0, 0) (X u Z small, Y u Z full; 6720 + 6390 + 1536)  with N24's 29800: row at most 499758, 2196 below 501954
(6, 6, 6, 4, 2)  placements  24574  largest SX+SY+SZ  14646  at k_X, k_Y, k_Z = (4, 4, 0, 2, 0) (2, 2, 0, 2, 2) (0, 0, 6, 0, 0) (X u Z small, Y u Z full; 6720 + 6390 + 1536)  with N24's 29056: row at most 499014, 2940 below 501954
(8, 6, 4, 4, 2)  placements  20322  largest SX+SY+SZ  14646  at k_X, k_Y, k_Z = (6, 0, 2, 2, 0) (2, 0, 2, 2, 2) (0, 6, 0, 0, 0) (X u Z small, Y u Z full; 6720 + 6390 + 1536)  with N24's 28936: row at most 498894, 3060 below 501954
(12, 4, 4, 2, 2) placements   6965  largest SX+SY+SZ  14646  at k_X, k_Y, k_Z = (6, 2, 2, 0, 0) (0, 2, 2, 2, 2) (6, 0, 0, 0, 0) (X u Z small, Y u Z full; 6720 + 6390 + 1536)  with N24's 28552: row at most 498510, 3444 below 501954
(10, 6, 4, 2, 2) placements  10636  largest SX+SY+SZ  14646  at k_X, k_Y, k_Z = (8, 0, 2, 0, 0) (2, 0, 2, 2, 2) (0, 6, 0, 0, 0) (X u Z small, Y u Z full; 6720 + 6390 + 1536)  with N24's 28216: row at most 498174, 3780 below 501954
(14, 4, 2, 2, 2) placements   3078  largest SX+SY+SZ  18024  at k_X, k_Y, k_Z = (0, 4, 2, 2, 2) (8, 0, 0, 0, 0) (6, 0, 0, 0, 0) (X u Z full, Y u Z inclass; 7280 + 8568 + 2176)  with N24's 27616: row at most 500952, 1002 below 501954
(16, 2, 2, 2, 2) placements   1287  largest SX+SY+SZ  18086  at k_X, k_Y, k_Z = (10, 0, 0, 0, 0) (0, 2, 2, 2, 2) (6, 0, 0, 0, 0) (X u Z inclass, Y u Z full; 9520 + 6390 + 2176)  with N24's 26984: row at most 500382, 1572 below 501954
(8, 6, 6, 2, 2)  placements  14671  largest SX+SY+SZ  14646  at k_X, k_Y, k_Z = (6, 4, 0, 0, 0) (2, 2, 0, 2, 2) (0, 0, 6, 0, 0) (X u Z small, Y u Z full; 6720 + 6390 + 1536)  with N24's 27256: row at most 497214, 4740 below 501954
(8, 8, 4, 2, 2)  placements  12159  largest SX+SY+SZ  14646  at k_X, k_Y, k_Z = (6, 2, 2, 0, 0) (2, 0, 2, 2, 2) (0, 6, 0, 0, 0) (X u Z small, Y u Z full; 6720 + 6390 + 1536)  with N24's 27144: row at most 497102, 4852 below 501954
(12, 6, 2, 2, 2) placements   5058  largest SX+SY+SZ  14646  at k_X, k_Y, k_Z = (10, 0, 0, 0, 0) (2, 0, 2, 2, 2) (0, 6, 0, 0, 0) (X u Z small, Y u Z full; 6720 + 6390 + 1536)  with N24's 27096: row at most 497054, 4900 below 501954
(10, 8, 2, 2, 2) placements   6399  largest SX+SY+SZ  14646  at k_X, k_Y, k_Z = (8, 2, 0, 0, 0) (2, 0, 2, 2, 2) (0, 6, 0, 0, 0) (X u Z small, Y u Z full; 6720 + 6390 + 1536)  with N24's 26696: row at most 496654, 5300 below 501954
III deg at most 61472; a union that is not a full group at level i: at most 96 (sixteen elements), 22 (fourteen)
placements in all: 182141; the largest bound for S' under a heavy list: 18086
B not heavy: 393840 + 61472 + 20400 + 17440 = 493152, 8802 below 501954
the row: at most 500952 outside sum 0 (3205108 in all), 1002 below 501954
ASSERTED: every placement of every heavy list, and B not heavy, at most 501954
```
```
placements in all: 182141; the largest bound for S' under a heavy list: 18086
B not heavy: 393840 + 60176 + 20400 + 17440 = 491856, 10098 below 501954
the row: at most 499656 outside sum 0 (3203812 in all), 2298 below 501954
ASSERTED: every placement of every heavy list, and B not heavy, at most 501954
```
Remark V (`sprime86.py 61472 118 22`, `… 61472 96 30`, `… 61472 118 30`, `… 60176 96 30`, `… 60176 118 30`: three lines of each):
```
III deg at most 61472; a union that is not a full group at level i: at most 118 (sixteen elements), 22 (fourteen)
the row: at most 501906 outside sum 0 (3206062 in all), 48 below 501954
lists above 501954: none
III deg at most 61472; a union that is not a full group at level i: at most 96 (sixteen elements), 30 (fourteen)
the row: at most 503000 outside sum 0 (3207156 in all), -1046 below 501954
lists above 501954: [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4)]
III deg at most 61472; a union that is not a full group at level i: at most 118 (sixteen elements), 30 (fourteen)
the row: at most 503830 outside sum 0 (3207986 in all), -1876 below 501954
lists above 501954: [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4), (10, 4, 4, 4, 2), (6, 6, 6, 4, 2)]
III deg at most 60176; a union that is not a full group at level i: at most 96 (sixteen elements), 30 (fourteen)
the row: at most 501704 outside sum 0 (3205860 in all), 250 below 501954
lists above 501954: none
III deg at most 60176; a union that is not a full group at level i: at most 118 (sixteen elements), 30 (fourteen)
the row: at most 502534 outside sum 0 (3206690 in all), -580 below 501954
lists above 501954: [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4)]
```

**(4) Statement C86 and Lemma S1086 on multisets of twenty-four elements** (`t_s86.py`: X, Y, Z in the classes 0, 1, 2 modulo 3 on Z_(3M); S′ is counted from the definition, as the signings outside sum 0 with class sums not all equal that are bad at 3e for some e | M, by the integer forms; N′(X ∪ Z) and N′(Y ∪ Z) are counted over all signings. ASSERTED for every multiset: for ε ∈ S′, (ε|X, −ε|Z) ∈ N′(X ∪ Z) if the sums differ, and the like for Y ∪ Z (Statement C86); the three inequalities of (a) with the actual sets; n_XZ ≤ 136, n_YZ ≤ 34; and in the mode `heavy` (a random heavy list, a random placement, three quarters of them with a union that is a full group or lies in one class; the second digits of 5 and the residues at 7 or 11 from small pools, with pairs): n_XZ and n_YZ at most the numbers of (b); for a full group N_5 has 128, 120, 112 or 32, 30 signings, at most 8 others, or others with fourteen equal signs only; the sums of (a) at most SX, SY, SZ of (c). `min spare` is the least of bound minus exact count; `max nXZ small`, `max nYZ small` the largest N′ of a union that is not a full group at level i):
```
Z_15 (M = 5) seed 41 mode heavy: {'multisets': 2500, 'maxS': 6720, 'maxSX': 6720, 'maxSY': 6300, 'maxSZD': 1920, 'min spare SX': 560, 'min spare SY': 90, 'min spare SZ': 240, 'min spare S': 3136, 'XZ full': 962, 'YZ full': 905, 'both full': 263, 'max nXZ small': 0, 'max nYZ small': 0, 'D nonempty': 0}
Z_105 (M = 35) seed 42 mode heavy: {'multisets': 2000, 'maxS': 6720, 'maxSX': 6720, 'maxSY': 6300, 'maxSZD': 1920, 'min spare SX': 560, 'min spare SY': 90, 'min spare SZ': 240, 'min spare S': 3136, 'XZ full': 753, 'YZ full': 708, 'both full': 203, 'max nXZ small': 0, 'max nYZ small': 0, 'D nonempty': 0}
Z_75 (M = 25) seed 43 mode heavy: {'multisets': 1500, 'maxS': 6720, 'maxSX': 6720, 'maxSY': 6300, 'maxSZD': 1920, 'min spare SX': 560, 'min spare SY': 90, 'min spare SZ': 240, 'min spare S': 3136, 'XZ full': 526, 'YZ full': 501, 'both full': 130, 'max nXZ small': 0, 'max nYZ small': 0, 'D nonempty': 0}
Z_525 (M = 175) seed 44 mode heavy: {'multisets': 500, 'maxS': 6720, 'maxSX': 6720, 'maxSY': 3360, 'maxSZD': 1800, 'min spare SX': 560, 'min spare SY': 1440, 'min spare SZ': 240, 'min spare S': 3136, 'XZ full': 186, 'YZ full': 168, 'both full': 48, 'max nXZ small': 0, 'max nYZ small': 0, 'D nonempty': 0}
Z_165 (M = 55) seed 45 mode heavy: {'multisets': 500, 'maxS': 6496, 'maxSX': 6496, 'maxSY': 6300, 'maxSZD': 1800, 'min spare SX': 560, 'min spare SY': 90, 'min spare SZ': 240, 'min spare S': 3136, 'XZ full': 175, 'YZ full': 192, 'both full': 45, 'max nXZ small': 0, 'max nYZ small': 0, 'D nonempty': 0}
Z_105 (M = 35) seed 47 mode any: {'multisets': 1000, 'maxS': 2880, 'maxSX': 2880, 'maxSY': 320, 'maxSZD': 960, 'min spare SX': 1000000000, 'min spare SY': 1000000000, 'min spare SZ': 1000000000, 'min spare S': 1000000000, 'XZ full': 0, 'YZ full': 0, 'both full': 0, 'max nXZ small': 0, 'max nYZ small': 0, 'D nonempty': 0}
Z_15 (M = 5) seed 48 mode any: {'multisets': 1000, 'maxS': 1280, 'maxSX': 1152, 'maxSY': 1280, 'maxSZD': 0, 'min spare SX': 1000000000, 'min spare SY': 1000000000, 'min spare SZ': 1000000000, 'min spare S': 1000000000, 'XZ full': 0, 'YZ full': 0, 'both full': 0, 'max nXZ small': 0, 'max nYZ small': 0, 'D nonempty': 0}
Z_231 (M = 77) seed 49 mode any: {'multisets': 300, 'maxS': 0, 'maxSX': 0, 'maxSY': 0, 'maxSZD': 0, 'min spare SX': 1000000000, 'min spare SY': 1000000000, 'min spare SZ': 1000000000, 'min spare S': 1000000000, 'XZ full': 0, 'YZ full': 0, 'both full': 0, 'max nXZ small': 0, 'max nYZ small': 0, 'D nonempty': 0}
```
Two more modes, both with a heavy B: `seven` (on Z_105: one of the two unions is laid as one full group of even sizes at 7, (4,2,2,2,2,2,2) or (2,2,2,2,2,2,2), so that it has signings of N′ at 7 whatever its placement at 5) and `n14` (on Z_1155: Y ∪ Z is the multiset of fourteen elements of T14's Remark N14′ with 22 signings in N′, cut into Y and Z at random, and X is laid so that B is heavy):
```
Z_105 (M = 35) seed 51 mode seven: {'multisets': 1500, 'maxS': 6720, 'maxSX': 6720, 'maxSY': 6300, 'maxSZD': 1800, 'min spare SX': 560, 'min spare SY': 90, 'min spare SZ': 240, 'min spare S': 3136, 'XZ full': 563, 'YZ full': 511, 'both full': 146, 'max nXZ small': 8, 'max nYZ small': 2, 'D nonempty': 0}
Z_1155 (M = 385) seed 52 mode n14: {'multisets': 300, 'maxS': 0, 'maxSX': 0, 'maxSY': 0, 'maxSZD': 0, 'min spare SX': 3000, 'min spare SY': 5544, 'min spare SZ': 1056, 'min spare S': 9952, 'XZ full': 5, 'YZ full': 0, 'both full': 0, 'max nXZ small': 0, 'max nYZ small': 22, 'D nonempty': 0}
```
The theorem end to end (`t_row86.py`, on Z_2835: X, Y, Z from random trees of classes at the levels 2 to 4 of 3, four fifths of the multisets with a random placement under a random heavy list, residues at 7 from a small pool; every multiset goes through `pieces86.pieces` with all its assertions; the two runs):
```
Z_2835 seed 81: {'multisets': 6, 'heavy': 5, 'maxunion': 428400, 'maxIIIo': 11520, 'maxIII': 11520, 'maxSp': 0, 'maxNp': 26880, 'npX': 0, 'minspare': 72552}; 14 s; every assertion of pieces86 held
Z_2835 seed 82: {'multisets': 150, 'heavy': 117, 'maxunion': 457848, 'maxIIIo': 35280, 'maxIII': 35280, 'maxSp': 480, 'maxNp': 28872, 'npX': 2, 'minspare': 43104}; 368 s; every assertion of pieces86 held
```
The largest S′ of the run on Z_15:
```
  the largest S' met: 6720 = 6720 + 0 + 0 + 0 (S_X, S_Y, S_Z, D) at k_X, k_Y, k_Z = (4, 2, 2, 0, 2) (0, 0, 0, 8, 0) (0, 0, 0, 6, 0): X [0, 0, 0, 0, 6, 6, 12, 12, 9, 9] Y [13, 13, 13, 13, 13, 13, 13, 13] Z [8, 8, 8, 8, 8, 8]
```

**(5) The arithmetic** (`chk86.py`):
```
every line of arithmetic holds; the thirteen sums of Theorem R1086 (ii) are those of sprime86-61472.out; the counts named in the head, in part 0, in Lemma III1086, in the Remarks V and B and in part 6 stand in the outputs
```

**Clause by clause: which program asserts it, and whether a test meets its bound.**

| clause | asserted by | met |
|---|---|---|
| Statement C86: the cover, E ⊂ II, \|E\| = 393840 | `pieces86.py`, on every multiset of twenty-four elements that it counts | exact |
| Statement C86: (ε\|K_a, −ε\|K_b) ∈ N′(K_a ∪ K_b) | `t_s86.py`, for X ∪ Z and Y ∪ Z (not for X ∪ Y, which no bound uses) | — |
| Fact W8, by the 3-split | `t_iii86.py`, for every Y | 40, 36, 24 met; 6, 4, 0 met where the fact has 20, 8, 30 |
| Lemma F86, the three bounds with the actual numbers | `t_iii86.py`, for every triple | with equality in the built triples of Z_81 |
| the numbers of Lemmas L10, L622, L8, K6 that the evaluation uses | `t_iii86.py`, for every class | — |
| Lemma III1086: 60176 if N′(X) = ∅ | `iiibound86.py 0` (the evaluation); `t_iii86.py` (every triple); `pieces86.py` (III° of each multiset) | 60176 met (triple on Z_81; III° of the multisets of (0)) |
| Lemma III1086: 61472 | `iiibound86.py 2`; `t_iii86.py`; `over86.py family`; `pieces86.py` | not met: the largest with N′(X) ≠ ∅ is the number of `over86-family.out` |
| Lemma S1086 (a) | `t_s86.py` (with the actual N′ of the two unions); the 20400 by `chk86.py` | — |
| Lemma S1086 (b) | `t_s86.py` in the modes `heavy`, `seven`, `n14` | N_5 of a full group met with its number; for a union that is not a full group at level i: 22 met (fourteen elements, the mode `n14`), 8 met for sixteen elements (the mode `seven`), the 96 not approached |
| Lemma S1086 (c) | `t_s86.py` (the sums of (a) against SX, SY, SZ); `pieces86.py` (S_X, S_Y, S_Z ∪ D against them) | spare 560 = 8·70 for SX, 90 = 2·45 for SY, 240 for SZ |
| Lemma S1086 (d), Theorem R1086 (i) to (iii) | `sprime86.py` (asserts every sum; 500952, 499656, 18086); `chk86.py` (the thirteen sums against the output); `pieces86.py` (union ≤ 500952, and the pieces against their bounds, on each multiset: those of (0), the one of (2), and the random ones of `t_row86.py`) | the largest union counted is that of (0), 488352 |

## 4. What is used from the texts, and whether I read its proof

- **(P), (G), (H), (F1), (8.2) to (8.8), the two trivial facts, β(4), "three elements have at most 2 bad signings"**: in the wording of the "Given" of R1066 and R886 (final texts). I opened neither Q3 nor the proofs of N1; of N1 I read the statement of Lemma N (|N′| ≤ 2 for ten elements; it has no structure clause).
- **R1066** (`round22/r1066/result.final.md`): Lemmas L622, L10, F, III1066, S1066 with their proofs, read; Lemma III1066⁺ with its proof, read and not used (it is what a sharper Lemma III1086 would follow). Its parts 0 to 2 whole; of part 3 the head.
- **R886** (`round22/r886/result.final.md`): Statement C, Lemma III886, Statements U14 and U16, Lemma S886 with their proofs, read (parts 1 and 2 as far as the proof of Remark V). I use Statement C's proof (repeated), Statement U16 (i), (ii) as statements, and Steps 1 and 2 of the proof of Lemma III886 (repeated for one class).
- **R866** (`round20/r866/result.final.md`): the statements of Fact 3, Lemma L6, Lemma L8, Lemma III866; no proof read.
- **R1064** (`round20/r1064/result.final.md`): Fact K, statement and proof of (i) to (iii) (one paragraph); nothing else. **T18** (`round19/t18/result.final.md`): the statements of Lemma K6, Lemma C18, Lemma N18; no proof. Lemma N18 is not used (the union X ∪ Y of eighteen elements enters no bound of mine).
- **T16** (`seventeen/t16/result.final.md`): the statement of Lemma S8 only (found when I looked for Fact W8 in the earlier texts). Lemma N16 and Remark N16′ I did not open: they enter through R886's Statement U16, whose head says how it rests on them.
- **T14** (`fifteen/t14/result.final.md`): the statements of Lemma N14 and Remark N14′; no proof.
- **N24** (`round-n24/n24/result.final.md`): the statement of Lemma N24 with its table (b), and the definition of "heavy" in its "Setting and words"; no proof. **H24** (`round24b/h24/result.final.md`): its first paragraph and its "Given" (Statement 6 as quoted there: "every multiset of twenty-four elements that is not heavy has at most 17440 signings outside "sum 0" that are bad at a divisor prime to 3"); no proof.
- **R1084** (`round22/r1084/result.final.md`): the statement of Lemma S1084, for the credit of Lemma S1086 (a).
- **The planner's third map** (`round24e/plan24-third.md`), whole; the common briefs of round24e, round24d and round24b, whole. Nothing of round24d, of Z20, U22, of the trees bound; no file of another role, no referee's folder, no file named `expect…` or `score…` (directory listings of `round24e/`, `nineteen/`, `eighteen/`, `round20/` and `twenty-four/` showed such names; I opened none).
- **Programs not mine:** `exactn.py` (the integer forms; the reader of section 37) in every exact count; `twenty-four/exactmulti.py` (the coordinator's) for the totals of Remark B; `twenty-four/recount-ends-1.out` for the twelve pairs of the row.

## 5. Whose is what

- **The leads** (the frame of the row, the numbers 60176, 17010, 20400, "three different sizes", the order of attack) are the planner's (third map, part 3); the map proves nothing and has no decomposition of 60176 that I saw. **The twelve pairs** of Remark B are the coordinator's.
- **Statement C86** is R886's Statement C, that is T20's (T22's) Rules (R0) and (R4) with their proof; III° is R1066's (and R1444's, R1264's, R1084's by the map).
- **Fact W8** is in substance **T16's Lemma S8**, which I found after proving it: its M is my w_Y, with M ≤ 40 for (6,2), 24 for (4,2,2), 6 for (5,3), 4 for (3,3,2), |O| + M ≤ 8 for (6,1,1), M = 0 for (4,3,1), and O = ∅ for (7,1), (4,4), (5,2,1). What Fact W8 adds is the number for the three 3-splits where S8 says only "O = ∅" ((4,4): 36; (7,1), (5,2,1): 0), which Lemma III1086 needs for a class of eight without O; its numbers 20, 30, 8 for (5,3), (6,1,1), (3,3,2) are weaker than S8's. R866's Lemma L8 has the like numbers for the levels ≥ m_C.
- **Lemma F86** is R1066's Lemma F (which is R1064's frame of exact levels for two classes, carried to three) with a class of eight for one class of six. Mine: the sum over the signings of O(Y) with their own levels, and the last bracket with w_Y. The facts (K1) to (K3) are R1066's wording of Fact K and Lemma K6.
- **Lemma III1086**: the reduction to one level is Steps 1 and 2 of R886's proof of Lemma III886 (R866's proof of III866). Mine: the evaluation, the two numbers, the built triple, and the family and the multiset with 60416. (That the tree's number "is not a bound" is the map's own word, in its part 2.2; that III° exceeds it in this row is a count of mine.) The number 60176 is the planner's tree number (section 42's `tree3.py`), found again as the largest value of the frame.
- **Lemma S1086 (a)** is the Rules' (R4) in three pieces; the three pieces S_X, S_Y, S_Z ∪ D and the idea that the sum of the third class cuts the 70 or 252 are **R1084's Lemma S1084** (its S_X, S_Y, S_ZD; "the class of four cannot have sum 0 in S_Y"). Mine: the weighted sums in general. **(b)**: the argument "i_A = i" is in R1066's proof of Lemma S1066 (c) and R886's of Lemma S886 (c); the two readings (sixteen: R886's Statement U16; fourteen: R886's proof of Statement U14) are theirs. **(c), (d)**: formulas of the kind of R1066's FF and of R886's a(L, k_X); the table over all placements of the thirteen lists is mine.
- **Theorem R1086**: the assembly; its numbers for N′ are N24's and H24's.
- **Remark B**: the counts are mine (with the coordinator's counter); that a class of fourteen can be (4,4,2,2,2) at 25 with 1536 more signings is N24's T⁺ (its Lemma N24 (b): 24024 + 1536 + 2056), not mine.

## 6. What I am least sure of, in the order in which a referee should attack

1. **The evaluation behind Lemma III1086** (the count of the triples, order of levels by order of levels). Whether the family that `iiibound86.py` goes through covers every configuration: the reduction to one level for O(Y) (it changes m_Y; the last bracket of Lemma F86 uses j_Y, which the reduction keeps; the run with the argument `full` takes the kind (Y1) without the reduction and has the same two numbers); the three kinds of Y, in particular that w_Y ≤ 24 for every class of eight with O ≠ ∅ other than (6,2) (T16's Lemma S8, whose proof I did not read; Fact W8 alone has 30 for (6,1,1)); the numbers 80, 32, 40, 48 of Lemma L622 (4) as I put them into the program; "no such level" for each parameter. Only two of the cases are done by hand in the text.
2. **The theorem leans on T14's Remark N14′** (22 for 30: Remark V (V2)): without it the sum under (6,6,4,4,4) is 1046 above 501954. It enters through "n_YZ ≤ 22 for a union Y ∪ Z that is not a full group at level i" in SY = 22·252. A referee should read how Lemma S1086 (b) takes the 22 from Lemma N14 and the remark (N_5 ≠ ∅: at most 20 + 2; N_5 = ∅: the remark), and the reading of Lemma N14's list as a statement about the whole of the fourteen elements. The 96 of Statement U16 (i) is not needed for the row (Remark V (V1): 48 to spare with 118).
3. **The numbers 96 and 22 of Lemma S1086 (b) are tested unevenly.** The 22 for a union Y ∪ Z that is not a full group at level i is met inside a heavy B (the fourteen elements of T14's Remark N14′ as Y ∪ Z: the run `n14`), and a union of sixteen elements that is a full group at 7 has 8; but no test of mine came near the 96 for sixteen elements (the heavy runs with random residues have "max nXZ small: 0"), and in no test did a signing of N′ of a union that is not a full group at level i give a signing of S′ in any number near 22·252 or 96·70. The bounds that carry the theorem use 22·252 = 5544 and 128·11 at full value.
4. **Lemma F86, the two brackets with n′.** They are crude (every signing of N′(X) with 8·ZB_Y(v_Z) + 20·w_Y partners) and make most of the 1296. The truth is between 60416 and 61472; the 240 above the tree's number that occur come from the first term (a signing of N′(X) with a signing of O(Y) at a level below j_X), not from the brackets.
5. **The unions inside one class of B** ((14,4,2,2,2) with Y ∪ Z the class of fourteen: the placement of the best multiset, and the one that gives 500952; (16,2,2,2,2)): there I use only the general 34 and 136, so nothing can fail but the general bounds; a referee may want the sharper number.
6. **SY's 2·45** (the signings of N′(Y ∪ Z) outside N_5 have fourteen equal signs: Lemma N14's clause on N_7c with "if N_5 ≠ ∅ then N_7x = ∅ and N_11 = ∅").
7. **The numbers of N24 (b) and H24's 17440** are used at full value (the row has 1002 to spare under (14,4,2,2,2), 1482 under (6,6,4,4,4), 8802 if B is not heavy).
8. **All exact counts rest on one set of integer forms** (`exactn.forms_at`); `exactmulti.py` and my `pieces86.py` both use it, so their agreement is not an independent check. A second method in floating point (`second86.py`) has the same totals and the same numbers by divisor for the four multisets of part 3 (0) and (2); the counts on triples, the counts of S′ in `t_s86.py` and the pieces E, S′, III°, N′ as sets have no second method.

## 7. What I tried that failed, what is not done, slips of process

- **A false alarm of my own test.** The first run of `t_s86.py` stopped with "Statement C, Y u Z" on three settings. The cause was in the test, not in the statement: it kept the set of N′ of a union in a cache keyed by the address of an array, and a later array got the same address. With the set built anew for each multiset every assertion holds (the runs of part 3 are after the repair; the outputs of the failed runs are not kept). In the same run a helper of mine could not build residues modulo 25; repaired.
- **My first expectation for the frame was wrong by 96.** I expected 61376 for n′ = 2 (the order a_Y < j_X < v_6 < v_Z) and had the program assert it; the program found 61472 (a_Y < v_Z < j_X). The text has the program's case, worked by hand.
- **"III° at the tree's number" fails**, which I had expected to hold and had written as "I do not know whether it occurs" until a built family (`over86.py`) had 60416. So the lemma for III is at the tree's number only if N′(X) = ∅, and the exact largest value of III° (60416 to 61472) is not found. The like of R1066's Lemma III1066⁺ would have to bound the two brackets of Lemma F86; I did not try it.
- **I proved Fact W8 before I looked for it**: it stands, sharper in three of its cases, in T16's Lemma S8 (part 5).
- **Not done: the exact maximum of the row.** It lies between 488352 (Remark B) and 500952 outside F_0 (3192508 and 3205108 in all). I did not search other structures of the row; the bound of Lemma S1086 is far above every S′ that I met (6720), and a sharper one would use the third union X ∪ Y (eighteen elements, T18's Lemma N18), which no bound of mine touches.
- **Not done:** the row without T14's Remark N14′ (Remark V (V2)); a test of Lemma S1086 (b) on unions of sixteen elements with signings at 35 (T16's N_7x), where the 96 would be approached; a second method for the counts on triples and for S′ (the four multisets of part 3 (0) and (2) have one, in floating point); walks with single elements longer than the ones of Remark B (the two from random digits counted 50 and 40 multisets only); a reading of the proofs of Lemma L8, Lemma S8, Lemma N14, Remark N14′, Statement 6 of H24 and Lemma N24.
- **Process.** Some outputs are of earlier forms of their programs: the random runs of `t_iii86.py` and the runs `heavy` and `any` of `t_s86.py` were made before I added the built triples of Z_405 and the modes `seven` and `n14`; the additions did not change the code that those runs went through. One process at a time; three of my loops of runs were moved to the background by the shell's time limit or started there, and went on, one run after the other, while I wrote text and started nothing else. Directory listings (of `round24e/`, `nineteen/`, `eighteen/`, `round20/`, `twenty-four/`) showed file names beginning with `expect` and `score`; I opened none of them. Times: `start-time.txt` was written by the command that made my first program (my first command of all, which printed the date, was some minutes earlier); `end-time.txt` by the command that put the text together.
