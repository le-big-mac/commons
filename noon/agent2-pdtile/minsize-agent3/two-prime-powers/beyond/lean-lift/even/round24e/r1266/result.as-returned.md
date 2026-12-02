*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

**This is the role's full statement: the row (12,6,6) closes, with the four things asked (the cover, Lemma III1266 at the tree's 64096, Lemma S1266 with 13120 where 14450 was needed, Theorem R1266), given refereed texts only and no numbered hypothesis of round24d.**

# The row (12,6,6) of twenty-four elements is closed: at most 500624 bad signings outside "sum 0", 1330 below 501954 (role R1266)

## 0. In short

*Proved:* every multiset B of twenty-four elements on an odd modulus with first split (12,6,6) has at most 392480 + 64096 + 13120 + 30928 = **500624** bad signings outside "sum 0" (3204780 in all), 1330 fewer than the 501954 (3206110) of the main row (Theorem R1266 (i)); the pieces are the cover Bad(B) \ F_0 ⊂ E ∪ S′ ∪ III° ∪ N′(B) with |E| = 392480 (Statement C: the Rules (R0), (R4), whose proof does not use the number of elements), **|III°| ≤ 64096, the number of the tree, attained** (Lemma III1266: R1066's frame for three classes with twelve for ten, Lemma F12, evaluated with the numbers of a class of twelve by its 3-split, Lemma L12; the 3-split (4,4,4) alone has 64096, every other at most 63776), and **|S′| ≤ 13120 for every multiset of the row**, where the Rules have 15232 and the row needs 14450 beside N24's 30928 (Lemma S1266: 13120 if the unions X ∪ Y, X ∪ Z are not both one full group at 5 with five even sizes, by T18's Lemma C18 (5) and Lemma N18 (c), (d); at most 13072 if both are, by a list over 73675 triples of vectors, and then |S′| + |N′(B)| ≤ 41128), so that the bound for S′ holds beside 30928 under (6,6,4,4,4) with no trade by list; by list the row has at most 500480 under (8,4,4,4,4), at most 499496 under every other heavy list and 487136 if B is not heavy (Theorem R1266 (ii)), and with III° at 64096 the Rules' S′ already closes every B that is not one full group (6,6,4,4,4) or (8,4,4,4,4) at 5, at 501608, so that only these two lists need Lemma S1266 (b), (c) (Theorem R1266 (iii)). *Not proved:* the largest number of the row, which lies between **492360** (counted) and 500624; nothing in the text is conditional, and of the inputs I read the statement and not the proof for T12's Lemma N12 (8), N24's 30928 with its thirteen numbers and H24's 17440 (part 4), the others with their proofs (some after the lemmas were written, as a check of my reading). *Numbered hypotheses:* none; the text uses nothing of round24d, of Z20 or of U22, and has no step of the kind "N_5 of a union is empty": a union of two classes that is not large is taken at T18's 456 whatever its structure at 5. *The counting asked for first:* the best multiset known (the coordinator's twelve pairs on Z_8505: 491200 outside F_0 = 392480 + 64096 + 7232 + 27392, one full group (12,4,4,2,2) at 5 with Y ∪ Z the class of twelve) gains exactly N24's 1152 when its class of twelve is made one full group (4,2,2,2,2) at 25, and 8 more with (4,2^10) at 11: **492352 on Z_42525 and 492360 on Z_467775** (3196516 in all; each counted twice, on the rows of pair sums and over all 16777216 signings), with S′ = 7232 and III° = 64096 unchanged and N′(B) = 28552, N24's largest value for the list; a second level of 7 adds nothing in three variants; with single elements (six counts over all 16777216 signings, and two walks of exact counts in which one element moves at a time in its second digit modulo 25 or its residue modulo 7; part 3 (6)) I met nothing above 492352 on Z_42525; so the largest count of the row is 9594 below 501954, and the bound of the row is 1330 below it. *Tests (part 3):* every lemma is asserted by a program on exact counts: Lemma L12 (and R1264's Fact 5) on multisets of twelve (of five) elements in eleven runs; Lemma F12 term by term and through the set 𝒯 on triples (64096 met, nothing above); Lemma S1266 and the theorem on multisets of twelve pairs (every distribution over the five classes modulo 5 that meets all five, on Z_15; every third of all distributions; random ones on six further moduli) and on multisets of twenty-four single elements over all 16777216 signings (three runs); what Lemma S1266 takes from T18, on multisets of eighteen elements (four runs); no statement of the text failed (one assertion of my own test, that E is disjoint from the three other pieces, is no statement of the text and is false on a modulus with 9: part 7); the numbers of multisets are in part 3, from the outputs. *Read by nobody:* this text is as returned. It was written between the time in `start-time.txt` (by a command after I had read the briefs, the map and the statements and proofs of the model) and the time in `end-time.txt` (by command, when it was put together), on 2 December 2026.

## 1. What is claimed (numbered statements, each with its "Given")

**Setting and words.** n odd; all counts are numbers of signings. Words as in T22's part 1 and in "Setting and words" of R1066 (`round22/r1066/result.final.md`, the model): F_0(A) ("sum 0"), N(A) (bad at some e prime to 3, e = 1 included), N′(A) = N(A) \ F_0(A), the 3-split, the split level j_A (∞ if A never meets two classes modulo a power of 3), II(A) (bad at some d with v_3(d) = j_A), III(A) (bad at some d with v_3(d) > j_A), σ, slice, group, full, live. For a divisor d I write d = 3^v·e with 3 ∤ e and call v the *level* of d; "bad at level v" means bad at some d of level v. O(A) = the bad signings of A outside F_0(A); O\*(A) = the signings of O(A) that are bad at some level v ≥ j_A; Z_≥(A) = the signings of A of sum 0 that are bad at some level v ≥ j_A (T18's Lemma K6). Pure_i(A) = the signings of A that are bad at 5^i (T18's word). B is a multiset of twenty-four elements with 3-split (12,6,6): j_0 its split level, **X** (twelve elements), **Y, Z** (six each) its classes modulo 3^(j_0). **E** = the signings of B with σ(X) = σ(Y) = σ(Z) ≠ 0; **S′** = the signings of II(B) outside F_0(B) whose three class sums are not all equal; S_X (S_Y, S_Z) = those of S′ with σ(Y) = σ(Z) (σ(X) = σ(Z), σ(X) = σ(Y)), D = those with three different sums; **III°** = III(B) \ (F_0(B) ∪ N′(B)). n_XY = |N′(X ∪ Y)|, n_XZ alike. A multiset A of eighteen elements is **large** if it is one full group at a level i of 5 (A lies in one class modulo 5^(i−1) and meets five classes modulo 5^i) with sizes an order of (4,4,4,4,2), (6,4,4,2,2), (6,6,2,2,2), (8,4,2,2,2) or (10,2,2,2,2) (these are all the lists of five even sizes with sum 18). "B is one full group at level i of 5 with sizes s", "heavy", the thirteen heavy lists: N24's words. For a multiset X of twelve elements: n′ = |N′(X)|; α(v) = the number of signings of X that are bad at level v (v ≥ 1); for η ∈ O\*(X), μ(η) = the least level v ≥ j_X at which η is bad.

**Given** (by name and place; part 4 says what I read of each).
- From Q3, N1, T12 in the form in which R1066's "Given" states them: (F1) in both directions; **(P)** (Lemma T: if η is a signing of a multiset K, bad at d = 3^v·e, and y a root of order e, then: for v < j_K (or j_K = ∞) η is bad at e; for v = j_K the three slices of the classes of K at y are equal (0 for an empty class); for v > j_K every class of K modulo 3^(j_K) is bad at d under η); **(G)** with (H) (if two slices at a root of order e are equal, the signing made of the one part and the negative of the other is bad at e; a set "bad at some member of a set of divisors" is closed under negation); a single element has no bad signing, and a bad signing of two elements has opposite signs; (8.2) to (8.9) and (8.11) with N1's Lemma N as R1264's Fact II12 lists them (|N| ≤ 2, 0, 6, 2, 20, 8, 70, 26, 254, 92 for 2, …, 11 elements; N of four, six, eight elements lies in F_0); the numbers of bad signings 2, 2, 6, 8, 22, 28, 78, 96 of 2, …, 9 elements; a bad signing of four elements has sum 0 (T12's proof of Theorem A: "of four: 6 (sum 0)").
- From T12 (`twelve/t12/result.final.md`): Theorem A, its columns "II \ F_0" and "III \ F_0" for the nineteen 3-splits (by its proof they bound the sets II(X) \ F_0(X) and III(X) \ F_0(X)); Lemma N12, first sentence (twelve elements: |N′| ≤ 8).
- From R1264 (`round22/r1264/result.final.md`): Fact II12 (for three classes |II(X)| ≤ 508; of its proof the sentence that for two classes both parts are bad at e); Fact 5 (five elements: the kinds (N) and (S) with their levels).
- From T18 (`round19/t18/result.final.md`): Lemma K6, the whole statement; Tool 1; Lemma C18 (5); Lemma N18 (b), (c), (d) (eighteen elements: the numbers 544, 512, 482, 480, 484 of the five structures with what N′ then consists of; |N′| ≤ 456 if |N_5 \ F_0| ≤ 168; |N′| ≤ 288 if 168 < |N_5 \ F_0| ≤ 256).
- From R1064 (`round20/r1064/result.final.md`): Fact K (i), (iii). From R866 (`round20/r866/result.final.md`): Lemma L8 (eight elements with the levels; with its sentence that two different levels inside one class occur only for (3,3,2)).
- From R1066: Lemma L10 (for ten elements: α(v) ≤ 252 + n′ ≤ 254 for v < j, α(j) ≤ a_II ≤ 140, α(v) ≤ m ≤ 156 for v > j: so at most 254 signings of ten elements are bad at one level); the proofs of its Lemmas F and S1066 (a), (c), which I write out again for twelve and eighteen.
- From N24 (`round-n24/n24/result.final.md`): Lemma N24, first sentence (|N′(B)| ≤ 30928 for twenty-four elements); for the forms by list also its (b) (the thirteen numbers). From H24 (`round24b/h24/result.final.md`): Statement 6 (17440 if B is not heavy), for the forms by list only.
- **Nothing of round24d** (no numbered hypothesis), nothing of Z20, U22, U20, and no statement of the kind "N_5 of a union is empty" or "bad at some d with 5^i | d": the caution of U22's referee and the brief's "new at this size" do not touch a step of this text (part 6 says where they could have).

**1. Statement C (the cover; T22's (R0) and (R4) for this row).** *Given: (P); (G); (F1) with p = 3, x = 1.* For B with 3-split (12,6,6): Bad(B) \ F_0 ⊂ E ∪ S′ ∪ III° ∪ N′(B); E ⊂ II(B) and **|E| = 2·(792·15·15 + 495·6·6 + 220·1·1) = 392480**; for ε ∈ S′ and two classes K_a, K_b with σ(K_a) ≠ σ(K_b): (ε|K_a, −ε|K_b) ∈ N′(K_a ∪ K_b); for ε ∈ III(B) every part ε|X, ε|Y, ε|Z is a bad signing of its class, bad at one common divisor d with 3^(j_0+1) | d. The four sets of the cover need not be disjoint: a signing of E can also be bad at a divisor of a higher level of 3, and then it lies in III(B) \ F_0 as well (in the random run on Z_8505 up to 112 signings of E lie in III°: part 3 (5)); the theorem adds the four bounds. (Nothing here is mine: it is the proof of the Rules (R0) and (R4), which does not use the number of elements; R886's Statement C has it for (8,8,6), and the cover with III° is R1444's, R1264's, R1084's and R1066's.)

**2. Lemma F12 (the frame for a class of twelve and two classes of six; R1066's Lemma F with twelve for ten, word for word).** *Given: (P); Fact K (i), (iii); Lemma K6 (|O| ≤ 2; |Z_≥| ≤ 8 if O ≠ ∅).* Let X (twelve elements), Y, Z (six each) be multisets on one odd modulus, and 𝒯 the set of the triples (η, κ, λ) of signings of X, Y, Z for which there is a divisor d = 3^v·e, v ≥ 1, such that all three are bad at d and not all three are bad at e, and which are not all three of sum 0. Write v_Y, v_Z for the levels of O(Y), O(Z) (Fact K (i)) when these are not empty, and qb_K(v) = 8 if O(K) ≠ ∅ and v ≥ j_K, 20 otherwise (K = Y, Z). Let 𝒯_A = the triples of 𝒯 with σ(κ) ≠ 0; 𝒯_B = those with σ(κ) = 0 ≠ σ(λ); 𝒯_C = those with σ(κ) = σ(λ) = 0. Then
- |𝒯_A| ≤ 2·α(v_Y)·(qb_Z(v_Y) + 2·[O(Z) ≠ ∅ and v_Y = v_Z]), and 𝒯_A = ∅ if O(Y) = ∅;
- |𝒯_B| ≤ 2·α(v_Z)·qb_Y(v_Z), and 𝒯_B = ∅ if O(Z) = ∅;
- |𝒯_C| ≤ Σ over η ∈ O\*(X) of qb_Y(μ(η))·qb_Z(μ(η)) + n′·(8·qb_Z(v_Y)·[O(Y) ≠ ∅, v_Y < j_X] + 8·qb_Y(v_Z)·[O(Z) ≠ ∅, v_Z < j_X]).

**3. Lemma L12 (twelve elements: the numbers of each 3-split, with the levels).** *Given: (P); (8.2) to (8.9), (8.11), Lemma N; the numbers of bad signings of 2, …, 9 elements; T12's Theorem A (two columns) and Lemma N12; Fact II12; Fact 5; Lemma K6 and Fact K (i); Lemma L8; R1066's Lemma L10.* (The content is in R1264's proof of its Lemma A22, case (C2b): the plain count with T12's two columns and the three 3-splits (8,2,2), (6,4,2), (7,5) by the levels; stated here because I use it as a statement, with two things that R1264 did not need: 254 in the place of 292 for a class of ten at one level, and the numbers of the signings of sum 0 above the least level.) Let X have twelve elements. Then n′ ≤ 8, and α(v) ≤ 924 + n′ for every v < j_X (for every v ≥ 1 if X has no split level). If X has a split level:
- (1) |O\*(X)| ≤ o\*, α(j_X) ≤ a_II, and α(v) ≤ m_X for every v > j_X, with (o\*, a_II, m_X) = (0, 0, 0) for (11,1); (84, 508, 508) for (10,2); (126, 0, 192) for (9,3); (48, 420, 468) for (8,4); (144, 16, 224) for (7,5); (84, 400, 484) for (6,6); (92, 508, 0) for (10,1,1); (0, 508, 0) for (9,2,1); (78, 508, 0) for (8,3,1); (146, 508, 312) for (8,2,2); (70, 508, 0) for (7,4,1); (98, 508, 112) for (7,3,2); (80, 508, 0) for (6,5,1); (144, 508, 264) for (6,4,2); (126, 508, 88) for (6,3,3); (96, 508, 128) for (5,5,2); (140, 508, 96) for (5,4,3); (130, 508, 216) for (4,4,4).
- (2) *(8,2,2), classes X_8, P, P′.* At most 114 signings of O\*(X) have μ = j_X. A signing of X that is bad at a level v > j_X has opposite signs on P and on P′ and a part on X_8 that is bad at level v. If O(X_8) = ∅: every signing of O\*(X) has μ = j_X, and α(v) ≤ 280 for v > j_X. If O(X_8) ≠ ∅: with c(v) the number of the signings of O(X_8) of level v (Lemma L8: Σ c(v) ≤ 8, at most two levels have c(v) > 0, all of them above j_X) and a_1 the least such level: at most 4·c(v) signings of O\*(X) have μ = v, for every v > j_X, α(v) ≤ 280 for j_X < v < a_1, and α(v) ≤ 4·(24 + c(v)) for v ≥ a_1.
- (3) *(6,4,2), classes X_6, X_4, P.* At most 120 signings of O\*(X) have μ = j_X; the others number at most 24 and have μ = v_6, the level of O(X_6) (there are none if O(X_6) = ∅). For v > j_X: α(v) ≤ 240; and if O(X_6) ≠ ∅ and v ≥ j_6 (the split level of X_6): α(v) ≤ 96 + 24·[v = v_6].
- (4) *(7,5), classes X_7, X_5.* At most 16 signings of O\*(X) have μ = j_X, and at most 128 have μ > j_X. If X_5 has a signing of the kind (S) of Fact 5, with the level ℓ = v_5 > j_X: α(v) ≤ 56 for j_X < v < ℓ, α(ℓ) ≤ 168, α(v) = 0 for v > ℓ; at most 56 signings of O\*(X) have j_X < μ < ℓ, and none has μ > ℓ. If X_5 has none: α(v) ≤ 56 for v > j_X, and at most 56 signings of O\*(X) have μ > j_X.

**4. Lemma III1266 (a class of twelve and two classes of six: 64096, the number of the tree, attained).** *Given: Lemmas F12, L12.* In Lemma F12: **|𝒯| ≤ 64096**, and |𝒯| ≤ 63776 if the 3-split of X is not (4,4,4). By the 3-split of X the frame gives the numbers of the list in part 3 (the output of `iii1266.py`, which evaluates the three bounds of Lemma F12 with the numbers of Lemma L12 over all choices of "O(Y), O(Z) empty or not" and all orders of the levels, and asserts what this statement says; the cases that carry the lemma are done by hand in the proof). **64096 is attained** (a built triple on Z_81; part 3). So **a multiset with 3-split (12,6,6) has |III°| ≤ 64096**, and this is attained (the multisets of Remark B; so 64096 is the largest value of the column III outside F_0 and N′(B) in this row). It is the number of the tree of classes of the brief (64096 = 130·400 + 56·216: X with 3-split (4,4,4)); that the tree's number is a bound here is this lemma, not the tree's. (By the planner's table the Rules with T20's Lemma P126 have 118448 for III \ F_0; I did not open that lemma.)

**5. Lemma S1266 (S′ in the row (12,6,6): at most 13120, where the Rules have 15232).** *Given: Statement C; (H); (F1) in both directions with Tool 1; Lemma N12; Lemma C18 (5); Lemma N18 (544; (b), (c), (d)); for the number 41128 of (c) also N24's Lemma N24 (b) and H24's Statement 6; for the last line N24's 30928.*
- (a) S′ = S_X ∪ S_Y ∪ S_Z ∪ D (disjoint); |S_X| ≤ 20·min(n_XY, n_XZ); |S_Y ∪ D| ≤ 4·n_XY; |S_Z ∪ D| ≤ 4·n_XZ. (With Lemma N18's 544 this is the Rules' 28·544 = 15232.)
- (b) A multiset of eighteen elements that is not large has at most 456 signings in N′. So if X ∪ Y and X ∪ Z are not both large: |S′| ≤ 20·456 + 4·544 + 4·456 = **13120**.
- (c) If both are large: they are large at one level i of 5, and B is one full group at level i; with k_X, k_Y, k_Z the vectors of the numbers of elements of X, Y, Z in its five classes, k_X + k_Y and k_X + k_Z are orders of the five lists; a large A has at most x_A signings of N′(A) outside Pure_i(A), x_A = 32, and 64 for (10,2,2,2,2), and n_A ≤ 544, 512, 482, 480, 484 by its list; |S_X| ≤ FF + 20·(x_XY + x_XZ), where FF = FF(k_X, k_Y, k_Z) is the number of signings ε of B for which (ε|X, −ε|Y) and (ε|X, −ε|Z) both have five equal class sums ±2; so |S′| ≤ FF + 20·(x_XY + x_XZ) + 4·(n_XY + n_XZ); and by the list of all 73675 triples of vectors (`ff1266.py`): FF ≤ 7200, **|S′| ≤ 13072**, and **|S′| + |N′(B)| ≤ 41128** with N24's number NB(s) for a heavy list s = k_X + k_Y + k_Z and H24's 17440 otherwise (the largest: 7200 + 1280 + 4096 + 28552 at s = (12,4,4,2,2) with Y ∪ Z the class of twelve, the structure of the best multiset known; under (6,6,4,4,4) and (8,4,4,4,4): FF ≤ 2048 and |S′| ≤ 7680).
- So for every multiset of the row: **|S′| ≤ 13120**, and **|S′| + |N′(B)| ≤ 13120 + 30928 = 44048**.

**6. Theorem R1266 (the row (12,6,6) is closed).** *Given: Statement C; Lemmas III1266, S1266; N24's Lemma N24 (first sentence: 30928); for (ii) also N24's Lemma N24 (b) and H24's Statement 6; for (iii) nothing of Lemma S1266 (b), (c).* For every multiset B of twenty-four elements on an odd modulus with 3-split (12,6,6): Bad(B) \ F_0 ⊂ E ∪ S′ ∪ III° ∪ N′(B), |E| = 392480, and
- (i) B has **at most 392480 + 64096 + 13120 + 30928 = 500624 bad signings outside F_0** (3204780 in all): 1330 fewer than 501954 (3206110);
- (ii) by the list of B at 5: at most 392480 + 64096 + 13120 + NB(s) if B is heavy with the list s, that is 500624, 500480, 499496, 498752, 498632, 498248, 497912, 497312, 496680, 496952, 496840, 496792, 496392 for (6,6,4,4,4), (8,4,4,4,4), (10,4,4,4,2), (6,6,6,4,2), (8,6,4,4,2), (12,4,4,2,2), (10,6,4,2,2), (14,4,2,2,2), (16,2,2,2,2), (8,6,6,2,2), (8,8,4,2,2), (12,6,2,2,2), (10,8,2,2,2); at most 392480 + 64096 + 13120 + 17440 = 487136 if B is not heavy; and at most 392480 + 64096 + 41128 = 497704 whenever both unions X ∪ Y, X ∪ Z are large;
- (iii) **what the row needs least:** with the Rules' |S′| ≤ 15232 (Lemma S1266 (a) and Lemma N18's 544 alone) the row is closed for every B that is not one full group (6,6,4,4,4) or (8,4,4,4,4) at a level of 5: at most 392480 + 64096 + 15232 + 29800 = 501608 (N24 (b): 29800 is the third of the thirteen numbers; H24's 17440 or N24 (c)'s 24868 if B is not heavy); Lemma S1266 (b), (c) are needed for these two lists only, and there they need 14450 and 14594, and have 13120.

**7. Remark B (from below: 492360 in the row; the row is not the record's).** The twelve pairs at [6075, 26004, 66358, 140753, 161352, 178125, 295003, 319551, 348248, 360129, 416018, 424288] on Z_467775 = Z_(3^5·5^2·7·11) (each element twice) have **492360** bad signings outside F_0 (3196516 in all): 392480 (E) + 7232 (S′) + 64096 (III°) + 28552 (N′(B)), four pieces that are pairwise disjoint here (the sum is the count). They are the coordinator's best multiset of the row (twelve pairs on Z_8505 with 491200 = 392480 + 7232 + 64096 + 27392: X is (4,4,4) at 9 and its three fours are never parted by a power of 3, Y and Z are (2,2,2) at 27 and at 81; one full group (12,4,4,2,2) at 5 with Y ∪ Z the class of twelve and k_X = (4,4,2,2) in the four others, so that both unions are large with the list (6,4,4,2,2) and FF = 7200; (4,4,4,4,4,2,2) at 7), with two things added: the class of twelve is made one full group (4,2,2,2,2) at 25, which adds N24's 1152 signings of T⁺ (**492352 on Z_42525**, pairs at [6075, 8025, 8048, 13178, 19929, 21876, 23833, 26004, 33293, 33777, 39853, 41563]), and the pairs are spread (4,2^10) at 11, which adds 8. N′(B) = 28552 is N24's largest value for the list (12,4,4,2,2), III° = 64096 is the largest value of Lemma III1266, and S′ = 7232 = FF + 32. A second level of 7 added nothing in three variants; six counts with single elements over all 16777216 signings and two walks with single elements met nothing above 492352 on Z_42525; the 492360 was counted twice, on the rows of pair sums and over all 16777216 signings (part 3 (6)). So **the largest number of the row lies between 492360 and 500624 outside F_0 (3196516 and 3204780 in all)**: the largest number of the row is below the main row's 501954 by at least 1330 and by at most 9594. The lower end is a count and no theorem.

## 2. The proofs

**Proof of Statement C.** (The proof of the Rules (R0) and (R4), read for three classes of twelve, six and six elements; it does not use the number of elements.) Let ε be bad at d = 3^v·e, y a root of order e. By (P) for K = B: if v < j_0, ε is bad at e, so ε ∈ N(B), and outside F_0 it lies in N′(B); if v = j_0, ε ∈ II(B); if v > j_0, ε ∈ III(B) and every class is bad at d under ε. So Bad(B) \ F_0 ⊂ N′(B) ∪ (II \ F_0) ∪ (III \ F_0) (this is (R0)), and III \ F_0 ⊂ III° ∪ N′(B) by the definition of III°. II \ F_0 ⊂ E ∪ S′ by the definition of S′. By (F1) for the prime 3 at level j_0 with x = 1, a signing is bad at 3^(j_0) exactly if its three class sums are equal: E ⊂ II(B), and |E| = Σ over s ≠ 0 of C(12, (12+s)/2)·C(6, (6+s)/2)² = 2·(792·225 + 495·36 + 220·1) = 392480. For ε ∈ II(B), bad at d of level j_0, the three slices at y are equal (P), so by (G) (ε|K_a, −ε|K_b) is bad at e for every two classes: it lies in N(K_a ∪ K_b), and its sum is σ(K_a) − σ(K_b); if that is not 0 it lies in N′(K_a ∪ K_b). ∎

**Proof of Lemma F12.** (R1066's proof of its Lemma F; it uses of X only (P) and the definitions of α, O\*, μ, n′.) Facts on a class K of six (K = Y or Z), from Fact K and Lemma K6: (K1) a signing of O(K) is bad only at divisors of level v_K, and |O(K)| ≤ 2; (K2) a signing κ of K that is bad at d = 3^v·e and not bad at e has O(K) ≠ ∅ and v = v_K (if σ(κ) ≠ 0 this is (K1); if σ(κ) = 0, then v ≥ j_K, because for v < j_K κ would be bad at e by (P), and Fact K (iii) gives O(K) ≠ ∅ and v = v_K); (K3) the signings of K of sum 0 that are bad at some level ≥ w number at most qb_K(w): at most 20 always (the signings of sum 0 of six elements), and if O(K) ≠ ∅ and w ≥ j_K they lie in Z_≥(K), at most 8 (Lemma K6). Let (η, κ, λ) ∈ 𝒯 with a divisor d = 3^v·e as in the definition (a *witness* of level v).

*𝒯_A.* κ ∈ O(Y), so O(Y) ≠ ∅ and every witness has level v_Y (K1). η is one of the α(v_Y) signings of X bad at level v_Y; κ one of at most 2; λ is bad at level v_Y: of sum 0 (at most qb_Z(v_Y) by (K3)) or in O(Z), which needs v_Y = v_Z (K1) and gives at most 2.

*𝒯_B.* λ ∈ O(Z), every witness has level v_Z; η is one of α(v_Z); λ one of at most 2; κ has sum 0 and is bad at level v_Z: at most qb_Y(v_Z).

*𝒯_C.* σ(κ) = σ(λ) = 0, so σ(η) ≠ 0: η ∈ O(X). Fix η and count its partners (κ, λ). *Witnesses of level v ≥ j_X:* then η ∈ O\*(X), v ≥ μ(η), and κ, λ are signings of sum 0 bad at a level ≥ μ(η): at most qb_Y(μ(η))·qb_Z(μ(η)) pairs in all, by (K3). *Witnesses of level v < j_X* (or X without a split level): η is bad at e (P), and σ(η) ≠ 0, so η ∈ N′(X) (n′ signings); κ and λ are then not both bad at e. If κ is not: O(Y) ≠ ∅, v = v_Y < j_X (K2), κ ∈ Z_≥(Y) (v_Y ≥ j_Y), at most 8, and λ is one of at most qb_Z(v_Y). If λ is not: O(Z) ≠ ∅, v = v_Z < j_X, λ ∈ Z_≥(Z), at most 8, κ one of at most qb_Y(v_Z). ∎

**Proof of Lemma L12.** n′ ≤ 8 is Lemma N12. *Below j_X:* a signing bad at d of level v < j_X (or X without a split level) is bad at e (P), so it lies in N(X) = (N(X) ∩ F_0) ∪ N′(X): at most C(12,6) + n′ = 924 + n′.

*(1).* *o\*:* a signing of O\*(X) is bad at a level v ≥ j_X outside F_0, so it lies in II(X) \ F_0(X) or in III(X) \ F_0(X): at most the sum of T12's two columns (4 + 80, 0 + 126, 0 + 48, 16 + 128, 0 + 84, 92, 0, 78, 114 + 32, 70, 26 + 72, 80, 120 + 24, 78 + 48, 32 + 64, 80 + 60, 130 for the 3-splits in the order (10,2), (9,3), (8,4), (7,5), (6,6), (10,1,1), (9,2,1), (8,3,1), (8,2,2), (7,4,1), (7,3,2), (6,5,1), (6,4,2), (6,3,3), (5,5,2), (5,4,3), (4,4,4); 0 for (11,1)). *a_II:* for two classes the three slices at a root y of order e are equal (P) and the third is 0 (an empty class), so each of the two parts has slice 0 at y, that is, it is bad at e (this is the first sentence of R1264's proof of Fact II12): at most |N(X_a)|·|N(X_b)|, that is 92·0, 254·2, 26·0, 70·6, 8·2, 20·20 for (11,1), (10,2), (9,3), (8,4), (7,5), (6,6) (a single element has no bad signing; N of three elements is empty); for three classes at most 508 (Fact II12). *m_X:* for v > j_X every class of X is bad at d (P), so the signing is given by signings of its classes that are bad at the level v: at most the product, over the classes, of the largest number of signings of a class of that size that are bad at one level. That number is at most the number of all bad signings, 2, 2, 6, 8, 22, 28, 78, 96 for 2, …, 9 elements and 0 for a single element; for ten elements it is at most 254 (Lemma L10: 252 + n′ ≤ 254 below the split level of the ten or without one, at most 140 at it, at most 156 above it). So m_X = 254·2, 96·2, 78·6, 28·8, 22·22, 78·2·2, 28·2·2, 22·6·2, 22·2·2, 8·8·2, 8·6·2, 6·6·6 for (10,2), (9,3), (8,4), (7,5), (6,6), (8,2,2), (7,3,2), (6,4,2), (6,3,3), (5,5,2), (5,4,3), (4,4,4), and 0 with a class of one element.

*(2), (8,2,2).* A signing of O\*(X) with μ = j_X lies in II(X) \ F_0(X): at most 114 (T12's row). Let η be bad at d of level v > j_X. By (P) each class is bad at d: the two pairs have opposite signs (4 ways), σ(η) = σ(η|X_8), and η|X_8 is bad at d. So α(v) ≤ 4·β(v), β(v) the number of signings of X_8 bad at level v, and η ∉ F_0 exactly if η|X_8 ∈ O(X_8). If O(X_8) = ∅ every signing bad at a level above j_X has sum 0, so O\*(X) ⊂ II(X), and β(v) ≤ C(8,4) = 70. If O(X_8) ≠ ∅: by Lemma L8 every θ ∈ O(X_8) is bad at divisors of one level a(θ) only, a(θ) ≥ j_8 > j_X (X_8 is one class modulo 3^(j_X)), |O(X_8)| ≤ 8, and at most two levels occur ((3,3,2) is the only 3-split of eight with two); with a_1 = the least of them (L8's m_C), at most 24 signings of X_8 of sum 0 are bad at some level ≥ a_1. A signing of O\*(X) with μ > j_X is not bad at level j_X, so it is bad at some v > j_X and outside F_0: its part on X_8 is some θ ∈ O(X_8), and it is bad above j_X only at the level a(θ): μ = a(θ); at most 4·c(v) signings have μ = v. For j_X < v < a_1 no signing of O(X_8) is bad at level v: β(v) ≤ 70. For v ≥ a_1: β(v) ≤ 24 + c(v).

*(3), (6,4,2).* II(X) \ F_0(X) has at most 120 signings (T12's row). Let η be bad at d of level v > j_X: the pair has opposite signs (2 ways), η|X_4 is one of at most 6 bad signings of four elements, of sum 0 (T12's proof of Theorem A uses this as "of four: 6 (sum 0)"; a proof: a signing of four elements bad at 3^w·e is bad at e if w is below the split level of the four, and then has sum 0 by (8.4); at the split level a class of one element would have slice 0 for (3,1), and for (2,1,1) a pair with a single element would give a signing in N of three elements, which is empty, so the 3-split is (2,2) with both slices 0 and opposite signs on each pair; above the split level every class is bad, so there is no class of one element and the two pairs have opposite signs), and η|X_6 is bad at d; σ(η) = σ(η|X_6). So α(v) ≤ 12·β(v), β(v) the number of signings of X_6 bad at level v. A signing of X_6 bad at a level v < j_6 (or X_6 without a split level) is bad at e (P) and has sum 0 (8.6); the signings of O(X_6), at most 2, are bad only at the level v_6 ≥ j_6 (Fact K (i)); so β(v) ≤ 20 + 2 always, β(v) ≤ 20 if v ≠ v_6, and if O(X_6) ≠ ∅ and v ≥ j_6 the signings of sum 0 lie in Z_≥(X_6), at most 8 (Lemma K6): β(v) ≤ 8 + 2·[v = v_6]. If O(X_6) ≠ ∅ then v_6 ≥ j_6, so α(v_6) ≤ 120 ≤ 240 as well; if O(X_6) = ∅, β(v) ≤ 20. A signing of O\*(X) with μ > j_X has its part on X_6 in O(X_6): at most 2·6·2 = 24, and μ = v_6.

*(4), (7,5).* At level j_X both parts are bad at e (two classes): at most |N(X_7)|·|N(X_5)| ≤ 8·2 = 16 signings: α(j_X) ≤ 16. III(X) \ F_0(X) has at most 128 signings (T12's row), and a signing of O\*(X) with μ > j_X lies in it. Let η be bad at d of level v > j_X: η|X_7 is one of at most 28 bad signings of seven elements, bad at d, and η|X_5 is bad at d, of the kind (N) or (S) of Fact 5. Kind (N) (five equal signs, 2 signings) is bad at d only if v < j_5; kind (S) (at most 6 signings) only if v = v_5 =: ℓ, and ℓ ≥ j_5 > j_X. So for v > j_X: α(v) ≤ 2·28 = 56 if v < j_5; α(v) = 0 if v ≥ j_5 and v ≠ ℓ; α(ℓ) ≤ 6·28 = 168; in particular α(v) ≤ 56 for j_X < v < ℓ and α(v) = 0 for v > ℓ, and α(v) ≤ 56 for all v > j_X if X_5 has no signing of the kind (S). A signing of O\*(X) with j_X < μ, bad at the level μ, has there a part on X_5 of the kind (N) (then μ < j_5 ≤ ℓ; at most 2·28 = 56 such signings) or of the kind (S) (then μ = ℓ). ∎

**Proof of Lemma III1266.** Let v_Y ≤ v_Z when both O(Y) and O(Z) are not empty (the statement is symmetric in Y and Z). Then qb_Y(v_Z) = 8 (v_Z ≥ v_Y ≥ j_Y), so by Lemma F12 |𝒯_A| + |𝒯_B| ≤ 40·α(v_Y) + 16·α(v_Z) (for v_Y = v_Z also qb_Z(v_Y) = 8, and 2·α·10 + 2·α·8 = 36·α); if only O(Y) is not empty, |𝒯_A| ≤ 40·α(v_Y); if both are empty, 𝒯 = 𝒯_C and |𝒯| ≤ 400·|O\*(X)| ≤ 400·146 = 58400. `iii1266.py` evaluates the three bounds of Lemma F12 with the numbers of Lemma L12 over all choices of "O empty or not" for Y and Z, all values of the levels j_X, (j_Y ≤ v_Y), (j_Z ≤ v_Z) and the levels of Lemma L12 (2), (3), (4) among seven values (at most seven levels enter a bound, so every order with every tie occurs), with n′ = 0 and n′ = 8, and asserts the statement; its output is the list in part 3. Three things about the evaluation. (α) For a 3-split of Lemma L12 (1) it takes all of O\*(X) at the level j_X; this bounds every distribution of the levels μ(η), because qb_Y(μ)·qb_Z(μ) does not grow with μ, the bound of 𝒯_C is a sum over η of a function of μ(η), and the bounds of 𝒯_A and 𝒯_B do not depend on the μ(η). (β) For (8,2,2) with O(X_8) ≠ ∅ it takes Σ c(v) = 8 on one level or on two (every split c_1 + c_2 = 8 with c_1, c_2 ≥ 1); every bound grows with each c(v), so this bounds every case of Lemma L12 (2). (γ) For (7,5) with a level ℓ it takes 16 + c at the level j_X and 128 − c at the level ℓ for c = 0 and c = 56; the bound is linear in c, and the at most 56 signings with j_X < μ < ℓ are counted at j_X, where qb is largest. By hand, the cases that carry the lemma:

*(a) v_Y ≤ v_Z < j_X* (X without a split level included, with O\*(X) = ∅). α ≤ 924 + n′ at both levels; every μ(η) ≥ j_X is above j_Y and j_Z, so each η ∈ O\*(X) has at most 64 partners; the last term of 𝒯_C is at most n′·(8·20 + 8·8). Together 56·(924 + n′) + 64·|O\*(X)| + 224·n′ ≤ 51744 + 280·8 + 64·146 = **63328**.

*(c) j_X ≤ v_Y ≤ v_Z, X with 3-split (4,4,4).* No term with n′. For v_Y > j_X: each η ∈ O\*(X) has at most 400 partners, α(v_Y), α(v_Z) ≤ 216: at most 130·400 + 56·216 = 52000 + 12096 = **64096**. For v_Y = j_X each η has at most 8·20 partners: at most 40·508 + 16·508 + 160·130 = 49248.

*(c) for (8,2,2), v_Y > j_X.* The signings with μ = j_X give at most 114·400 = 45600; the rest is ρ = 40·α(v_Y) + 16·α(v_Z) + Σ over the levels a of 4·c(a)·qb_Y(a)·qb_Z(a). If O(X_8) = ∅: ρ ≤ 56·280 = 15680. If a_1 < j_Y and a_1 < j_Z: v_Y, v_Z > a_1, so α ≤ 4·(24 + c) there, and moving a signing of O(X_8) from the level a_1 (4·400 = 1600 triples) to the level v_Y (at most 4·160 + 4·40 = 800) or v_Z loses: ρ ≤ 32·400 + 56·96 = 12800 + 5376 = **18176**, in all **63776**. If j_Y ≤ a_1 < j_Z: α(v_Y) ≤ 280, α(v_Z) ≤ 96 + 4·c(v_Z): ρ ≤ 11200 + 1536 + 32·160 = 17856 (a signing moved to v_Z: 4·64 + 64 in the place of 4·160). If a_1 ≥ j_Y and a_1 ≥ j_Z: ρ ≤ 56·280 + 32·64 = 17728. If j_Z ≤ a_1 < j_Y: v_Y > a_1, so α(v_Y) ≤ 96 + 4·c(v_Y) ≤ 128, and ρ ≤ 40·128 + 16·280 + 32·160 = 14720. So at most 63776.

Every other case is in the list of the program: at most 63776 for every 3-split but (4,4,4), and at most 64096 for (4,4,4). *The row.* Let ε ∈ III(B) \ F_0(B) be bad at d = 3^v·e, v > j_0. By Statement C its parts η, κ, λ on X, Y, Z are bad at d, they determine ε, and they are not all of sum 0. If all three are bad at e, ε is bad at e (the sum at a root of order e is the sum of the three parts' sums) and, its sum not being 0, ε ∈ N′(B). So for ε ∈ III° the triple lies in 𝒯 (v > j_0 ≥ 1): |III°| ≤ |𝒯| ≤ 64096. *Attained:* X = [0, 0, 27, 27, 1, 1, 28, 28, 2, 2, 29, 29], Y = [0, 0, 3, 3, 6, 6], Z = [0, 0, 9, 9, 18, 18] on Z_81: |𝒯| = 64096 (`t_iii.py named`: X is (4,4,4) at 3 with its fours whole below 81, Y is (2,2,2) at 9, Z at 27: the 130 signings of X with three equal class sums other than 0, each with the 20·20 pairs of sum 0, at d = 3; the 216 signings of X bad at 9 with the 2 of O(Y) and 20 of Z; the 216 bad at 27 with the 2 of O(Z) and the 8 of Z_≥(Y)); the multisets of Remark B have |III°| = 64096. ∎

**Proof of Lemma S1266.** *(a)* (R1066's proof of its Lemma S1066 (a).) The four sets are the patterns of the three sums. By Statement C, for ε ∈ S′ and two classes with different sums, (ε|K_a, −ε|K_b) ∈ N′(K_a ∪ K_b). Let ε ∈ S_X: σ(Y) = σ(Z) ≠ σ(X); (ε|X, −ε|Y) ∈ N′(X ∪ Y) (n_XY signings) fixes ε on X ∪ Y, and ε|Z has the sum σ(Y): at most C(6,3) = 20 signings; so |S_X| ≤ 20·n_XY, and with Y and Z exchanged |S_X| ≤ 20·n_XZ. Let ε ∈ S_Y ∪ D: σ(Y) differs from both other sums; (ε|X, −ε|Y) ∈ N′(X ∪ Y) fixes ε on X ∪ Y, and (ε|Y, −ε|Z) lies in N′(Y ∪ Z), a set of at most 8 signings (Lemma N12) closed under negation (H), of which at most half have the given part on Y: |S_Y ∪ D| ≤ 4·n_XY. Likewise |S_Z ∪ D| ≤ 4·n_XZ. With n ≤ 544 (Lemma N18): 28·544 = 15232.

*(b)* Let A have eighteen elements and not be large. By Lemma C18 (5), |N_5(A) \ F_0(A)| > 256 only if some level i of 5 is one full group that is all of A with one of the five lists, that is, only if A is large. So |N_5(A) \ F_0(A)| ≤ 256, and |N′(A)| ≤ 456 (Lemma N18 (c), if the number is at most 168) or |N′(A)| ≤ 288 (Lemma N18 (d), if it is between 169 and 256). If X ∪ Z is not large: |S_X| ≤ 20·456, |S_Y ∪ D| ≤ 4·544, |S_Z ∪ D| ≤ 4·456; if X ∪ Y is not large the same with Y and Z exchanged.

*(c)* Let X ∪ Y be large at level i and X ∪ Z at level i′. The classes of X ∪ Y modulo 5^i have at most ten elements, so the twelve elements of X lie in one class modulo 5^(i−1) and not in one class modulo 5^i; the same holds with i′; so i = i′, the least k for which X meets two classes modulo 5^k. Then B = (X ∪ Y) ∪ (X ∪ Z) lies in one class modulo 5^(i−1) and meets five classes modulo 5^i: B is one full group at level i, with sizes s = k_X + k_Y + k_Z. Let A be one of the two unions. By Tool 1 the signings of A that are bad at 5^i are those with five equal class sums; outside F_0 the common sum is even and not 0, and a class of two has sum at most 2 in absolute value: five equal sums ±2; there are 512, 480, 450, 448, 420 of them by the list, all in N_5(A) \ F_0(A) (level i is live for A), so |N_5(A) \ F_0(A)| > 256 and Lemma N18 (b) holds for A with its level i (no level below i has a signing outside F_0 bad at its power: A lies in one class there, and a group that is not full has all sums 0). By it N′(A) ⊂ N_5(A) ∪ (a) ∪ T′, with N_5(A) \ F_0(A) ⊂ (Pure_i(A) \ F_0(A)) ∪ T, (a) a set of at most 32 signings, T and T′ sets of 32 signings that occur only for (10,2,2,2,2) and of which only one holds signings of N′(A) outside (a): so N′(A) \ Pure_i(A) has at most x_A = 32 signings, 64 for (10,2,2,2,2); and n_A ≤ 544, 512, 482, 480, 484. Let ε ∈ S_X, η = (ε|X, −ε|Y) ∈ N′(X ∪ Y), η′ = (ε|X, −ε|Z) ∈ N′(X ∪ Z). If η ∉ Pure_i(X ∪ Y): at most x_XY signings η, each with at most 20 parts on Z as in (a). If η′ ∉ Pure_i(X ∪ Z): at most 20·x_XZ. Otherwise both have five equal class sums ±2, and ε is one of the FF signings, FF = Σ over u, u′ = ±1 of ∏ over the five classes c of Σ_σ p(k_X(c), σ)·p(k_Y(c), σ − 2u)·p(k_Z(c), σ − 2u′), p(k, σ) the number of signings of k elements of sum σ. (The terms with u ≠ u′ are 0: there σ(Z) − σ(Y) = ±20, and two classes of six have sums that differ by at most 12; the program asserts it.) With (a): |S′| ≤ FF + 20·(x_XY + x_XZ) + 4·n_XY + 4·n_XZ. B is one full group at level i with sizes s; if all five sizes are even it is heavy and |N′(B)| ≤ NB(s) (Lemma N24 (b)), otherwise it is not heavy and |N′(B)| ≤ 17440 (H24's Statement 6). `ff1266.py` goes through all vectors k_X of twelve elements and all pairs (k_Y, k_Z) for which both unions are orders of the five lists (73675 triples, 70 lists s) and asserts FF + 20·(x_XY + x_XZ) + 4·(n_XY + n_XZ) + NB(s) ≤ 45378; the largest value is 41128, the largest bound for |S′| alone is 13072 (6640 + 2560 + 3872 at s = (16,2,2,2,2)), the largest FF is 7200.

*The last line:* 13072 ≤ 13120, and |N′(B)| ≤ 30928 (Lemma N24). ∎

**Proof of Theorem R1266.** The cover and |E| = 392480: Statement C. (i) Lemma III1266 and the last line of Lemma S1266. (ii) Lemma S1266 with N24 (b) and H24's Statement 6; two large unions: Lemma S1266 (c). (iii) Lemma S1266 (a); every heavy list but the first two has at most 29800 (N24 (b)), a multiset that is not heavy at most 17440 (H24) or 24868 (N24 (c)); 501954 − 392480 − 64096 = 45378, 45378 − 30928 = 14450, 45378 − 30784 = 14594, 15232 + 29800 = 45032. Every sum of the statement is asserted in `chk1266.py`. ∎

## 3. The tests

Every count is exact, from the definition, over all signings of the multisets named (4096 for twelve elements, 64 for six, 32 for five, 262144 for eighteen, 16777216 for twenty-four; for multisets of pairs the 531441 rows of pair sums with their weights). Programs, all in my folder; each run through the wrapper, one process at a time, none above fifteen minutes. The error file of every run is empty (the line at the end of this part is by command). The numbers of multisets below are those of the output lines, not typed.

**(1) The evaluation of Lemma III1266** (`iii1266.py`: the three bounds of Lemma F12 with the numbers of Lemma L12, over all orders of the levels; it ASSERTS the last line):

```
3-split (12,)     : at most 51744 (case a) if N'(X) is empty, 53984 (case a) if |N'(X)| = 8
3-split (11, 1)   : at most 51744 (case a) if N'(X) is empty, 53984 (case a) if |N'(X)| = 8
3-split (10, 2)   : at most 62048 (case c) if N'(X) is empty, 62048 (case c) if |N'(X)| = 8
3-split (9, 3)    : at most 61152 (case c) if N'(X) is empty, 62048 (case a) if |N'(X)| = 8
3-split (8, 4)    : at most 54816 (case a) if N'(X) is empty, 57056 (case a) if |N'(X)| = 8
3-split (7, 5)    : at most 60960 (case a) if N'(X) is empty, 63200 (case a) if |N'(X)| = 8
3-split (6, 6)    : at most 60704 (case c) if N'(X) is empty, 60704 (case c) if |N'(X)| = 8
3-split (10, 1, 1): at most 57632 (case a) if N'(X) is empty, 59872 (case a) if |N'(X)| = 8
3-split (9, 2, 1) : at most 51744 (case a) if N'(X) is empty, 53984 (case a) if |N'(X)| = 8
3-split (8, 3, 1) : at most 56736 (case a) if N'(X) is empty, 58976 (case a) if |N'(X)| = 8
3-split (8, 2, 2) : at most 63776 (case c) if N'(X) is empty, 63776 (case c) if |N'(X)| = 8
3-split (7, 4, 1) : at most 56224 (case a) if N'(X) is empty, 58464 (case a) if |N'(X)| = 8
3-split (7, 3, 2) : at most 58016 (case a) if N'(X) is empty, 60256 (case a) if |N'(X)| = 8
3-split (6, 5, 1) : at most 56864 (case a) if N'(X) is empty, 59104 (case a) if |N'(X)| = 8
3-split (6, 4, 2) : at most 62976 (case c) if N'(X) is empty, 63200 (case a) if |N'(X)| = 8
3-split (6, 3, 3) : at most 59808 (case a) if N'(X) is empty, 62048 (case a) if |N'(X)| = 8
3-split (5, 5, 2) : at most 57888 (case a) if N'(X) is empty, 60128 (case a) if |N'(X)| = 8
3-split (5, 4, 3) : at most 61376 (case c) if N'(X) is empty, 62944 (case a) if |N'(X)| = 8
3-split (4, 4, 4) : at most 64096 (case c) if N'(X) is empty, 64096 (case c) if |N'(X)| = 8
largest value: 64096; levels 1..7
ASSERTED: at most 64096 for every 3-split; 64096 only for (4,4,4); every other 3-split at most 63776
```

**(2) Lemma L12 and Fact 5, against exact counts** (`t_l12.py`; for every multiset of twelve elements: the 3-split, n′, α(v) at every level, O\* with μ; it ASSERTS, for each multiset, n′ ≤ 8, α(v) ≤ 924 + n′ below j_X, |O\*| ≤ o\*, α(j_X) ≤ a_II, α(v) ≤ m_X above j_X, and every clause of (2), (3), (4); the columns show the largest values met beside the bounds). The two largest runs whole, and the first line of each other run:

```
Lemma L12, mode tree, Z_243, 20000 multisets of twelve elements, seed 11: every clause ASSERTED for each
   3-split   multisets | largest |O*| (bound) | at j_X outside F_0, above | alpha(j_X) (bound) | alpha above j_X (bound) | alpha below j_X | n'
   (12,)         613 |    0 (  0) |    0,    0 |    0 (  0) |    0 (  0) |  924 | 0
   (11, 1)        22 |    0 (  0) |    0,    0 |    0 (  0) |    0 (  0) |  924 | 0
   (10, 2)       994 |   76 ( 84) |    0,   76 |  504 (508) |  504 (508) |  924 | 0
   (9, 3)        372 |    0 (126) |    0,    0 |    0 (  0) |    0 (192) |  924 | 0
   (8, 4)       3291 |   48 ( 48) |    0,   48 |  420 (420) |  420 (468) |  924 | 0
   (7, 5)       1370 |   60 (144) |    0,   60 |    0 ( 16) |  120 (224) |  924 | 0
   (6, 6)       2275 |   56 ( 84) |    0,   56 |  400 (400) |  400 (484) |  924 | 0
   (10, 1, 1)      3 |    0 ( 92) |    0,    0 |    0 (508) |    0 (  0) |  924 | 0
   (9, 2, 1)      56 |    0 (  0) |    0,    0 |    0 (508) |    0 (  0) |  924 | 0
   (8, 3, 1)     141 |    0 ( 78) |    0,    0 |    0 (508) |    0 (  0) |  924 | 0
   (8, 2, 2)     920 |  144 (146) |  112,   32 |  392 (508) |  280 (312) |  924 | 0
   (7, 4, 1)     263 |    0 ( 70) |    0,    0 |    0 (508) |    0 (  0) |  924 | 0
   (7, 3, 2)     553 |   40 ( 98) |    0,   40 |    0 (508) |   80 (112) |  924 | 0
   (6, 5, 1)     390 |    0 ( 80) |    0,    0 |    0 (508) |    0 (  0) |  924 | 0
   (6, 4, 2)    4157 |  144 (144) |  120,   24 |  360 (508) |  240 (264) |  924 | 0
   (6, 3, 3)     690 |   40 (126) |    0,   40 |    0 (508) |   80 ( 88) |  924 | 0
   (5, 5, 2)     619 |   36 ( 96) |    0,   36 |    0 (508) |   72 (128) |  924 | 0
   (5, 4, 3)    2027 |   36 (140) |    0,   36 |    0 (508) |   72 ( 96) |  924 | 0
   (4, 4, 4)    1244 |  130 (130) |  130,    0 |  346 (508) |  216 (216) |  924 | 0
Lemma L12, mode tree, Z_2835, 6000 multisets of twelve elements, seed 15: every clause ASSERTED for each
   3-split   multisets | largest |O*| (bound) | at j_X outside F_0, above | alpha(j_X) (bound) | alpha above j_X (bound) | alpha below j_X | n'
   (12,)         318 |    0 (  0) |    0,    0 |    0 (  0) |    0 (  0) |  924 | 0
   (11, 1)         5 |    0 (  0) |    0,    0 |    0 (  0) |    0 (  0) |  924 | 0
   (10, 2)       321 |   76 ( 84) |    0,   76 |  504 (508) |  504 (508) |  924 | 0
   (9, 3)        116 |   58 (126) |    0,   58 |    0 (  0) |  112 (192) |  924 | 0
   (8, 4)        891 |   48 ( 48) |    0,   48 |  420 (420) |  420 (468) |  924 | 8
   (7, 5)        383 |   54 (144) |    0,   54 |    0 ( 16) |  108 (224) |  924 | 0
   (6, 6)        700 |   56 ( 84) |    0,   56 |  400 (400) |  400 (484) |  924 | 0
   (10, 1, 1)      1 |    0 ( 92) |    0,    0 |    0 (508) |    0 (  0) |  924 | 0
   (9, 2, 1)      14 |    0 (  0) |    0,    0 |    0 (508) |    0 (  0) |  924 | 0
   (8, 3, 1)      47 |   36 ( 78) |   36,    0 |   36 (508) |    0 (  0) |  924 | 0
   (8, 2, 2)     228 |  144 (146) |  112,   32 |  392 (508) |  280 (312) |  924 | 0
   (7, 4, 1)      78 |    0 ( 70) |    0,    0 |    0 (508) |    0 (  0) |  924 | 0
   (7, 3, 2)     207 |   36 ( 98) |    0,   36 |    0 (508) |   72 (112) |  924 | 0
   (6, 5, 1)     122 |    0 ( 80) |    0,    0 |    0 (508) |    0 (  0) |  924 | 0
   (6, 4, 2)    1204 |  144 (144) |  120,   24 |  360 (508) |  240 (264) |  924 | 8
   (6, 3, 3)     216 |    0 (126) |    0,    0 |    0 (508) |    0 ( 88) |  932 | 8
   (5, 5, 2)     164 |   36 ( 96) |    0,   36 |    0 (508) |   72 (128) |  924 | 0
   (5, 4, 3)     611 |   24 (140) |    0,   24 |    0 (508) |   48 ( 96) |  924 | 0
   (4, 4, 4)     374 |  130 (130) |  130,    0 |  346 (508) |  216 (216) |  932 | 8
```

```
Lemma L12, mode pairs, Z_243, 5000 multisets of twelve elements, seed 12: every clause ASSERTED for each
Lemma L12, mode tree, Z_405, 10000 multisets of twelve elements, seed 13: every clause ASSERTED for each
Lemma L12, mode tree, Z_945, 10000 multisets of twelve elements, seed 14: every clause ASSERTED for each
Lemma L12, mode free, Z_27, 20000 multisets of twelve elements, seed 16: every clause ASSERTED for each
Lemma L12, mode free, Z_45, 10000 multisets of twelve elements, seed 17: every clause ASSERTED for each
Lemma L12, mode free, Z_315, 6000 multisets of twelve elements, seed 18: every clause ASSERTED for each
Lemma L12, mode free, Z_9, 20000 multisets of twelve elements, seed 21: every clause ASSERTED for each
```

Fact 5 (R1264's; the output lines call it Fact L5, my first name for it, given before I found it in R1264), as Lemma L12 (4) uses it, on multisets of five elements (ASSERTED for each: a signing bad at a level ≥ j_T has sum ±3; one such level only; at most 6 signings; only for (3,2) and (3,1,1); a signing bad at a level below j_T has five equal signs):

```
Fact L5, mode five, Z_243, 20000 multisets of five elements, seed 19: ASSERTED for each (a signing bad at a level >= j_T has sum +-3; one level only; at most 6; only for (3,2), (3,1,1); below j_T five equal signs)
   3-split (2, 2, 1)    4156 multisets; most signings at the level: 0
   3-split (3, 1, 1)    1650 multisets; most signings at the level: 6
   3-split (3, 2)       8816 multisets; most signings at the level: 4
   3-split (4, 1)       4544 multisets; most signings at the level: 0
   3-split (5,)          834 multisets; most signings at the level: 0
Fact L5, mode five, Z_945, 20000 multisets of five elements, seed 20: ASSERTED for each (a signing bad at a level >= j_T has sum +-3; one level only; at most 6; only for (3,2), (3,1,1); below j_T five equal signs)
   3-split (2, 2, 1)    3675 multisets; most signings at the level: 0
   3-split (3, 1, 1)    1611 multisets; most signings at the level: 6
   3-split (3, 2)       8032 multisets; most signings at the level: 4
   3-split (4, 1)       4113 multisets; most signings at the level: 0
   3-split (5,)         2569 multisets; most signings at the level: 0
```

Of Lemma L12, met with equality: |O\*| = 130 for (4,4,4), 144 for (6,4,2), 48 for (8,4); α(j_X) = 420 for (8,4), 400 for (6,6); α above j_X = 216 for (4,4,4). Not met: 146 for (8,2,2) (144: the two signings of T12's row need N′ of two unions of ten), the numbers of the 3-splits with classes of odd size (met far below), 508 at j_X for three classes (a bound of Fact II12; the largest met is 392), n′ = 8 together with a large O\*.

**(3) Lemma III1266 through the set 𝒯, against exact counts** (`t_iii.py`: |𝒯| from the definition for triples X, Y, Z; it ASSERTS |𝒯| ≤ 64096 for each triple and |𝒯| ≤ 63776 when X is not (4,4,4)). The built triples:

```
Lemma III1266 / Lemma F12, mode named, Z_1215, seed 1
   top444 (X (4,4,4) at 3, its fours whole below 81; Y (2,2,2) at 9, Z (2,2,2) at 27)         |TT| = 64096 (3-split of X: (4, 4, 4))
   top444b (the fours never part)                                                             |TT| = 64096 (3-split of X: (4, 4, 4))
   x822 (X (8,2,2) at 3, X_8 (4,2,2) at 9; Y at 27, Z at 81)                                  |TT| = 62976 (3-split of X: (8, 2, 2))
   x822b (X_8 at 81; Y at 9, Z at 27)                                                         |TT| = 62528 (3-split of X: (8, 2, 2))
   x642 (X (6,4,2) at 3, X_6 (2,2,2) at 9; Y at 27, Z at 81)                                  |TT| = 62976 (3-split of X: (6, 4, 2))
   lowA (X (8,2,2) at 81 with X_8 (4,2,2) at 243, (4,2,2,2,2) at 5; Y (2,2,2) at 3, Z (2,2,2) at 9) |TT| = 61408 (3-split of X: (8, 2, 2))
   lowB (the same X; Y (2,2,2) at 3, Z (2,2,2) at 243)                                        |TT| = 59296 (3-split of X: (8, 2, 2))
   lowC (X (4,4,4) at 81, (4,2,2,2,2) at 5; Y (2,2,2) at 3, Z (2,2,2) at 9)                   |TT| = 60512 (3-split of X: (4, 4, 4))
   8 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 3 of them); largest |TT| = 64096
   largest |TT| by the 3-split of X: (8, 2, 2): 62976, (6, 4, 2): 62976, (4, 4, 4): 64096
```

Tree-shaped triples (pairs; then X of single elements, where the 3-splits with odd classes occur), and walks from built triples (one element moved at a time):
```
Lemma III1266 / Lemma F12, mode named, Z_243, seed 1
   5 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 2 of them); largest |TT| = 64096
   largest |TT| by the 3-split of X: (8, 2, 2): 62976, (6, 4, 2): 62976, (4, 4, 4): 64096
Lemma III1266 / Lemma F12, mode named, Z_8505, seed 1
   5 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 2 of them); largest |TT| = 64096
   largest |TT| by the 3-split of X: (8, 2, 2): 62976, (6, 4, 2): 62976, (4, 4, 4): 64096
Lemma III1266 / Lemma F12, mode tree, Z_81, seed 37
   3000 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 252 of them); largest |TT| = 60640
   largest |TT| by the 3-split of X: (12,): 51744, (10, 2): 43104, (8, 4): 41568, (6, 6): 45920, (8, 2, 2): 60000, (6, 4, 2): 59616, (4, 4, 4): 60640
Lemma III1266 / Lemma F12, mode tree, Z_243, seed 31
   3000 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 282 of them); largest |TT| = 61536
   largest |TT| by the 3-split of X: (12,): 36960, (10, 2): 42720, (8, 4): 51744, (6, 6): 51744, (8, 2, 2): 60160, (6, 4, 2): 61536, (4, 4, 4): 60640
Lemma III1266 / Lemma F12, mode tree, Z_405, seed 32
   1500 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 118 of them); largest |TT| = 60064
   largest |TT| by the 3-split of X: (12,): 51744, (10, 2): 36960, (8, 4): 51744, (6, 6): 40800, (8, 2, 2): 54880, (6, 4, 2): 60000, (4, 4, 4): 60064
Lemma III1266 / Lemma F12, mode tree, Z_2835, seed 33
   800 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 50 of them); largest |TT| = 60000
   largest |TT| by the 3-split of X: (12,): 36960, (10, 2): 48864, (8, 4): 44640, (6, 6): 40800, (8, 2, 2): 57600, (6, 4, 2): 60000, (4, 4, 4): 57184
Lemma III1266 / Lemma F12, mode treeodd, Z_81, seed 42
   3000 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 150 of them); largest |TT| = 59424
   largest |TT| by the 3-split of X: (12,): 36960, (11, 1): 0, (10, 2): 51744, (9, 3): 36960, (8, 4): 36960, (7, 5): 36960, (6, 6): 43360, (10, 1, 1): 0, (9, 2, 1): 0, (8, 3, 1): 36960, (8, 2, 2): 53568, (7, 4, 1): 36960, (7, 3, 2): 36960, (6, 5, 1): 36960, (6, 4, 2): 59424, (6, 3, 3): 36960, (5, 5, 2): 36960, (5, 4, 3): 36960, (4, 4, 4): 57760
Lemma III1266 / Lemma F12, mode treeodd, Z_243, seed 41
   3000 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 135 of them); largest |TT| = 61440
   largest |TT| by the 3-split of X: (12,): 36960, (11, 1): 36960, (10, 2): 36960, (9, 3): 36960, (8, 4): 51744, (7, 5): 51744, (6, 6): 51744, (10, 1, 1): 0, (9, 2, 1): 0, (8, 3, 1): 36960, (8, 2, 2): 57600, (7, 4, 1): 51744, (7, 3, 2): 36960, (6, 5, 1): 36960, (6, 4, 2): 61440, (6, 3, 3): 36960, (5, 5, 2): 51744, (5, 4, 3): 36960, (4, 4, 4): 61216
Lemma III1266 / Lemma F12, mode treeodd, Z_945, seed 43
   1000 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 42 of them); largest |TT| = 56160
   largest |TT| by the 3-split of X: (12,): 36960, (11, 1): 0, (10, 2): 12096, (9, 3): 36960, (8, 4): 36960, (7, 5): 36960, (6, 6): 43360, (9, 2, 1): 22176, (8, 3, 1): 0, (8, 2, 2): 54880, (7, 4, 1): 22176, (7, 3, 2): 36960, (6, 5, 1): 22176, (6, 4, 2): 56160, (6, 3, 3): 36960, (5, 5, 2): 36960, (5, 4, 3): 36960, (4, 4, 4): 52000
Lemma III1266 / Lemma F12, mode climb, Z_243, seed 34
   3001 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 2414 of them); largest |TT| = 64096
   largest |TT| by the 3-split of X: (5, 4, 3): 0, (4, 4, 4): 64096
Lemma III1266 / Lemma F12, mode climb, Z_1215, seed 35
   1501 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 1117 of them); largest |TT| = 64096
   largest |TT| by the 3-split of X: (5, 4, 3): 0, (4, 4, 4): 64096
Lemma III1266 / Lemma F12, mode climb, Z_8505, seed 36
   601 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 488 of them); largest |TT| = 64096
   largest |TT| by the 3-split of X: (5, 4, 3): 0, (4, 4, 4): 64096
Lemma III1266 / Lemma F12, mode climblow, Z_1215, seed 0
   1501 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 0 of them); largest |TT| = 61408
   largest |TT| by the 3-split of X: (11, 1): 51744, (9, 2, 1): 51744, (8, 3, 1): 51744, (8, 2, 2): 61408, (7, 3, 2): 51744
Lemma III1266 / Lemma F12, mode climblow, Z_1215, seed 1
   1501 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 0 of them); largest |TT| = 59296
   largest |TT| by the 3-split of X: (11, 1): 36960, (9, 2, 1): 36960, (8, 3, 1): 36960, (8, 2, 2): 59296, (7, 3, 2): 36960
Lemma III1266 / Lemma F12, mode climblow, Z_1215, seed 2
   1501 triples; every |TT| <= 64096 ASSERTED (<= 63776 when X is not (4,4,4): ASSERTED; X is (4,4,4) in 912 of them); largest |TT| = 60512
   largest |TT| by the 3-split of X: (11, 1): 52192, (5, 4, 3): 51744, (4, 4, 4): 60512
```

So 64096 is met (X with 3-split (4,4,4)) and nothing above it; (6,4,2) is met at 62976, its number when N′(X) is empty; (8,2,2) is met at 62976, which is 2·400 below its 63776 (the two signings of T12's row (8,2,2) beyond 112 need N′ of two unions of ten elements, and no triple of mine has them); the triples with N′(X) of 8 signings (the kinds lowA, lowB, lowC) stay below: the terms with n′ of the frame are not met in full.

**(3′) Lemma F12 term by term** (`t_f12.py`: the sets 𝒯_A, 𝒯_B, 𝒯_C exactly, and the three bounds of the lemma computed from the data of the three multisets; it ASSERTS each of the three inequalities for each triple, and Fact K (i) for Y and Z):
```
Lemma F12 term by term, mode named, Z_1215, seed 1
   6 triples: |T_A|, |T_B|, |T_C| each at most its bound of Lemma F12: ASSERTED for each (and Fact K (i) for Y and Z)
   triples with T_A, T_B, T_C not empty: 6, 6, 6; with equality in the bound (set not empty): 6, 6, 3; with a level v_Y or v_Z below j_X: 3, of them with N'(X) not empty: 3; largest |TT| = 64096
Lemma F12 term by term, mode tree, Z_243, seed 91
   2000 triples: |T_A|, |T_B|, |T_C| each at most its bound of Lemma F12: ASSERTED for each (and Fact K (i) for Y and Z)
   triples with T_A, T_B, T_C not empty: 339, 320, 1326; with equality in the bound (set not empty): 132, 146, 221; with a level v_Y or v_Z below j_X: 137, of them with N'(X) not empty: 0; largest |TT| = 61440
Lemma F12 term by term, mode tree, Z_2835, seed 94
   500 triples: |T_A|, |T_B|, |T_C| each at most its bound of Lemma F12: ASSERTED for each (and Fact K (i) for Y and Z)
   triples with T_A, T_B, T_C not empty: 77, 82, 317; with equality in the bound (set not empty): 28, 38, 44; with a level v_Y or v_Z below j_X: 37, of them with N'(X) not empty: 0; largest |TT| = 58720
Lemma F12 term by term, mode tree, Z_405, seed 93
   1000 triples: |T_A|, |T_B|, |T_C| each at most its bound of Lemma F12: ASSERTED for each (and Fact K (i) for Y and Z)
   triples with T_A, T_B, T_C not empty: 178, 152, 620; with equality in the bound (set not empty): 76, 72, 120; with a level v_Y or v_Z below j_X: 71, of them with N'(X) not empty: 0; largest |TT| = 60160
Lemma F12 term by term, mode treeodd, Z_243, seed 92
   2000 triples: |T_A|, |T_B|, |T_C| each at most its bound of Lemma F12: ASSERTED for each (and Fact K (i) for Y and Z)
   triples with T_A, T_B, T_C not empty: 127, 106, 365; with equality in the bound (set not empty): 62, 56, 72; with a level v_Y or v_Z below j_X: 114, of them with N'(X) not empty: 0; largest |TT| = 56160
Lemma F12 term by term, mode treeodd, Z_945, seed 95
   500 triples: |T_A|, |T_B|, |T_C| each at most its bound of Lemma F12: ASSERTED for each (and Fact K (i) for Y and Z)
   triples with T_A, T_B, T_C not empty: 34, 34, 92; with equality in the bound (set not empty): 21, 16, 21; with a level v_Y or v_Z below j_X: 38, of them with N'(X) not empty: 0; largest |TT| = 57760
```

**(4) The list of Lemma S1266 (c)** (`ff1266.py`: all triples of vectors with both unions large; it ASSERTS the bound FF + 20·(x_XY + x_XZ) + 4·(n_XY + n_XZ) + NB(s) ≤ 45378 for each, and that the terms u ≠ u′ of FF are 0). The thirteen heavy lists and the last lines (the 57 lists that are not heavy have at most 27432; they are in `ff1266.out`):
```
triples of vectors with both unions large: 73675; lists s: 70
list s | heavy | largest FF | largest bound for |S'|+|N'(B)| = (bound for |S'|) + NB(s) | at k_X, k_Y, k_Z (FF there)
(12, 4, 4, 2, 2)   yes     7200    41128 = 12576 + 28552   ((0, 2, 2, 4, 4), (6, 0, 0, 0, 0), (6, 0, 0, 0, 0)) (FF 7200)
(16, 2, 2, 2, 2)   yes     6640    40056 = 13072 + 26984   ((2, 2, 2, 2, 4), (0, 0, 0, 0, 6), (0, 0, 0, 0, 6)) (FF 6640)
(14, 4, 2, 2, 2)   yes     7088    39824 = 12208 + 27616   ((2, 2, 2, 2, 4), (0, 0, 0, 6, 0), (0, 0, 0, 6, 0)) (FF 7088)
(10, 4, 4, 4, 2)   yes     3840    39144 =  9344 + 29800   ((0, 2, 2, 4, 4), (4, 0, 2, 0, 0), (6, 0, 0, 0, 0)) (FF 3840)
(12, 6, 2, 2, 2)   yes     6750    38982 = 11886 + 27096   ((0, 2, 2, 2, 6), (6, 0, 0, 0, 0), (6, 0, 0, 0, 0)) (FF 6750)
(6, 6, 4, 4, 4)    yes     2048    38608 =  7680 + 30928   ((0, 0, 4, 4, 4), (2, 4, 0, 0, 0), (4, 2, 0, 0, 0)) (FF 2048)
(8, 4, 4, 4, 4)    yes     2048    38464 =  7680 + 30784   ((0, 0, 4, 4, 4), (2, 4, 0, 0, 0), (2, 4, 0, 0, 0)) (FF 2048)
(8, 6, 4, 4, 2)    yes     3072    37640 =  8704 + 28936   ((0, 2, 2, 4, 4), (4, 0, 2, 0, 0), (4, 0, 2, 0, 0)) (FF 3072)
(10, 6, 4, 2, 2)   yes     3840    37432 =  9216 + 28216   ((0, 2, 2, 4, 4), (4, 0, 0, 0, 2), (6, 0, 0, 0, 0)) (FF 3840)
(6, 6, 6, 4, 2)    yes     1920    36416 =  7360 + 29056   ((2, 2, 2, 2, 4), (0, 2, 2, 2, 0), (0, 2, 2, 2, 0)) (FF 1728)
(8, 8, 4, 2, 2)    yes     3200    35720 =  8576 + 27144   ((2, 2, 2, 2, 4), (0, 0, 2, 4, 0), (0, 0, 4, 2, 0)) (FF 3200)
(10, 8, 2, 2, 2)   yes     3600    35672 =  8976 + 26696   ((2, 2, 2, 2, 4), (0, 0, 0, 0, 6), (0, 0, 0, 6, 0)) (FF 3200)
(8, 6, 6, 2, 2)    yes     2880    35512 =  8256 + 27256   ((0, 2, 2, 2, 6), (4, 0, 0, 2, 0), (4, 0, 0, 2, 0)) (FF 2880)
largest FF of all: 7200 at ((0, 2, 2, 4, 4), (6, 0, 0, 0, 0), (6, 0, 0, 0, 0))
ASSERTED: every bound is at most 45378; the terms u != u' are 0
largest bound: 41128; largest bound for |S'| alone: 13072
```

**(5) Lemma S1266 and Theorem R1266, against exact counts on multisets of twelve pairs** (`t_s.py`; for each multiset it ASSERTS: the cover as an equality of sets, Bad \ F_0 = E ∪ S′ ∪ III° ∪ N′(B) (the runs on Z_15, Z_105, Z_75, Z_525, Z_1155, Z_2835 and on the named multisets were made with a stronger assertion, that E is also disjoint from the three other pieces; it held on them, but it is no statement of the text and it is false in general: on a modulus with 9 a signing with three equal class sums can also lie in III°; the first run on Z_8505 stopped at it and was made again; the cover is a union, not a partition; the output of that run says how many signings of E lie in another piece); |E| = 392480; the three inequalities of (a); |N′| ≤ 456 for a union that is not large; with two large unions: B one full group at their level, FF on the rows equal to the formula, |S_X| ≤ FF + 20·(x_XY + x_XZ), at most x_A signings of N′(A) outside the five equal sums, n_A at most its list's number, the bound of (c); |S′| ≤ 13120; |III°| ≤ 64096; |N′(B)| at most N24's number of its list, 17440 if not heavy; the total at most 500624).

All distributions of the twelve pairs over the five classes modulo 5 in which B meets all five classes (the heavy lists), on Z_15, up to the order of the classes and the exchange of Y and Z:

```
Lemma S1266 / Theorem R1266, mode all5, Z_15, seed 0
   distributions up to the order of the classes and the exchange of Y and Z: 732
   732 multisets (heavy: 732; both unions large: 174): every clause ASSERTED for each
   largest |S'| = 7200; largest |S'| + |N'(B)| = 32544; largest |III deg| = 0; largest number outside F_0 = 425024; largest |D| = 0
   largest |N'| of a union that is not large: 0; with both large: most signings of S_X outside FF: 0, most signings of N'(union) outside 'five equal sums': 0, least (bound of (c) for |S'|) - |S'|: 4848
   by list of B at 5 and 'both unions large': multisets, largest |S'|, largest |S'| + |N'(B)|, largest |N'(B)|
      (12, 4, 4, 2, 2)       True      7    7200   32544   25344
      (14, 4, 2, 2, 2)       True      3    7088   31112   24024
      (6, 6, 4, 4, 4)        True     26    2048   30920   28872
      (8, 4, 4, 4, 4)        True     15    2048   30776   28728
      (10, 4, 4, 4, 2)       True     12    3840   30720   26880
      (12, 6, 2, 2, 2)       True      5    6750   30510   23760
      (8, 6, 4, 4, 2)        True     35    3072   29952   26880
      (16, 2, 2, 2, 2)       True      1    6640   29520   22880
      (6, 6, 4, 4, 4)        False    23     256   29128   28872
      (10, 6, 4, 2, 2)       True     17    3840   29040   25200
      (8, 4, 4, 4, 4)        False    14     240   28968   28728
      (6, 6, 6, 4, 2)        True     17    1920   28920   27000
      (8, 8, 4, 2, 2)        True     13    3200   28288   25088
      (8, 6, 6, 2, 2)        True     16    2880   28080   25200
      (6, 6, 6, 4, 2)        False    41     512   27512   27000
      (8, 6, 4, 4, 2)        False   104     512   27392   26880
      (10, 4, 4, 4, 2)       False    38     480   27360   26880
      (10, 8, 2, 2, 2)       True      7    3600   27120   23520
      (12, 4, 4, 2, 2)       False    43     896   26240   25344
      (10, 6, 4, 2, 2)       False    90     960   26160   25200
      (8, 8, 4, 2, 2)        False    50     960   26048   25088
      (8, 6, 6, 2, 2)        False    57     768   25968   25200
      (14, 4, 2, 2, 2)       False    24    1680   25704   24024
      (12, 6, 2, 2, 2)       False    32    1792   25552   23760
      (10, 8, 2, 2, 2)       False    35    1800   25320   23520
      (16, 2, 2, 2, 2)       False     7       0   22880   22880
```

Every third of all distributions on Z_15 (those that miss a class included):
```
Lemma S1266 / Theorem R1266, mode all5, Z_15, seed 0
   distributions up to the order of the classes and the exchange of Y and Z: 1587
   529 multisets (heavy: 256; both unions large: 58): every clause ASSERTED for each
   largest |S'| = 6640; largest |S'| + |N'(B)| = 30776; largest |III deg| = 0; largest number outside F_0 = 423256; largest |D| = 0
   largest |N'| of a union that is not large: 0; with both large: most signings of S_X outside FF: 0, most signings of N'(union) outside 'five equal sums': 0, least (bound of (c) for |S'|) - |S'|: 4848
```

Random multisets of pairs on other moduli (seven out of ten with a heavy list forced at 5; residues modulo the other prime powers digit by digit, from the whole range or from a pool of one to three; modulo the power of 3 the three classes tree-shaped where 9 divides the modulus):
```
Lemma S1266 / Theorem R1266, mode rand, Z_105, seed 51
   300 multisets (heavy: 239; both unions large: 76): every clause ASSERTED for each
   largest |S'| = 3936; largest |S'| + |N'(B)| = 31768; largest |III deg| = 0; largest number outside F_0 = 424168; largest |D| = 0
   largest |N'| of a union that is not large: 32; with both large: most signings of S_X outside FF: 32, most signings of N'(union) outside 'five equal sums': 32, least (bound of (c) for |S'|) - |S'|: 4848
   by list of B at 5 and 'both unions large': multisets, largest |S'|, largest |S'| + |N'(B)|, largest |N'(B)|
Lemma S1266 / Theorem R1266, mode rand, Z_75, seed 52
   300 multisets (heavy: 243; both unions large: 67): every clause ASSERTED for each
   largest |S'| = 3120; largest |S'| + |N'(B)| = 30776; largest |III deg| = 0; largest number outside F_0 = 423256; largest |D| = 0
   largest |N'| of a union that is not large: 256; with both large: most signings of S_X outside FF: 0, most signings of N'(union) outside 'five equal sums': 0, least (bound of (c) for |S'|) - |S'|: 4848
   by list of B at 5 and 'both unions large': multisets, largest |S'|, largest |S'| + |N'(B)|, largest |N'(B)|
Lemma S1266 / Theorem R1266, mode rand, Z_525, seed 53
   150 multisets (heavy: 129; both unions large: 32): every clause ASSERTED for each
   largest |S'| = 3840; largest |S'| + |N'(B)| = 32072; largest |III deg| = 0; largest number outside F_0 = 424344; largest |D| = 0
   largest |N'| of a union that is not large: 128; with both large: most signings of S_X outside FF: 64, most signings of N'(union) outside 'five equal sums': 32, least (bound of (c) for |S'|) - |S'|: 4848
   by list of B at 5 and 'both unions large': multisets, largest |S'|, largest |S'| + |N'(B)|, largest |N'(B)|
Lemma S1266 / Theorem R1266, mode rand, Z_1155, seed 54
   150 multisets (heavy: 125; both unions large: 48): every clause ASSERTED for each
   largest |S'| = 6640; largest |S'| + |N'(B)| = 31624; largest |III deg| = 0; largest number outside F_0 = 424104; largest |D| = 0
   largest |N'| of a union that is not large: 32; with both large: most signings of S_X outside FF: 0, most signings of N'(union) outside 'five equal sums': 32, least (bound of (c) for |S'|) - |S'|: 4848
   by list of B at 5 and 'both unions large': multisets, largest |S'|, largest |S'| + |N'(B)|, largest |N'(B)|
Lemma S1266 / Theorem R1266, mode rand, Z_8505, seed 55
   150 multisets (heavy: 113; both unions large: 25): every clause ASSERTED for each
   largest |S'| = 3200; largest |S'| + |N'(B)| = 32072; largest |III deg| = 57184; largest number outside F_0 = 473400; largest |D| = 0; most signings of E that lie also in III deg: 112, in N'(B): 0
   largest |N'| of a union that is not large: 32; with both large: most signings of S_X outside FF: 0, most signings of N'(union) outside 'five equal sums': 32, least (bound of (c) for |S'|) - |S'|: 4848
   by list of B at 5 and 'both unions large': multisets, largest |S'|, largest |S'| + |N'(B)|, largest |N'(B)|
Lemma S1266 / Theorem R1266, mode rand, Z_2835, seed 56
   150 multisets (heavy: 123; both unions large: 30): every clause ASSERTED for each
   largest |S'| = 3600; largest |S'| + |N'(B)| = 31560; largest |III deg| = 57600; largest number outside F_0 = 476960; largest |D| = 0
   largest |N'| of a union that is not large: 32; with both large: most signings of S_X outside FF: 0, most signings of N'(union) outside 'five equal sums': 0, least (bound of (c) for |S'|) - |S'|: 4848
   by list of B at 5 and 'both unions large': multisets, largest |S'|, largest |S'| + |N'(B)|, largest |N'(B)|
```

**(5′) The same assertions on multisets of SINGLE elements** (`t_s1.py`: all 2^24 signings of B and all 2^18 of each union; of twenty multisets eleven with both unions forced large by vectors k_X, k_Y, k_Z of any parities, four with one union forced large, five free; classes of odd size occur; the outputs say how many of each kind came):
```
Lemma S1266 / Theorem R1266 on SINGLE elements, Z_105, seed 82
   50 multisets (heavy: 6; some class of B modulo the first power of 5 of odd size or not one full group: 44; both unions large: 29): every clause ASSERTED for each
   largest |S'| = 3600; largest |S'| + |N'(B)| = 28800; largest |N'| of a union that is not large: 0; with both large: most signings of S_X outside FF: 0, most signings of N'(union) outside 'five equal sums': 0
Lemma S1266 / Theorem R1266 on SINGLE elements, Z_15, seed 81
   100 multisets (heavy: 8; some class of B modulo the first power of 5 of odd size or not one full group: 92; both unions large: 57): every clause ASSERTED for each
   largest |S'| = 3840; largest |S'| + |N'(B)| = 29496; largest |N'| of a union that is not large: 0; with both large: most signings of S_X outside FF: 0, most signings of N'(union) outside 'five equal sums': 0
Lemma S1266 / Theorem R1266 on SINGLE elements, Z_75, seed 83
   50 multisets (heavy: 3; some class of B modulo the first power of 5 of odd size or not one full group: 47; both unions large: 29): every clause ASSERTED for each
   largest |S'| = 3240; largest |S'| + |N'(B)| = 28872; largest |N'| of a union that is not large: 0; with both large: most signings of S_X outside FF: 0, most signings of N'(union) outside 'five equal sums': 0
```

**(5″) What Lemma S1266 (b), (c) take from T18, on multisets of eighteen elements** (`t_n18.py`: |N′| exactly over all 2^18 signings; it ASSERTS at most 456 for each multiset that is not large, and for a large one the number of its list and at most x_A outside the five equal sums):
```
T18's numbers for eighteen elements, Z_125, seed 64: 3000 multisets: 559 large (each at most the number of its list, and at most x outside 'five equal sums': ASSERTED; most outside: 32), 2441 not large (each |N'| <= 456: ASSERTED)
   largest |N'| of a multiset that is not large: 256, at [2, 21, 21, 41, 46, 46, 51, 51, 52, 56, 56, 66, 66, 81, 81, 86, 86, 116]
   the largest values met among those not large (value: how often): 256: 23, 252: 40, 240: 26, 224: 21, 200: 7, 180: 9, 162: 5, 128: 13
T18's numbers for eighteen elements, Z_175, seed 62: 4000 multisets: 722 large (each at most the number of its list, and at most x outside 'five equal sums': ASSERTED; most outside: 32), 3278 not large (each |N'| <= 456: ASSERTED)
   largest |N'| of a multiset that is not large: 288, at [1, 1, 56, 56, 66, 66, 106, 106, 110, 110, 111, 111, 116, 116, 121, 121, 121, 121]
   the largest values met among those not large (value: how often): 288: 1, 272: 1, 270: 1, 256: 31, 252: 89, 240: 24, 224: 26, 200: 9
T18's numbers for eighteen elements, Z_35, seed 61: 3000 multisets: 626 large (each at most the number of its list, and at most x outside 'five equal sums': ASSERTED; most outside: 32), 2374 not large (each |N'| <= 456: ASSERTED)
   largest |N'| of a multiset that is not large: 32, at [0, 0, 5, 5, 10, 10, 15, 15, 15, 15, 20, 20, 25, 25, 30, 30, 30, 30]
   the largest values met among those not large (value: how often): 32: 19, 30: 2, 0: 2353
T18's numbers for eighteen elements, Z_385, seed 63: 2000 multisets: 446 large (each at most the number of its list, and at most x outside 'five equal sums': ASSERTED; most outside: 32), 1554 not large (each |N'| <= 456: ASSERTED)
   largest |N'| of a multiset that is not large: 32, at [94, 94, 202, 202, 212, 212, 249, 249, 272, 272, 285, 285, 295, 295, 347, 347, 364, 364]
   the largest values met among those not large (value: how often): 32: 14, 30: 3, 0: 1537
```

**(6) From below: the row's best structure, with a second level of 5, of 7, with 11, and with single elements.** The best multiset known (the coordinator's, twelve pairs on Z_8505) and its variants as pairs (`build_v.py` writes them; `t_s.py file` counts them and asserts every clause on them):
```
   the row's best multiset known (the coordinator's search; recount-ends-1.out): |S'| = 7232 (S_X 7232, S_Y 0, S_Z 0, D 0), |N'(B)| = 27392, |III deg| = 64096, n_XY = 512, n_XZ = 512, both large: True, list (12, 4, 4, 2, 2), outside F_0: 491200
   second level of 5: Y u Z (4,2,2,2,2) at 25, the class of four in Y: |S'| = 7232 (S_X 7232, S_Y 0, S_Z 0, D 0), |N'(B)| = 28544, |III deg| = 64096, n_XY = 512, n_XZ = 512, both large: True, list (12, 4, 4, 2, 2), outside F_0: 492352
   second level of 5: Y u Z (4,2,2,2,2) at 25, the class of four one pair of Y and one of Z: |S'| = 7232 (S_X 7232, S_Y 0, S_Z 0, D 0), |N'(B)| = 28544, |III deg| = 64096, n_XY = 512, n_XZ = 512, both large: True, list (12, 4, 4, 2, 2), outside F_0: 492352
   second level of 5: Y u Z (4,2,2,2,2) at 25, and the two fours of X at 5 parted at 25: |S'| = 7232 (S_X 7232, S_Y 0, S_Z 0, D 0), |N'(B)| = 27904, |III deg| = 64096, n_XY = 512, n_XZ = 512, both large: True, list (12, 4, 4, 2, 2), outside F_0: 491712
   second level of 5: Y u Z (4,4,2,2) at 25 (not full): |S'| = 7232 (S_X 7232, S_Y 0, S_Z 0, D 0), |N'(B)| = 27392, |III deg| = 64096, n_XY = 512, n_XZ = 512, both large: True, list (12, 4, 4, 2, 2), outside F_0: 491200
   second level of 5: Y u Z whole, X's fours parted at 25: |S'| = 7232 (S_X 7232, S_Y 0, S_Z 0, D 0), |N'(B)| = 27392, |III deg| = 64096, n_XY = 512, n_XZ = 512, both large: True, list (12, 4, 4, 2, 2), outside F_0: 491200
   second level of 7: all second digits 0 (the multiset itself on Z_59535): |S'| = 7232 (S_X 7232, S_Y 0, S_Z 0, D 0), |N'(B)| = 27392, |III deg| = 64096, n_XY = 512, n_XZ = 512, both large: True, list (12, 4, 4, 2, 2), outside F_0: 491200
   second level of 7: second digits 0..6 in turn: |S'| = 7232 (S_X 7232, S_Y 0, S_Z 0, D 0), |N'(B)| = 27392, |III deg| = 64096, n_XY = 512, n_XZ = 512, both large: True, list (12, 4, 4, 2, 2), outside F_0: 491200
   second level of 7: the classes of four at 7 parted: |S'| = 7232 (S_X 7232, S_Y 0, S_Z 0, D 0), |N'(B)| = 27392, |III deg| = 64096, n_XY = 512, n_XZ = 512, both large: True, list (12, 4, 4, 2, 2), outside F_0: 491200
   second level of 5 as above, and (4,2^10) at 11: the class of four at 11 = two pairs of X in one class modulo 5: |S'| = 7232 (S_X 7232, S_Y 0, S_Z 0, D 0), |N'(B)| = 28552, |III deg| = 64096, n_XY = 512, n_XZ = 512, both large: True, list (12, 4, 4, 2, 2), outside F_0: 492360
   second level of 5 as above, and (4,2^10) at 11: the class of four at 11 = a pair of Y and a pair of Z: |S'| = 7232 (S_X 7232, S_Y 0, S_Z 0, D 0), |N'(B)| = 28552, |III deg| = 64096, n_XY = 512, n_XZ = 512, both large: True, list (12, 4, 4, 2, 2), outside F_0: 492360
   second level of 5 as above, and (4,2^10) at 11: the class of four at 11 = a pair of X and a pair of Y: |S'| = 7232 (S_X 7232, S_Y 0, S_Z 0, D 0), |N'(B)| = 28552, |III deg| = 64096, n_XY = 512, n_XZ = 512, both large: True, list (12, 4, 4, 2, 2), outside F_0: 492360
```

The multiset with 492360 (the first of the three on Z_467775) counted a second time, over all 16777216 signings (`count467775.py`, through `full24.analyse`; it ASSERTS the count and the four pieces):

```
Remark B: Z_467775, 24 elements [6075, 6075, 26004, 26004, 66358, 66358, 140753, 140753, 161352, 161352, 178125, 178125, 295003, 295003, 319551, 319551, 348248, 348248, 360129, 360129, 416018, 416018, 424288, 424288]
   3-tree: modulo 3^1: sizes [12, 6, 6]
   3-tree:   modulo 3^2: sizes [4, 4, 4]
   3-tree:   modulo 3^3: sizes [2, 2, 2]
   3-tree:   modulo 3^4: sizes [2, 2, 2]
   classes modulo 5: [12, 4, 4, 2, 2]
   classes modulo 25: [4, 4, 4, 2, 2, 2, 2, 2, 2]
   classes modulo 7: [4, 4, 4, 4, 4, 2, 2]
   classes modulo 11: [4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
   bad signings: 3196516 of 16777216; first bad at: 1: 2704156, 3: 392480, 5: 25344, 7: 2048, 9: 52000, 11: 8, 15: 7200, 21: 32, 25: 1152, 27: 8640, 81: 3456
   3-split [12, 6, 6]; |T| = 392480, |S'| = 7232, |S| = 7232, |III minus F_0| = 64096, |W| = 64096 (overlap with T: 0, with S: 0), |N'| = 28552; T + S + W + N' = 492360; Bad minus F_0 = 492360
   14 s
Remark B, second count: outside F_0: 492360 (in all 3196516); E 392480, S' 7232, III outside F_0 and N' 64096, N' 28552
ASSERTED: 492360 = 392480 + 7232 + 64096 + 28552
```

With SINGLE elements, over all 16777216 signings (`single24.py`, through the first plan's `full24.analyse`): the pairs with 492352 as a control, then pairs of Y ∪ Z with two different second digits modulo 25 (single25a, single25b), one element of X moved at 25 (single25c), and elements of two pairs exchanged modulo 7 (single7a inside X, single7b between Y and Z):
```
   classes modulo 25: [4, 4, 4, 2, 2, 2, 2, 2, 2]
pairs25: outside F_0: 492352; E 392480, S' 7232, III outside F_0 and N' 64096, N' 28544
   classes modulo 25: [4, 4, 4, 2, 2, 2, 2, 2, 2]
single25a: outside F_0: 492352; E 392480, S' 7232, III outside F_0 and N' 64096, N' 28544
   classes modulo 25: [4, 4, 4, 2, 2, 2, 2, 2, 2]
single25b: outside F_0: 492352; E 392480, S' 7232, III outside F_0 and N' 64096, N' 28544
   classes modulo 25: [4, 4, 3, 2, 2, 2, 2, 2, 2, 1]
single25c: outside F_0: 491200; E 392480, S' 7232, III outside F_0 and N' 64096, N' 27392
   classes modulo 25: [4, 4, 4, 2, 2, 2, 2, 2, 2]
single7a: outside F_0: 492352; E 392480, S' 7232, III outside F_0 and N' 64096, N' 28544
   classes modulo 25: [4, 4, 4, 2, 2, 2, 2, 2, 2]
single7b: outside F_0: 492320; E 392480, S' 7200, III outside F_0 and N' 64096, N' 28544
```

Two walks with single elements from the multiset with 492352 on Z_42525 (`walk24.py`, two seeds: one element moved at a time in its second digit modulo 25 or its residue modulo 7; exact counts; a step kept if the count does not fall):

```
walk24, seed 71, Z_42525: start 492352 outside F_0, pieces (E, S', III outside F_0 and N', N') = (392480, 7232, 64096, 28544)
walk24, seed 71: 81 exact counts, 6 steps kept; largest count 492352 outside F_0 (the start has 492352); end [6075, 6075, 8025, 8025, 8048, 8048, 13371, 13371, 16767, 16767, 19929, 19929, 21143, 21143, 21683, 21683, 26004, 26004, 39853, 39853, 40843, 40843, 41563, 41563] with 492352, pieces (392480, 7232, 64096, 28544)
   counts met (value: how often): 492352: 6, 492320: 1, 492224: 3, 492192: 8, 491968: 4, 491200: 21, 491040: 1, 490272: 35, 489888: 1
walk24, seed 72, Z_42525: start 492352 outside F_0, pieces (E, S', III outside F_0 and N', N') = (392480, 7232, 64096, 28544)
walk24, seed 72: 67 exact counts, 3 steps kept; largest count 492352 outside F_0 (the start has 492352); end [6075, 6075, 8025, 8025, 8048, 8048, 13178, 13178, 16767, 16767, 19929, 19929, 21876, 21876, 22843, 22843, 23833, 23833, 26004, 26004, 33293, 33293, 41563, 41563] with 492352, pieces (392480, 7232, 64096, 28544)
   counts met (value: how often): 492352: 3, 492256: 1, 492240: 2, 492192: 2, 491968: 2, 491200: 24, 490272: 23, 489120: 9
```

**(7) The sums** (`chk1266.py`):

```
every sum asserted
```

Error files (by command: the number of bytes of all `*.err` together): 0.

**Clause by clause: does a program of mine ASSERT it, and is the constant met?** Statement C: asserted on every multiset of (5), (5′), (6) (the cover as an equality of sets; |E| = 392480). Lemma F12: each of its three bounds asserted for each triple (`t_f12.py`; how often a bound is met with equality is in its output), and |𝒯| ≤ 64096 (`t_iii.py`). Lemma L12: every clause asserted (`t_l12.py`); constants met for the 3-splits with even classes as listed in (2), not for those with odd classes. Lemma III1266: the evaluation asserted (`iii1266.py`); 64096 met on triples and on multisets; |III°| ≤ 64096 asserted on every multiset of (5), (5′), (6). Lemma S1266 (a): the three inequalities asserted; (b): 456 asserted for every union that is not large (the largest value met is far below it) and in `t_n18.py`; 13120 asserted, not met; (c): one full group at one level, FF = the formula, |S_X| ≤ FF + 20·(x_XY + x_XZ), x_A, n_A and the bound of the list asserted; FF = 7200 met with |S′| = 7232; 13072 and 41128 not met. Theorem R1266: the total ≤ 500624 asserted; the largest total met is the 492360 of Remark B. The sums: asserted (`chk1266.py`).

**What the tests do not reach.** The bounds 456 and 13120 (no multiset comes near them); N′(X) of 8 signings together with the top of the frame; the 3-splits of X with classes of odd size near their numbers; the sets T, T′ of a union (10,2,2,2,2) inside a multiset of the row (on eighteen elements alone they occur in `t_n18.py` on Z_125, where nothing else can lie outside the five equal sums); moduli with 13 or more; the assertions of Lemma S1266 on single elements on a modulus with 9 (the runs of (5′) have 3 once in the modulus, which is all that S′ and N′(B) depend on; the single elements of (6) on Z_42525 are counted, not held against the lemma).

**Programs in my folder** (by command): build_v.py chk1266.py count467775.py ff1266.py iii1266.py lib1266.py single24.py t_f12.py t_iii.py t_l12.py t_n18.py t_s.py t_s1.py walk24.py ; the run scripts runA.sh runB.sh runC.sh runD.sh runE.sh runEF.sh runF.sh runG.sh ; the helper edits `edit1.py` to `edit9.py` (one-off replacements in my own programs, each asserting that its target occurs once); every output is `NAME.out` with its `NAME.err`.

## 4. What is used from the texts, and whether I read its proof

- **R1066** (`round22/r1066/result.final.md`, the model): I read its parts 0 and 1 (all fourteen statements) and all of its part 2 (the proofs). Used: the proof of Lemma F (written out again as Lemma F12), the proofs of Lemma S1066 (a) and (c) (written out again in Lemma S1266), the form of the evaluation (`iiibound.py`, which I read and from which `iii1266.py` is made), and the statement of Lemma L10 for one number (254 signings of ten elements at one level). Of its parts 3 to 8 I read only parts 6 and 7, late (what its author was least sure of, and what failed). Its Lemma III1066⁺, Fact Q6 and Remark F′ are not used.
- **T12** (`twelve/t12/result.final.md`): Theorem A with its proof (read whole: the nineteen rows; the two columns bound II \ F_0 and III \ F_0 as sets); Lemma N12, the statement (8); of its proof I read the cases of the primes 11 and 5, late, and not the rest.
- **R1264** (`round22/r1264/result.final.md`): Fact II12, statement and proof (read); Fact 5, statement and proof (the proof read after Lemma L12 was written; `t_l12.py five` asserts what I use of it); the proof of Lemma A22, cases (C1), (C2a), (C2b) with the three 3-splits (read: Lemma L12 is that proof's count written as a statement).
- **T18** (`round19/t18/result.final.md`): Lemma K6: statement and proof (read after). Tool 1, Remarks C18′ and N18′: statements only. Lemma C18 (5): the statement and its proof (the paragraph "q = 5": "more than 256 only for the five structures, in each of which the one full group is all of B"). Lemma N18 (a) to (d): the statement, and the proofs of (b), (c), (d) (read after the lemmas were written, to check my reading of the clauses: for the first four lists "the case k > i does not occur", for (10,2,2,2,2) the sets T and T′; (c) is Lemma C18 with 254 + 26 + 8). (Remark N18′ (ii) would give 428 in the place of 456 and 12448 in the place of 13120; it is a remark whose head says that it has no independent reading, and I do not use it.)
- **R1064** (`round20/r1064/result.final.md`): Fact K, statement and proof (read after). **R866** (`round20/r866/result.final.md`): Lemmas L6 and L8, statements, and the proof of Lemma L8 (read whole, for the meaning of "has a level" and for the two levels of (3,3,2)).
- **N24** (`round-n24/n24/result.final.md`): Lemma N24, the statement with (a) to (f) and the table of (b); no proof. Its head says that four numbers of (b) (the lists with a class of twelve or more) rest on its Propositions T24 and P24, a referee's arguments whose heads say who has read them, and that without them (b) has 28584, 27904, 27368, 27126 there: with these the 41128 of Lemma S1266 (c) reads 41160 and four numbers of Theorem R1266 (ii) are larger by 32, 288, 384, 30; (i) and (iii) do not use them (the first sentence, 30928, and "at most 29800 for every list but the first two" stand either way). **H24** (`round24b/h24/result.final.md`): the title and the head of Statement 6; no proof.
- **T22, R886**: the heads of T22's statement of the Rules and R886's Statement C (for the form of Statement C). The Rules' proof is the three lines of my proof of Statement C.
- **The planner's third map** (`round24e/plan24-third.md`): read whole; its numbers for this row (E = 392480, the Rules' 15232, the tree's 64096, 14450, the best multiset's pieces 7232 + 64096 + 27392) are all met by my programs. Its guess "S′ about three quarters of the Rules', 11400" is not what comes out (13120 as a bound, 7232 the largest value counted).
- **Counters, not mine:** `exactn.py` (the exact counter of section 37's reader of the numbers: integer forms) through my `lib1266.py`; the first plan's `lib24.py` (`bad_sets`, `rows_w`: exact sets for pairs) and `full24.py` (`analyse`: all 2^24 signings). I did not check these programs beyond the controls of part 3 (the best multiset known has its 491200 outside F_0, with the four pieces of the planner's table, by `lib24`; `lib24` and `full24` agree on the multisets with 492352 and with 492360).
- **Not used:** round24d (no numbered hypothesis), Z20, U22, U20, T20's Lemma N20, T16's and T14's lemmas, R18b's Lemma F22, N24's Lemma A24: the brief gives them to every role, and this row did not need them, because Lemma S1266 (b) takes a union that is not large at T18's 456 whatever its structure at 5.

## 5. Whose is what

- **The cover (Statement C):** T20's and T22's Rules (R0) and (R4); the form with III° is R1444's, R1264's, R1084's, R1066's. Nothing mine.
- **Lemma F12:** R1066's Lemma F, word for word with twelve for ten (its proof uses nothing of the class of ten but Lemma T). Nothing mine.
- **Lemma L12:** the numbers o\* and m_X ("the plain count with T12's two columns") and the treatment of the three 3-splits (8,2,2), (6,4,2), (7,5) by the levels are **R1264's**, in the proof of its Lemma A22, case (C2b) (which says of itself that it is R1064's proof of its Lemma A with twelve for ten); the fact on five elements is R1264's Fact 5 (T20's by its own word; I had worked it out before I found it there, and the outputs of my program still call it "Fact L5"); the levels of eight are R866's Lemma L8, of six T18's Lemma K6 with R1064's Fact K. The brief's lead says "for a class of twelve no text has three numbers for each 3-split": as a numbered statement none has, but the content stands in R1264's proof. Mine: writing it as a statement with the clauses on α(v) by the level (R1264 counts pairs with one class of six and needs fewer of them); 254 for a class of ten at one level, from R1066's Lemma L10, in the place of the 292 = b(10) of R1264's plain count (with 584 for (10,2) the frame would give 66304; with 508 it gives 62048); a_II from R1264's Fact II12.
- **Lemma III1266:** the number 64096 is the tree's (section 42's `tree3.py`, in the planner's table), and the planner expected the lemma to come out at it. Mine: the evaluation that shows it (`iii1266.py`, made from R1066's `iiibound.py`), that (4,4,4) alone carries it and every other 3-split has at most 63776, and the built triple on Z_81. The multiset with |III°| = 64096 is the coordinator's (the row's best one known).
- **Lemma S1266:** (a) is R1066's Lemma S1066 (a) (the proof of (R4)), with eighteen for sixteen; the scheme "not both unions large / both large, then a list over the triples of vectors with FF" is R1066's Lemma S1066 (b), (c), and `ff1266.py` is made after its `ff66.py` (which I did not open; I wrote the formula from the model's proof). The inputs for eighteen elements are T18's Lemma C18 (5) and Lemma N18 (b), (c), (d). Mine: the reading of these for the row (456 for a union that is not large, x_A = 32 or 64 outside the five equal sums), the remark that the terms u ≠ u′ of FF vanish, and the numbers 13120, 13072, 41128, 44048.
- **Theorem R1266:** the sums are mine; (iii) (only two lists need more than the Rules' S′ once III° is at 64096) is the planner's table read with Lemma III1266: its column "S′ may have, if III is at the tree's number" has the 14450.
- **From below:** the best multiset known (491200 outside F_0) is the coordinator's; the second level of 5 for its class of twelve is N24's T⁺ (the 1152 of its table for (12,4,4,2,2)) and the brief's and the planner's lead ("the second level of 5"); the multisets with 492352 and 492360 are built here by that lead, and counted here.
- I searched the texts named in part 4 for each lemma before calling a part of it mine; I did not search texts that the brief does not name, and I did not open the other roles' folders (P24 is asked "for a class of twelve what T22's Lemma M10 has for ten", which may overlap with Lemma L12).

## 6. What I am least sure of, in the order in which a referee should attack

1. **Lemma S1266 (b): "a union of eighteen elements that is not large has at most 456 signings in N′".** It rests on my reading of three clauses of T18 (I read their proofs after the lemma was written; I did not check them line by line): Lemma C18 (5) ("more than 256 only if the lowest level … is one full group that is all of B, with sizes …"), Lemma N18 (c) (456 if at most 168) and (d) (288 from 169 to 256). The row needs it only where B is one full group (6,6,4,4,4) or (8,4,4,4,4) (Theorem R1266 (iii)), and there it needs 20·n + 4·544 + 4·n ≤ 14450, that is n ≤ 511 for the union that is not large: any bound below 512 for a union that is not large closes the row. My tests do not come near 456 (the largest |N′| of a union that is not large is 256 inside a multiset of the row and 288 among multisets of eighteen elements alone: part 3 (5), (5″)); the brief's warning "a union that misses a class modulo 5^i need not be 5-free" is about exactly these unions, and the lemma avoids it by asking nothing about their structure.
2. **Lemma S1266 (c): N′ of a large union outside the five equal sums (x_A = 32, 64).** My reading of Lemma N18 (b) with Lemma C18 (5): for the first four lists N′(A) ⊂ Pure_i(A) ∪ (a); for (10,2,2,2,2) also T or T′. `t_s.py` asserts x_A on every multiset of pairs with two large unions, `t_s1.py` on single elements, `t_n18.py` on multisets of eighteen elements; the sets T and T′ of a union (10,2,2,2,2) need a second level of 5, which only the runs on Z_75, Z_525, Z_175 and Z_125 have, and the largest number of signings outside the five equal sums that a run met is in its output (part 3).
3. **Lemma L12 (2): the class of eight inside (8,2,2).** The clause "for j_X < v < a_1: α(v) ≤ 280; for v ≥ a_1: α(v) ≤ 4·(24 + c(v))" uses L8's "at most 24 signings of sum 0 are bad at some level ≥ m_C" and that a signing of O(X_8) is bad at one level only. The row does not hang on it tightly: (8,2,2) has 63776 against 64096, and the theorem has 1330 to spare, so (8,2,2) could have 65426.
4. **The evaluation `iii1266.py`:** that seven values of the levels give every order (at most seven levels enter one bound: j_X, two levels of the profile, j_Y, v_Y, j_Z, v_Z), and the three reductions (α), (β), (γ) in the proof of Lemma III1266. The tests on triples (part 3) meet 64096 and nothing above, and the three bounds of Lemma F12, asserted apart, are met with equality in several hundred triples; for the 3-splits with classes of odd size they meet far less than the bound, so there the evaluation is tested only as an inequality.
5. **Lemma L12 (4), (7,5):** it rests on R1264's Fact 5 and on T12's 128; `t_l12.py` asserts its clauses, and the largest values met for (7,5) are far below.
6. **The count from below** is a count, not a theorem (492360 was made by two counters); the two walks with single elements are short (part 3 (6)).
7. **The planner's two points** (what it says a referee should attack first). *"The class of twelve with its eight signings of N′":* they enter the frame only through the terms with n′ (280·n′ when both levels v_Y, v_Z are below j_X, 200·n′ when one is), at most 2240, and every case that has such a term stays at or below 63776 (63328 with both levels below, by hand; the others by the program); the top, (4,4,4) with both levels above j_X, has no such term. *"S′ under the lists with a class of twelve":* if Y ∪ Z is the class of twelve of (12,4,4,2,2), both unions are large with the list (6,4,4,2,2) and FF = 7200: the structure of the best multiset, where the lemma has 12576 and the count is 7232; if X is itself the class of twelve, no union is large, and the lemma has 13120 where the largest |S′| counted without two large unions is 1800. The bound for S′ is loose there, not tight; what could fail is the reading of T18 named in 1 and 2.

## 7. What I tried that failed, and what is not done

**Failed or changed on the way.**
- The first evaluation gave 80000 for (7,5): my profile had put 16 + 56 signings at the level j_X and 128 more at the level ℓ, more than T12's row allows (16 and 128 in all). With the two constraints of Lemma L12 (4) (at most 128 above j_X, at most 56 of them below ℓ) the number is 63200.
- The profiles of (8,2,2) and (6,4,2) first had 394 and 360 for α(j_X) (from T12's rows: 280 + 114, 240 + 120); I replaced them by Fact II12's 508, which is a statement, and no number of the list moved.
- The plain count with b(10) = 292 gives 66304 for (10,2), above 64096; R1066's Lemma L10 (254 at one level) brings it to 62048.
- `t_s.py` first sorted the distributions modulo 5 by going through all orders of the five classes, which took most of two minutes before the first count; replaced by sorting the columns.

- **An assertion of my own test was false, and no statement of the text.** `t_s.py` asserted at first that E is disjoint from S′ ∪ III° ∪ N′(B). It held in every run on a modulus without 9, in the run on Z_2835 and on the named multisets, and stopped the run on Z_8505: a signing with three equal class sums other than 0 can also be bad at a divisor of a higher level of 3 and then lies in III(B) \ F_0 as well (III° is defined without regard to E). The cover is a union and the theorem adds four bounds, so nothing of the text needs the pieces disjoint; that run was made again with the cover asserted as an equality of sets, and by its output up to 112 signings of E lie in III° as well, none in N′(B). (For the multisets of Remark B the four pieces are disjoint: their sizes add up to the count.)

**Not done.**
- **The exact maximum of the row.** It lies between 492360 (counted) and 500624 (proved) outside F_0. The gap of 8264 is in S′ + N′(B): the bound has 13120 + 30928 = 44048 at a structure that I think does not exist (B one full group (6,6,4,4,4) with a union that is not large and has 456 signings in N′), and 41128 for two large unions, where the largest sum counted is 7232 + 28552 = 35784.
- **A bound for S′ near the truth.** In every multiset of pairs with two large unions that I counted, S_X has at most 64 signings outside FF and D is empty (S_Y and S_Z are not printed apart), where the lemma allows 20·(x_XY + x_XZ) + 4·(n_XY + n_XZ), up to 6432; and where not both unions are large the largest |S′| counted is 1800, among the multisets of pairs (part 3 (5)). A lemma on N′ of a union that is not large by its structure at 5 (the like of R1066's Lemma S1066⁺, with what the brief says of "five and five" and of a class of ten) would take thousands off; the row does not need it.
- **The terms with n′ in the frame** (a signing of N′(X) has no level): they do not reach the top (63328 in case (a) against 64096), so I did not carry over R1066's Remark F′ or its Lemma III1066⁺ (which needs a statement like R1064's (U10) for twelve elements).
- **The 3-splits of X with classes of odd size** are tested only far below their bounds (the bounds are T12's columns and products; the tests assert them as inequalities).
- **Single elements from below:** six counts and two short walks from the best structure (part 3 (6)); no search of the row; 11 and a second level of 7 were counted for pairs only (three variants each; the multiset with 492360 was counted a second time over all signings).
- **Lemma S1266 on single elements:** `t_s.py` works on pairs; `t_s1.py` asserts the same clauses on single elements, where the unions have classes of odd size, but only on moduli with 3 once (Z_15, Z_105, Z_75) and on few multisets; on a modulus with 9 the lemma is tested on pairs only.
- No exhaustive run of Lemma L12 or of the triples over a whole modulus (R1066's first referee did Z_243 for ten; my runs are random and built).
- I did not read the proofs of T12's Lemma N12, of N24 and of H24; the proofs of T18's Lemma C18 (5), Lemma N18 (b) to (d) and Lemma K6, of R1064's Fact K and of R1264's Fact 5 I read once, after my lemmas were written, and did not check line by line.

**Process.** All Python ran through the wrapper, one process at a time (the long runs in chains of single runs, `runA.sh` to `runG.sh`, each run under fifteen minutes; while a chain ran I started no other Python). Programs were changed by one-off Python programs through the wrapper (`edit1.py` to `edit9.py`) and, for a few lines, by `sed` (the two assertions on the cover in `t_s.py` and `t_s1.py`, the output line of `t_s.py` that reports the overlap of E, a leftover line in `t_s1.py` and in `t_f12.py`, the numbers of multisets in `runF.sh`, the order of the runs in `runG.sh`, and the shell scripts that put the text together); the parts of the text by rewriting the part files and by `sed`. I listed (not recursively) the folders `round24e/`, `round22/r1066/`, `round24/plan/` and `round20/`, and read in them only what part 4 names (of the model's folder the two programs `iiibound.py` and `lib66.py`; of the plan's folder `rows24.py`, `rows24.out`, `lib24.py`, `full24.py`; besides `twenty-four/exactmulti.py`, which I did not use, `twenty-four/recount-ends-1.out` for the best multiset, and the head of the counter `exactn.py`); I opened no folder of another role, no referee's folder of a round that is not final, and no file whose name begins with `expect` or `score`. Nothing was written outside my folder by a command of mine; four chains ran in the background, and the shell that started them keeps what they print (a clock time each, and for two of them a few lines of an output that is also in the folder) in a log of its own outside the folder.
