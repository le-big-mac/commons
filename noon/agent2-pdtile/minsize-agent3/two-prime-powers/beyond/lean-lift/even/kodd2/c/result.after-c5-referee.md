# Road C: the family's supremum c\* enclosed, the squarefree case of Proposition S as a proof, a rigidity statement, and a search from outside (28 November 2026, a fresh instance; briefs: `../brief-kodd2-COMMON.md`, `../brief-kodd2-c.md`)

**Status.** One instance, in 43 minutes (15:11 to 15:54 UTC by the machine's clock). Read by no person, nothing in Lean, nothing searched in print (no network). **Refereed by one fresh instance on 28 November 2026**, briefed to assume that the text is wrong (its report: `../report-referee-c.md`; its programs: `../referee-c/`). Its verdict, in its words: "I found no gap, no wrong step and no counterexample in C1 to C4. One sentence about the digits of c\* is wrong as written (it appears twice), credits are missing, and two sentences overstate. No decoration above U(L′) was found." The six changes it required are made and listed in the new last section, "Changes after the referee's report" (§9: each with its place, the old wording and the new wording); **the referee read them at a second look and passed the text with two replacements, which are made word for word; it has not read them as made.** Its change 3 is an argument of its own, which nobody had refereed then; I checked it line by line and by exact counts and took it into the text as Statement C5, marked as the referee's. At its second look the referee read C5 and 2.6 line by line as the write-up of its own argument (complete; the numbers recomputed and equal). That is the reading of the argument's author, not of a referee. Since then C5 has been refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made. The text as returned is kept, untouched, as `result.as-returned.md`; the changes were made between 16:33 and 16:41 UTC on 28 November 2026. The text it stands on is `../../kodd/result.final.md` ("the text" below); I read it whole once, and read again, line by line, the proofs of its Lemma T and Lemma X, which my Statement C2 uses. Programs and outputs are in this folder (§8). Every number below is an exact fraction or an enclosure with a proved tail; every decimal was copied, or rounded, from a program's output.

**In one paragraph.** (i) The supremum of Proposition B's family is c\* = 0.6608872609803322459…, enclosed in an interval of length 2.03·10^(−18) with the primes up to 61 and of length 4.95·10^(−22) with the primes up to 73 (Statement C1), by an exact formula: half the expected number of distinct subset sums of the set of flat primes. (ii) Referee B's remark is right as far as I can check it: the squarefree case of Proposition S's proof, written out, needs only Lemma T, Lemma X, the first text's Lemma C and the text's Lemma Y, and gives a bound for each squarefree modulus that is the family's value exactly whenever the modulus has at most three primes from 5 on and the family has no coincidence there, as on Z_105 and Z_1155 (Statement C2, Corollary C3); so on squarefree moduli the supremum of K_other lies in an interval of length less than 3.63·10^(−8) whose lower end is c\*. (iii) On a squarefree modulus, a decoration with K_other ≥ c\* must be of shape (S11), its modulus must be divisible by every prime from 3 to 23, and modulo each prime p from 5 to 23 it must have exactly one element in each nonzero class (Statement C4). (iv) The search found no decoration above the family's value for the squarefree part of its modulus, on non-squarefree moduli either (§7); on Z_75 and Z_147 it ran with caps of 36 and 54 elements by an exact method that lists no signings (the outputs record no sizes reached; the largest decorations they name have 22 and 44 elements). **Not proved here:** (T1), (T2) on non-squarefree moduli, (T3).

## 1. What is claimed

Notation of the text: D a decoration of r elements on Z_L (L odd), V_ε(D), v_d, K_same, K_other; "new at d"; f_p = 2^(−(p−2)); shapes (N), (S11), … of the text's Theorem 2; in shape (S11): b_1, b_2, D_0, L′, L″, D°, D\*, ε\* of Lemma T. Further: for a finite set F of positive integers, **σ(F)** is the number of different subset sums, #{Σ_(p ∈ S) p : S ⊆ F} (σ(∅) = 1). For a finite set 𝒫 of odd primes, D_𝒫 is the decoration of the text's Proposition B (one element in each nonzero class modulo each p ∈ 𝒫, on Z_L, L = ∏𝒫), and P_𝒫(F) = ∏_(p ∈ F) f_p·∏_(p ∈ 𝒫∖F) (1 − f_p) for F ⊆ 𝒫. c\* := sup over all finite 𝒫 of K_other(D_𝒫). For a finite set Q of primes ≥ 5,

 U(Q) := 1/2 + ∏_(p ∈ Q) (1 + f_p) − 1 − (1/2)·Σ over the pairs p < q in Q of f_p·f_q,

and U_∞ := 1/2 + ∏_(p ≥ 5) (1 + f_p) − 1 − corr_S (corr_S as in the text's Proposition S); U(L′) means U of the set of primes of L′.

> **Statement C1 (the family; bears on (T3): this is the number c\* of the brief).** Rests on the text's Proposition B (that is, on the second text's Proposition P and its one-prime lemma) for the description of V_ε(D_𝒫); the rest is proved here.
> (a) K_other(D_𝒫) = (1/2)·Σ over the NONEMPTY F ⊆ 𝒫 of P_𝒫(F)·σ(F), and K_same(D_𝒫) = P_𝒫(∅) + (1/2)·Σ over the nonempty F ⊆ 𝒫 of P_𝒫(F)·σ(F).
> (b) If 𝒫 ⊆ 𝒫′ then K_other(D_𝒫) ≤ K_other(D_𝒫′). So c\* is the limit of K_P := K_other(D_𝒫) for 𝒫 the odd primes up to P, whether or not 3 is required to be in 𝒫.
> (c) For every P ≥ 3: K_P ≤ c\* ≤ K_P + (14/3)·2^(−P).
> (d) With P = 61 (17 primes, exact arithmetic): **0.660887260980332245908305 < c\* < 0.660887260980332247932150.** So c\* = 0.66088726098033224…, the next digit being 5, 6 or 7; with the primes up to 73 (tail 4.95·10^(−22)) c\* = 0.6608872609803322459…, and to twelve places c\* = 0.660887260980. (The primes up to 73, 20 primes, by the same program, `cstar_73.out`: **0.660887260980332245939973 < c\* < 0.660887260980332245940468**; the referee's program gives the same two ends.) Without coincidences the family would have (∏_(p ≥ 3)(1 + f_p) − ∏_(p ≥ 3)(1 − f_p))/2, which lies in [0.66088729513545659026, 0.66088729513545659141]; the loss by coincidences in the limit is 3.415512·10^(−8) (both ends of its enclosure print as 3.415512e-08).
> (e) The sets of flat primes that give equal sums are those containing a set with a vanishing signed sum; the minimal ones all have an even number of primes, at least four; among the primes up to 61 the twelve minimal ones with ∏f_p ≥ 2^(−48) all have four primes, and the first is {3, 5, 11, 13} (3 + 13 = 5 + 11, which is the text's "13 = −3 + 5 + 11" of its §8; ∏f_p = 2^(−24); it accounts for 2.98·10^(−8) of the loss before the factors of the other primes), then {5, 7, 11, 13}, {3, 5, 11, 19}, {3, 7, 13, 17} (`relations.out`).

> **Statement C2 (shape (S11) on a squarefree modulus; bears on (T2) restricted to squarefree moduli; it is the squarefree case of Proposition S, referee B's remark).** Let L be odd and squarefree, 3 | L, L′ = L/3, and let D be a decoration on Z_L with exactly one element ≡ 1 and exactly one ≡ 2 (mod 3). For e | L′, e > 1, put A_e = P(v_e(D°) new at e, v_e(D°) ≢ r mod 2) and B_e = P(v_e(D\*) new at e, v_e(D\*) ≡ r − 1 mod 2) if e | L″, B_e = 0 otherwise. Then
> (a) K_other(D) ≤ 1/2 + Σ_(e | L′, e > 1) (A_e + B_e/2), and A_e·B_e = 0 for every e;
> (b) A_e ≤ ∏_(p | e) f_p and B_e ≤ ∏_(p | e) f_p; and A_e ≤ (1/2)·f_p·f_q if e = pq has exactly two primes;
> (c) **K_other(D) ≤ U(L′) < U_∞, and U_∞ lies in [0.66088729718573642549, 0.66088729718573642694]** (so U_∞ < 0.6608872972, referee B's number).
> Used, not proved here: the text's Lemma T, Lemma X and Lemma Y, and the first text's Lemma C. NOT used: patterns, live levels, (T5), (T6), Lemma E°, Lemma Q, Lemma U, the term H.

> **Corollary C3 (all shapes on squarefree moduli). Rests on the text's Theorem 2 for the shapes other than (S11), which I did not check; or, instead of Theorem 2, on Statement C5 below (the referee's argument, checked by me; refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made), which also extends (b).**
> (a) For every decoration D on a squarefree odd modulus: K_other(D) < 0.6608872972. So the supremum of K_other over squarefree moduli lies in [c\*, U_∞], an interval of length between 3.6205404177·10^(−8) and 3.6205404182·10^(−8).
> (b) If L′ has at most three primes, all ≥ 5, and no signed sum of a nonempty subset of {3} ∪ {primes of L′} vanishes, then U(L′) = K_other(D_𝒫) for 𝒫 = {3} ∪ {primes of L′}: the family is best possible in shape (S11) on Z_(3L′). In particular **the maximum of K_other over ALL decorations on Z_105 is 337/512, and over all decorations on Z_1155 it is 86549/131072** (the other shapes are below 0.656564 by Theorem 2; on Z_15, Z_21, Z_165 the same holds within shape (S11) and over all decorations by C5 (c): 5/8, 17/32, 5137/8192).
> (c) (The common brief's expansion, nearly word for word; here with its numbers.) What separates U_∞ from c\*: the patterns with an even number, four or more, of primes from 5 on, which the bound counts whole and the family half (together 2.05·10^(−9)), and the coincidences (3.4155·10^(−8)).

> **Statement C4 (rigidity on squarefree moduli; bears on (T3) restricted to squarefree moduli). Rests on the text's Theorem 2 for the shape (or, instead, on Statement C5 below); the formula for A_p in its proof, and A_p ≤ f_p, are the second text's Lemma (one prime), part (ii), which is also (c) in the proof of the text's Lemma Q.** Let D be a decoration on a squarefree odd modulus L with K_other(D) > U_∞ − 2^(−23) (for instance K_other(D) ≥ c\*; U_∞ − 2^(−23) < 0.660887178). Then D is of shape (S11); every prime from 3 to 23 divides L; and for each prime p with 5 ≤ p ≤ 23, D has exactly one element in each nonzero class modulo p (all its other elements are ≡ 0 mod p). More generally, for any prime p ≥ 5: if p ∤ L, or if D does not have exactly one element in each nonzero class modulo p, then K_other(D) ≤ U_∞ − f_p/4 (in shape (S11); the shape itself rests on Theorem 2 of the text or on C5).
> So a squarefree decoration that reaches c\* has at least 22 elements and a modulus divisible by 3·5·7·11·13·17·19·23 = 111546435, and has the family's residues at each of these primes separately (one element in each nonzero class, b_1 and b_2 counted; this does not say that D is the family); a search over such decorations was out of reach of the programs used here.

> **Statement C5 (the shapes other than (S11) on squarefree moduli, without Theorem 2; bears on (T2) restricted to squarefree moduli). THE REFEREE'S ARGUMENT (its required change 3), written out here and checked by me line by line (2.6) and by exact counts (§3); refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made.** Let L be odd and squarefree and D any decoration on Z_L. Put X_L := ∏ over the primes p ≥ 5 of L of (1 + f_p) (X_L = 1 when L has no prime ≥ 5). If 3 | L, let n_1, n_2 be the numbers of elements of D that are ≡ 1, 2 (mod 3), and t_3 := c_(n_1+n_2) if n_1 and n_2 are both odd, t_3 := 0 otherwise (c_n := C(n, ⌊n/2⌋)/2^n, as in the text's §2; for even n it is the probability that n independent signs add up to 0: c_2 = 1/2, c_4 = 3/8, c_6 = 5/16). Then
> (a) K_other(D) ≤ t_3 + (3/2)·(X_L − 1) if 3 | L, and K_other(D) ≤ X_L − 1 if 3 ∤ L; and X_L < 1.163035.
> (b) So on a squarefree modulus K_other(D) < 0.619553 in shape (S1n), < 0.557053 in shape (OO), < 0.244553 in the shapes (M0), (M2), (E0), (EE) and when every element is ≡ 0 (mod 3) (when every element is ≡ 0 (mod 3): in fact < 0.163035, after division by 3), and < 0.163035 when 3 ∤ L (the referee's rounded numbers: 0.6196, 0.5571, 0.2446, 0.1631).
> (c) For L = 3L′ squarefree and EVERY decoration D on Z_L: K_other(D) ≤ U(L′), with room of more than 0.0413 unless D is of shape (S11) (where it is C2 (c)). Hence, without the text's Theorem 2: C3 (a) holds; in C3 (b) the family's value is the maximum of K_other over ALL decorations on Z_(3L′), in particular on Z_15, Z_21 and Z_165 (5/8, 17/32, 5137/8192) as well as on Z_105 and Z_1155; and in C4 the shape is (S11), because K_other(D) > U_∞ − 2^(−23) > 0.619553.
> Used: the accounting (the text's (1.1)), the first text's Lemma C with one cell, and the second text's Lemma (one prime) for p = 3. With it, the upper bounds of C3 and C4 rest only on the text's Lemmas T, X, Y, the first text's Lemma C and the one-prime lemma. What C3 and C4 say about the family (the lower end c\* in C3 (a), 'the family attains U(L′)' in C3 (b), 'for instance K_other(D) ≥ c\*' in C4) rests in addition on C1 (a), that is on the text's Proposition B (the second text's Proposition P).

**Search (not a theorem; §7).** No decoration above the family's value for the squarefree part of its modulus was found. Exact counts: (1) by all signings (half of them and the symmetry), climbs in shape (S11) on Z_75, Z_525, Z_735 with at most 13 or 14 elements, in shape (OO) on Z_45, Z_135, Z_225, Z_315 with at most 11 to 13, and one climb over all shapes on Z_105; (2) WITHOUT listing signings, by class sums through Lemma T on Z_75 and on Z_147 (the method checked against all signings on 800 random decorations and five named ones, §3): on Z_75, 1,142,769 evaluations of decorations of shape (S11) in four climbs with caps of 30, 32, 36 and 36 elements, on Z_147, 371,850 evaluations in two climbs with caps of 48 and 54 elements (the largest decorations that the outputs name have 22 and 44 elements), so that the level 2 of the prime 5 or 7 can carry values: none above 5/8 on Z_75 and none above 17/32 on Z_147 (the family's values), and the decorations in which a class modulo p is filled at level 2 stay at or below 37/64 = 0.578 and 1059/2048 = 0.517; one of the climbs on Z_75 had as its objective the bound for the product with the singles of the primes 7 to 61, and met nothing above the family's value of it; (3) products {1, 2} × E × singles for small multisets E on Z_5, Z_7, Z_11, Z_25: none beats the singles (the lists on Z_13, Z_35, Z_49, Z_55 are too short to say anything).

**Not proved.** (T1) and (T2) on non-squarefree moduli (nothing here bounds H or the patterns with a prime of rank 2 or more); (T3) even on squarefree moduli (the 3.62·10^(−8) between c\* and U_∞: Lemma Y for four primes or more, and that the coincidences cannot be avoided).

## 1a. Whose is what (added after the referee's report; from the records)

- **The common brief's** (`../brief-kodd2-COMMON.md`, by the author of the briefs). The road: c\* with a rigorous enclosure and a tail; the squarefree case of Proposition S's proof written out, "or find what is wrong with it"; the search, its moduli and shapes, and "a method that does not list all signings". For the family, given there "as I work it out (check it)": the flat primes with their signs; K_other as the expected number of DIFFERENT sums over the odd-sized sets of flat primes; the value without coincidences, (∏(1 + f_p) − ∏(1 − f_p))/2, and the digits 0.66088726…. And the expansion of the difference between the squarefree bound and the family: "the patterns with an even number (four or more) of primes from 5 on, which the bound counts whole and the family counts half, and the coincidences"; **that is C3 (c), nearly word for word**; mine there are the numbers. The steps (T1), (T2), (T3), and the statements of Roads A and B that Remark R joins.
- **The text's** (`../../kodd/result.final.md`). Proposition B and its description of the family (§8), with its program `below.py`, against whose fractions mine are compared; its sentence "The values grow with every prime added in this table" (C1 (b) proves that) and its first coincidence, "13 = −3 + 5 + 11" (the first set of C1 (e)). Lemma T, Lemma X, Lemma Y, and Proposition S with its proof: the accounting, A_e·B_e = 0, the maximum of A_e and B_e/2, the half weight at two primes. Statement C2 is that proof on a squarefree modulus; the display of Remark R is its display.
- **Referee B of the text** (the text's §13). The bound U_∞ and its number 0.6608872972; that on squarefree moduli Proposition S's proof gives it; and that "For the primes up to 5, up to 7 and up to 11 the proof's number equals the family's value exactly (5/8, 337/512, 86549/131072)". So of C3 (b), the equality U = family for the primes of L′ = {5}, {5, 7}, {5, 7, 11} is referee B's.
- **Referee A of the text** (the text's §13, §14). That the term H looks removable; and, by the text's account of its report, a decoration of 22 elements "in which D\* has a value at rank 2 of the prime 5 while D° has a value at 5": the example of my §7 has the modulus, the size and the two numbers of referee A's: its report has "Built on Z_75 with 22 elements: O_5 = 3125/131072 and B_25 = 1/65536", which are the A_5 and the 2^(−16) of my §7. So that example is referee A's, built again (I did not look at its decoration; mine was built from the conditions).
- **The first text**: "new at d" and Lemma C. **The second text**: Proposition P; its Lemma (one prime), §6 there: "v_p exists iff the signed sums S_x of the classes x ≢ 0 are all equal, to u say; then v_p − v_1 = p·u", and (ii) P(v_p exists, v_p ≢ r) ≤ f_p. So the formula A_p = Σ over odd u of ∏ P_(n_t)(u) and the bound A_p ≤ f_p of my 2.4 are that lemma's (and (c) in the proof of the text's Lemma Q); I derived them again in 2.4 without having looked the lemma up. Its bound (P1) for products (the product objective of §7). **The third text**: the criterion by class sums, (F1), as the text quotes it in its Lemma U; my class-sum evaluators stand on it, I did not read that text, and the evaluators are checked against all signings.
- **The referee of this text** (`../report-referee-c.md`). The argument of Statement C5 (its required change 3) and its numbers; the count by listing signings of the 28-element member on Z_2145 and of three smaller members (§6); the digits of c\* with the primes up to 73, which I then computed with my own program; the note that for L′ = 5·11·13 the bound exceeds the family's value by 2^(−25) (2.3).
- **Mine, as far as I can see** (the referee's list, in its words: "The author's own, as far as I can see: σ(F)/2 through S ↦ S△N, monotonicity, the tail, the enclosure, U(L′) for each modulus, C3 (b), the gap (3/4)·f_p and C4."). In more words: the formula C1 (a), half the expected number of subset sums, through S ↦ S△N; the proof of (b); the tail (c); the enclosure (d) and the list of (e) beyond its first set; U(L′) as a bound for each squarefree modulus and any set of primes, the condition under which it is the family's value, the instances {7}, {5, 11}, {5, 7, 13}, and the maximum over all decorations on Z_105 and Z_1155 (C3 (b) beyond referee B's three instances); the gap (3/4)·f_p and C4; the form of Remark R; the class-sum evaluators, the searches, the programs and tests. What I searched: the text, the four reports of its referees and the common brief, by a command, for "subset sum", "distinct sum", "different sum", "monoton", "grow with every", "symmetric difference"; the only hits are the text's two sentences named above. I did not search the three earlier texts for these; a referee should not take "mine" for more than that.

## 2. Proofs

### 2.1 Statement C1

(a) By the text's §8 (Proposition P and the one-prime lemma of the second text): for a signing of D_𝒫 let F be the set of primes p ∈ 𝒫 whose p − 1 signs are all equal, to e_p say. The primes carry disjoint signs, so the events {p ∈ F} are independent with probabilities 2·2^(−(p−1)) = f_p, and given F the e_p (p ∈ F) are independent and uniform on ±1. V_ε(D_𝒫) = v_1 + { Σ_(p ∈ S) e_p·p : S ⊆ F }. Every p is odd, so Σ_(p ∈ S) e_p·p ≡ #S (mod 2), and v_1 ≡ r: the values of the other parity are the different sums over the S of odd size, and a sum over an odd S never equals a sum over an even S. Let N = {p ∈ F : e_p = −1} and n = Σ_(p ∈ N) p. For S ⊆ F,

 Σ_(p ∈ S) e_p·p + n = Σ_(p ∈ S∖N) p + Σ_(p ∈ N∖S) p = Σ_(p ∈ S△N) p,

and S ↦ S△N is a bijection of the subsets of F with #(S△N) ≡ #S + #N (mod 2). So the number of different sums over the odd S is σ_(1+#N)(F), where σ_0(F), σ_1(F) are the numbers of different subset sums of F over the subsets of even and of odd size; and σ_0(F) + σ_1(F) = σ(F), again because the two kinds have different parities. If F ≠ ∅, #N is even with probability 1/2, so the expected number of values of the other parity given F is (σ_1(F) + σ_0(F))/2 = σ(F)/2; the same for the parity of r. If F = ∅ there is the one value v_1, of the parity of r. Sum over F. ∎

(b) Let 𝒫 ⊆ 𝒫′. A uniform signing of D_𝒫′ gives (F′, e); then (F′ ∩ 𝒫, e restricted to it) has the law of the pair (F, e) of D_𝒫. Every odd subset of F′ ∩ 𝒫 is an odd subset of F′ with the same sum, so the number of different odd sums does not decrease, signing by signing. Hence the supremum over all finite 𝒫 is the limit along the initial segments, and adding 3 to a set never lowers it. ∎

(c) The left inequality is (b). Let P ≥ 3, 𝒫 the odd primes up to P, 𝒫′ ⊇ 𝒫 the odd primes up to P′; F′ the flat set of D_𝒫′, F = F′ ∩ 𝒫, G = F′ ∖ 𝒫 (independent). The odd sums of F′ are the odd sums of F together with the sums over odd S that meet G; of the latter there are at most 2^(#F)·(2^(#G) − 1). So

 K_other(D_𝒫′) − K_P ≤ E 2^(#F) · (E 2^(#G) − 1) = ∏_(p ≤ P) (1 + f_p) · (∏_(P < p ≤ P′) (1 + f_p) − 1).

The first product is below 7/4 (the text's §7: ∏ over all odd primes of (1 + f_p) ≤ (3/2)(9/8)(33/32)·exp(2^(−9)·4/3) < 1.7495). With T := Σ_(p > P) f_p ≤ Σ over odd n ≥ P + 2 of 2^(−(n−2)) = (4/3)·2^(−P) ≤ 1/6, the second factor is at most e^T − 1 ≤ 2T. So the difference is at most (7/4)·2·(4/3)·2^(−P) = (14/3)·2^(−P), for every P′; by (b) this bounds c\* − K_P. ∎

(d) `cstar.py` computes K_P by (a) in integers (common denominator 2^(Σ(p−2)); the weight of F is ∏_(p ∉ F)(2^(p−2) − 1); σ(F) is the number of 1-bits of ∏_(p ∈ F)(1 + x^p) taken as a set of exponents, built by shifts): K_61 = 0.660887260980332245908305934…, and (14/3)·2^(−61) < 2.03·10^(−18). With the primes up to 73 (`cstar_73.out`, the same program with the argument 73): K_73 = 0.660887260980332245939973474…, and (14/3)·2^(−73) < 4.95·10^(−22); the enclosure of U_∞ becomes [0.66088729718573642562, 0.66088729718573642563]. The enclosure of the value without coincidences: with X, Y the products of (1 + f_p), (1 − f_p) over 5 ≤ p ≤ 61 it is between (3/4)X − (1/4)Y and (3/4)X(1 + 2T) − (1/4)Y(1 − T), T = (4/3)·2^(−61). (e) A coincidence is Σ_(p ∈ S) e_p p = Σ_(p ∈ S′) e_p p with S ≠ S′ of one parity, that is a vanishing signed sum over S△S′, which has even size, not 0 and not 2 (two different primes are not equal): at least four primes. The list is `relations.out`. ∎

### 2.2 Statement C2

Let D be as in the statement; L″ = gcd(L′, b_1 − b_2), D° = D mod L′ (r elements on Z_(L′)), D\* = D_0 ∪ {b_1} mod L″ (r − 1 elements) with the signing ε\*.

*Step 0 (Lemma T of the text, with a = 1).* For every signing V_ε(D) = V_ε(D°) ∪ [ε_1 = ε_2]·V_(ε\*)(D\*), and given ε_1 = ε_2 (probability 1/2) ε\* is a uniform signing of D\*. A value v ≢ r of V_ε(D) is in V_ε(D°), where it is of the other parity (D° has r elements), or in V_(ε\*)(D\*), where it has the parity of r − 1, the size of D\*. So K_other(D) ≤ K_other(D°) + (1/2)·K_same(D\*). (I went through the proof of Lemma T again for a squarefree modulus: for d = 3e, with ζ = ω·η, ω of order 3 and η of order e, Q_ε(ζ) = Q_0 + ωQ_1 + ω²Q_2 with Q_x = Σ_(b ≡ x mod 3) ε_b η^b in ℤ[η]; 1 and ω are independent over ℚ(η) because 3 ∤ e, so the sum is −v iff Q_1 = Q_2 = Q_0 + v; Q_1 = ε_1 η^(b_1), Q_2 = ε_2 η^(b_2) are equal iff ε_1 = ε_2 and e | b_1 − b_2, η having odd order; and then Q_0 − ε_1 η^(b_1) = −v says that D\* with ε\* has the value v at e. I found nothing wrong.)

*Step 1 (the accounting for D°; from the definitions, as the text's §1).* Fix a signing. A value v ∈ V_ε(D°) with v ≢ r is not v_1. Let e be the least divisor of L′ with v_e(D°) = v. Then e > 1, and for every prime p | e the value at e/p is not v (e/p < e): v_e is new at e. Different v have different e. So K_other(D°) ≤ Σ_(e | L′, e > 1) A_e.

*Step 2 (the same for D\*).* v_1(D\*) ≡ r − 1 counts once; every other value of the parity of r − 1 is new at the least divisor of L″ at which it is met. So K_same(D\*) ≤ 1 + Σ_(e | L″, e > 1) B_e. With Step 0 and Step 1 this is the inequality of (a).

*Step 3 (A_e·B_e = 0).* Let e | L″, e > 1 (for e ∤ L″, B_e = 0 by definition). If A_e > 0, some signing has a value v_e(D°) with v_e(D°) − r odd; if B_e > 0, some signing has a value v_e(D\*) with v_e(D\*) − (r − 1) even. Lemma X of the text says that whenever D° has a value at e for some signing and D\* has a value at e for some signing, v_e(D°) − r ≡ v_e(D\*) − (r − 1) (mod 2). So not both. (Lemma X's proof, which I reread: by the parity fact the two values differ modulo 2ℤ[ζ] by ζ^(b_1), because modulo e the decoration D° is D\* with one more element at b_2 ≡ b_1; a root of unity ω ≠ 1 of odd order n is not congruent to an integer m modulo 2ℤ[ζ], since the norm of ω − m from ℚ(ω) is ±Φ_n(m), which is odd; so ζ^(b_1) = 1 and the values differ by an odd number. I found nothing wrong.)

*Step 4 (sizes).* Lemma C of the first text, for the decoration D° on Z_(L′) and the divisor e, and for D\* on Z_(L″) and e | L″: P(the value at e is new at e) ≤ 2^(−(k(e)−1))·∏_(p | e) f_p ≤ ∏_(p | e) f_p. So A_e and B_e are at most ∏_(p | e) f_p. If e = pq: the values of D° at pq, p, q are those of the decoration D° mod pq (r elements on Z_(pq)), and "new at pq and of the other parity" is the event of the text's Lemma Y for it: A_e ≤ 2^(−(p+q−3)) = f_p·f_q/2.

*Step 5.* By Step 3, A_e + B_e/2 ≤ max(A_e, B_e/2). By Step 4 this is at most ∏_(p | e) f_p, and at most (1/2)·f_p f_q if e = pq (both A_e and B_e/2 are). Summing over the squarefree e > 1 composed of primes of L′ (every divisor of L′ is one, once): K_other(D) ≤ 1/2 + (∏_(p | L′)(1 + f_p) − 1) − (1/2)·Σ_(p < q | L′) f_p f_q = U(L′).

*U(L′) < U_∞.* For a prime p ∉ Q, U(Q ∪ {p}) − U(Q) = f_p·(∏_(q ∈ Q)(1 + f_q) − (1/2)·Σ_(q ∈ Q) f_q) ≥ f_p·(1 + (1/2)·Σ_(q ∈ Q) f_q) ≥ f_p > 0, and U_∞ is the limit of U over the initial segments of the primes ≥ 5. The enclosure of U_∞ (`cstar.out`): with X the product of (1 + f_p) and e_2 the sum of f_p f_q over the pairs, both over 5 ≤ p ≤ 61, and T = (4/3)·2^(−61): 1/2 + X − 1 − (e_2 + 2·A_5·T + T²)/2 ≤ U_∞ ≤ 1/2 + X(1 + 2T) − 1 − e_2/2. ∎

**What is different from the text's Proposition S.** On a squarefree modulus every divisor e of L′ is its own radical and occurs once, so there is nothing to say about patterns, about several levels of one prime, or about which decoration the ranks are counted in (the text's fact (β) is not needed); for a prime e = p the bound A_p ≤ f_p is Lemma C itself (Lemma Q is not needed). **I found nothing wrong with referee B's remark**, and its number is confirmed (U_∞ < 0.6608872972).

### 2.3 Corollary C3

(a) Divide by 3 as in the text's Theorem 2 (possible at most once, and then the modulus is prime to 3: shape (N), below 0.163462); otherwise the decoration has one of the seven other shapes on its squarefree modulus; shape (S11) is Statement C2 (c), the other shapes are below 0.656564 by the text's Theorem 2. The interval: `cstar.out` (the two ends of U_∞ minus the two ends of c\*).
(b) If L′ has at most three primes, U(L′) = 1/2 + Σ over single primes of f_p + (1/2)·Σ over pairs + the product of the three; the family without coincidences has (3/4)·∏(1 + f_p) − (1/4)·∏(1 − f_p) over the primes of L′, which is the same polynomial (the terms of odd degree whole, those of even degree ≥ 2 half), and by C1 (a) it is the family's value when no signed sum vanishes. `c3.out` has the fractions: 5/8, 17/32, 337/512, 5137/8192, 86549/131072, 345365/524288 for the primes of L′ = {5}, {7}, {5, 7}, {5, 11}, {5, 7, 11}, {5, 7, 13}, equal to the family's values. 337/512 and 86549/131072 are above 0.656564, so on Z_105 and Z_1155 no other shape does better (Theorem 2 of the text; or C5 (c), on every such modulus). The hypothesis on the signed sums is needed (the referee's note, recomputed in `c5num.out`): for the primes of L′ = {5, 11, 13} the bound U exceeds the family's value by 2^(−25), the coincidence 3 + 13 = 5 + 11, so on Z_2145 the family is not shown best.
(c) U_∞ minus the value without coincidences is (1/2)·Σ over the sets of an even number ≥ 4 of primes ≥ 5 of ∏f_p; the numbers are differences of the enclosures in `cstar.out`. ∎

### 2.4 Statement C4

Let D be of shape (S11) on a squarefree L = 3L′, and p ≥ 5 a prime.

*If p ∤ L′:* K_other(D) ≤ U(L′) ≤ U(primes of L′ and p) − f_p ≤ U_∞ − f_p (the increment computed in 2.2).

*If p | L′:* let n_t be the number of elements of D that are ≡ t (mod p), with signed sums S_t, t = 0, …, p − 1. For ζ of order p, Q_ε(ζ) = Σ_t S_t ζ^t is an integer iff S_1 = … = S_(p−1) =: u, and then Q_ε(ζ) = S_0 − u, so v_p = v_1 + p·u (v_1 = −S_0 − (p − 1)u): the value is new and of the other parity iff u is odd. So

 A_p = Σ over odd u of ∏_(t=1)^(p−1) P_(n_t)(u)

(P_n(u) the probability that n signs add up to u; the criterion, v_p − v_1 = p·u and this sum are the second text's Lemma (one prime), and the next bound by f_p is its part (ii)). It is 0 unless every n_t is odd. If every n_t = 1, A_p = 2·2^(−(p−1)) = f_p. If every n_t is odd and not all are 1, some n_s is at least 3; choose t_0 ≠ s; then A_p ≤ c_(n_s)·∏_(t ≠ s, t_0) c_(n_t)·Σ_u P_(n_(t_0))(u) ≤ (3/8)·2^(−(p−3)) = (3/4)·f_p (c_n ≤ 1/2 for n ≥ 1 and c_n ≤ c_3 = 3/8 for odd n ≥ 3; there are p − 3 ≥ 2 classes other than s and t_0). So whenever D does not have exactly one element in each nonzero class modulo p, max(A_p, B_p/2) ≤ (3/4)·f_p (B_p ≤ f_p), and Step 5 of 2.2 with this term gives K_other(D) ≤ U(L′) − f_p/4 ≤ U_∞ − f_p/4.

So if K_other(D) > U_∞ − f_p/4, then p | L and D has exactly one element in each nonzero class modulo p. For p ≤ 23, f_p/4 ≥ 2^(−23); and U_∞ − 2^(−23) < 0.66088729718573642694 − 0.00000011920928955 < 0.660887178 < c\*. A decoration on a squarefree modulus with K_other above 0.656564 is of shape (S11) by the text's Theorem 2, or, by C5 (b), already when K_other ≥ 0.619553 (and then 3 | L). ∎

(For p = 29 the gap f_p/4 = 2^(−29) = 1.9·10^(−9) is smaller than U_∞ − c\*, so the argument stops at 23. The equality case is not unique at the level of whole decorations: b_1 and b_2 may themselves be two of the "singles" of a prime, as in {1, 2, 3, 9} on Z_15, which has K_other = 5/8 with four elements.)

### 2.5 Remark R (the form in which this combines with Roads A and B; conditional, and immediate from the text)

Steps 0 to 3 of 2.2 do not use that the modulus is squarefree: for every odd L and every D of shape (S11), the display in the proof of the text's Proposition S holds,

 K_other(D) ≤ 1/2 + Σ_(p | L′) (O_p + (1/2)·Σ_i B_(p^i)) + Σ over the composite e | L′ of (A_e + B_e/2), with A_e·B_e = 0,

O_p = K_other(D° mod p^b). So **if** (A) O_p + (1/2)·Σ_i B_(p^i) ≤ f_p for every prime p ≥ 5 (Road A's statement), **and** (B) for every squarefree g with two primes or more, all ≥ 5, the sum of A_e + B_e/2 over the e | L′ with radical g is at most ∏_(p | g) f_p, and at most half of that when g has two primes (Road B's statement, in this form), **then** K_other(D) ≤ U(rad L′) < U_∞ < 0.6608872972 for every D of shape (S11), which with the text's Theorem 2 for the other shapes is (T2), and (T1). Statement C2 is the case in which each radical occurs once, where (A) and (B) are Lemma C, Lemma X and Lemma Y. I did not prove (A) or (B) beyond that case. C4's gap (A_p is f_p or at most (3/4)·f_p at a prime of rank 1) is the kind of slack that should pay for a prime that uses a deeper level; I did not carry that out.

### 2.6 Statement C5 (the referee's argument, written out and checked)

Let L be odd and squarefree, D a decoration of r elements on Z_L, and for d | L, d > 1, N_d := P(v_d new at d, v_d ≢ r mod 2).

*Line 1 (the accounting; the text's (1.1), as Step 1 of 2.2).* Fix a signing. A value v ≢ r of V_ε(D) is not v_1; at the least divisor d of L with v_d = v it is new (the value at d/p is not v for any prime p | d), d > 1, and different values have different d. So K_other(D) ≤ Σ_(d | L, d > 1) N_d. Checked: this is the argument of Step 1 with L for L′.

*Line 2 (Lemma C of the first text).* L is squarefree, so d is its own radical, d/rad(d) = 1, and the only cell is the class of 0 modulo 1: k(d) = 1. Lemma C: N_d ≤ P(v_d new at d) ≤ ∏_(p | d) f_p, with f_3 = 1/2. Checked: this is the use of Lemma C in Step 4 of 2.2, now also for divisors with the prime 3.

*Line 3 (d = 3).* Let 3 | L and s_0, s_1, s_2 the signed sums of the classes modulo 3. For ω of order 3, Q_ε(ω) = s_0 + s_1 ω + s_2 ω² = (s_0 − s_2) + (s_1 − s_2)·ω is an integer iff s_1 = s_2 =: u, and then v_3 = v_1 + 3u (the second text's Lemma (one prime) with p = 3; 2.4's computation). The value is new at 3 and of the other parity iff u is odd. s_t ≡ n_t (mod 2), so N_3 = 0 unless n_1 and n_2 are both odd; and then every signing with s_1 = s_2 counts, and P(s_1 = s_2) = P(s_1 − s_2 = 0) = c_(n_1+n_2), s_1 − s_2 being a sum of n_1 + n_2 independent signs. So N_3 = t_3. Checked, and N_3 = t_3 holds exactly in every decoration of the test.

*Line 4 (the sum).* If L = 3L′, the divisors d > 1 of L are 3, the e > 1 dividing L′, and the 3e with e > 1 dividing L′. By lines 1 to 3, K_other(D) ≤ t_3 + Σ_(e > 1) ∏_(p | e) f_p + (1/2)·Σ_(e > 1) ∏_(p | e) f_p = t_3 + (3/2)·(X_L − 1). If 3 ∤ L, K_other(D) ≤ X_L − 1. And X_L ≤ ∏_(p ≥ 5)(1 + f_p), which lies in [1.16303469938667012277, 1.16303469938667012278] (`c5num.out`; the primes up to 73 and the tail of 2.2). This is (a).

*(b).* In shape (S1n), n_1 and n_2 are odd with n_1 + n_2 ≥ 4, so t_3 ≤ c_4 = 3/8 (c_n decreases along the even n). In shape (OO), n_1 + n_2 ≥ 6 and t_3 ≤ c_6 = 5/16. In the shapes (M0), (M2), (E0), (EE), and when every element is ≡ 0 (mod 3), one of n_1, n_2 is even (0 is even), so t_3 = 0. The numbers (`c5num.out`): 3/8 + (3/2)(X − 1) < 0.619552050, 5/16 + (3/2)(X − 1) < 0.557052050, (3/2)(X − 1) < 0.244552050, X − 1 < 0.163034700. (The shapes are those of D itself here; no division by 3 is needed, since the bound holds for every decoration.) When every element is ≡ 0 (mod 3), division gives more: D/3 on Z_(L/3) has the same V_ε for every signing (the text's §4, by the first text's argument that Q_D(ζ) = Q_(D/3)(ζ³) and that ζ ↦ ζ³ maps the L-th roots of unity onto the (L/3)-th), and (a) for the modulus L/3, which is prime to 3, gives K_other(D) ≤ X_L − 1 < 0.163035 (the point of the referee of C5; the equality of the counts of D and D/3 on 600 decorations: `check_c5ref.out`).

*(c).* U(L′) = 1/2 + (X_L − 1) − e_2/2 with e_2 the sum of f_p f_q over the pairs of primes of L′. So U(L′) − 3/8 − (3/2)(X_L − 1) = 1/8 − (X_L − 1)/2 − e_2/2, which is at least its value for all primes ≥ 5, more than 0.041335 (`c5num.out`). A decoration on Z_(3L′) that is not of shape (S11) has t_3 ≤ 3/8 by (b), hence K_other(D) ≤ 3/8 + (3/2)(X_L − 1) < U(L′) − 0.0413; one of shape (S11) has K_other(D) ≤ U(L′) by C2 (c). The three consequences: C3 (a), because U(L′) < U_∞ and, for 3 ∤ L, X_L − 1 < 0.163035; C3 (b), because the family attains U(L′) under its hypothesis; and the shape in C4, because a decoration with K_other(D) > U_∞ − 2^(−23) > 0.619553 has 3 | L (else K_other < 0.163035) and is of no shape but (S11). ∎

**What the check found.** No gap and no wrong number: the referee's four bounds and its 0.04 are roundings of the numbers above. In the shapes (S1n) and (OO) the largest quotients K_other / bound (a) met are 0.9994 and 0.9977 (§3; the program did not record at which decorations; at the largest K_other met in shape (S1n), 1091/2048 on Z_105, the quotient is 0.866). What it leans on that C2 does not: Lemma C at divisors with the prime 3, and the one-prime computation at 3. Neither the text's Theorem 2, nor (T5), (T6), nor the third text enters.

## 3. Tests (programs of mine, from the definitions; exact fractions; no failure in any run)

**The evaluators.** `bf.py`: Q_ε(ζ_d) as the remainder of the signed mask modulo Φ_d for every d | L, the signings with first sign + (the other half by ε ↦ −ε, which maps V_ε to −V_ε and keeps both parities). Its self-check (`bf.out`) reproduces the text's (1, 1/2) for {1, 2} on Z_3, (17/16, 5/8) on Z_15, K_other = 1/32 for {1, 2, 3, 7, 9, 11} on Z_15, (277/256, 337/512) for the twelve elements on Z_105, 8195/16384 for referee A's strict example on Z_105 and 59/128 for its (OO) example on Z_315. `z75.py`: shape (S11) on Z_75 by class sums through Lemma T (no signings listed); against `bf.py` it gives the same (K_same, K_other) on 400 random decorations of at most 12 elements and on three named ones of 6, 17 and 18 elements (`z75_selfcheck.out`, where the label of the second says 18 by a slip of mine; a first form that computed K_other only, `z75_first.py`, agreed on 300 more, output not kept). `z3pp.py`: the same method for Z_(3p²), any prime p ≥ 5; against `bf.py` the same (K_same, K_other) on 150 random decorations on Z_75 and 250 on Z_147, of at most 11 elements, and on one named decoration of 10 and one of 12 elements (`z3pp_selfcheck.out`).

**C1.** `cstar.py` compares the formula (a) with the definition (a loop of mine over all sign vectors and all odd subsets, sets of sums) for the primes up to 5, 7, 11, 13, 17 and for four sets with coincidences, {3, 5, 11, 13}, {5, 7, 11, 13}, {3, 7, 13, 17, 19}, {3, 5, 7, 13, 23}: the same fractions in all nine. Its fractions for the primes up to 11, up to 13 and up to 31 are those of the text's `below.out` (compared by a command, character by character: 86549/131072, 354788671/536870912, and the 40-digit numerator over 2^133). K_same comes out as the text has it (1.0836647198 for the primes up to 31). **Not tested by listing signings by me:** a family member with a coincidence has at least 28 elements; the step from signings to flat sets is the text's Proposition B. (The referee has since counted such a member, see §6.) The enclosure with the primes up to 73 is `cstar_73.out` (the same program; 20 primes, 1,048,576 sets F). The tail (c) and the enclosures are a few lines of arithmetic, checked by hand only.

**C2** (`test_sq.py`; outputs `test_sq_exh.out`, `test_sq_rand.out`, `test_sq_shaped.out`). For each decoration D of shape (S11) on a squarefree modulus, by all signings: Lemma T's identity as an equality of sets, signing by signing; its inequality; at every e | L″ where both D° and D\* have a value for some signing: e | b_1 and the types agree; A_e·B_e = 0, and the stronger form without "new"; A_e ≤ ∏f_p and B_e ≤ ∏f_p; A_e ≤ f_p f_q/2 at two primes; the accounting (a); the bound (c).
- *exh*: every decoration of shape (S11) with up to 8 multiples of 3 beside b_1, b_2 on Z_15 (32,175), up to 5 on Z_21 (38,808), up to 3 on Z_33 (44,044), up to 2 on Z_39 (17,745), up to 1 on Z_105 (44,100): 176,872 decorations, at most 10 elements.
- *rand* (300 s): 34,295 decorations of 2 to 13 elements (at most 11 on Z_1155) on Z_15, 21, 33, 39, 105, 165, 195, 231, 273, 1155: random multiples of 3, nonzero ones, few residues with repetition, multiples of a prime; b_2 ≡ b_1 modulo L′ with probability 0.6.
- *shaped* (300 s): 5,232 decorations of at most 14 elements on Z_15, 21, 33, 39, 105, 165, 195, 231, 1155, 1365: the family's members for subsets of the primes, with b_1 ≡ b_2 ≡ an element of D_0 or a random class, elements moved, doubled or dropped, two singles merged into one element, extras.
- Totals: **216,399 decorations**; 103,492 pairs (D, e | L″); both D° and D\* have a value at e for some signing in 5,321; A_e > 0 in 4,065 pairs and B_e > 0 in 152; A_e = ∏f_p in 1,501 and B_e = ∏f_p in 79; 76,807 pairs with two primes, equality there in none; the accounting (a) held with equality in all 216,399, the bound (c) with equality in 649; Lemma T's inequality was an equality in all. Largest K_other: 337/512 (the family on Z_105).
- **Not reached by these runs:** a positive A_e or B_e at an e with three primes (none in 216,399; the smallest example, the family on Z_1155, has 22 elements, and the referees of the text counted it); equality at two primes ≥ 5.
- *The two-prime step where it bites* (`test_y35.py`, `test_y35.out`; 60 s): 22,121 decorations of 2 to 17 elements on Z_35 and Z_55, among them the structure (II) of the text's Lemma Y (a full row of single elements, a full column of double ones) and changes of it: a new value of the other parity at pq with positive probability in 2,057; largest 1/4096 on Z_35 (bound 1/512) and 1/65536 on Z_55 (bound 1/8192). (Two earlier runs of this program had a generator that produced no positive case, by a mistake of mine in its branches; their outputs are kept under names that say so.)

**C3.** `c3.py`, `c3.out`: U(L′) and the family's value as fractions, equal for the primes of L′ = {5}, {7}, {5, 7}, {5, 11}, {5, 7, 11}, {5, 7, 13}; for {5, 7, 11, 13} the difference is 3.539·10^(−8).

**C5** (`test_ref3.py`, `test_ref3_exh.out`, `test_ref3_rand.out`; all signings). For every decoration, of any shape, on a squarefree modulus: the accounting of line 1; N_d ≤ ∏f_p at every divisor d > 1 (line 2); N_3 = t_3 exactly (line 3); the bound (a); and K_other ≤ U(L′) when 3 | L (c).
- *exh*: every multiset of 1 to 6 elements on Z_15 (54,263), 1 to 4 on Z_21 (12,649), 1 to 3 on Z_33 (7,139) and on Z_35 (8,435), 1 to 2 on Z_105 (5,670): 88,156 decorations.
- *rand* (150 s): 56,069 decorations of at most 14 elements on Z_15, 21, 33, 35, 39, 55, 105, 165, 195, 231, 385, 1155: first layers of 3 of the sizes (3, 3), (1, 3), (3, 5), (1, 5), (3, 0), (5, 0), (2, 1), (2, 3), (2, 2), (4, 0), (1, 1), (0, 0) and the mirrors (3, 1), (5, 3), (0, 3), with random multiples of 3 or with the singles of one or of several primes; on the moduli prime to 3, random residues with or without the singles of a prime.
- Totals: **144,225 decorations**, 605,591 pairs (decoration, divisor d > 1); N_d > 0 in 47,481; N_d equal to the bound of Lemma C in 16,000; in these runs the accounting with equality in all and the bound (a) never with equality (facts about this sample: by the report of the referee of C5, equality in (a) holds for every decoration on Z_3 and for the singles on Z_5 and Z_7, moduli that these runs do not have, and the accounting is strict for its 14-element decoration on Z_165, with K_other = 2343/8192 against Σ N_d = 2344/8192; I recomputed both, `check_c5ref.out`); K_other = U(L′) in 284 (by (c) these can only be of shape (S11); the program did not record their shapes). No failure. By shape, in the random run: (S1n) 8,520 decorations, largest K_other 1091/2048 = 0.5327, largest K_other / bound (a) 0.9994; (OO) 8,514, largest 7/16, quotient 0.9977; (M0) 8,440, (M2) 5,732, (E0) 2,740, (EE) 2,849: largest 45/256 = 0.1758, quotients at most 0.75; every element ≡ 0 (mod 3): 2,604, largest 5/32; 3 ∤ L: 13,854, largest 1/8, quotient 0.9827; (S11) 2,816, largest 337/512.
- The referee's own count, by its report: "it held on 83,784 decorations of all shapes". I have not rerun its programs.
- The referee of C5, by its report (`../report-referee-c5.md`; an evaluator of its own, in integers only; its programs are in `../referee-c5/`): 12,362,736 evaluations of decorations of all shapes on squarefree moduli; in its words, "They are not all different decorations: the two aimed runs repeat part of the exhaustive ones, and random runs can repeat small exhaustive ones." No failure of line 1, of Lemma C at every d > 1, of N_3 = t_3, of (a), of the numbers of (b) by shape, of K_other ≤ U(L′), or of the room of 0.0413 outside (S11). Its exhaustive ranges: every multiset of 0 to 9 elements on Z_15 (1,307,504), of 0 to 7 on Z_21 (1,184,040), of 0 to 6 on Z_33 (3,262,623), of 0 to 4 on Z_105 (5,563,251), of 0 to 14 on Z_3 (680), of 0 to 12 on Z_5 (6,188), of 0 to 9 on Z_7 (11,440), of 0 to 5 on Z_35 (658,008), of 0 to 3 on Z_55 (30,856), of 0 to 2 on Z_385 (74,691). Its two aimed runs: every multiset of 1 to 12 elements from the residues 0, 5, 10, 3, 6, 9, 12 on Z_15 (50,387) and of 1 to 10 from 0, 7, 14 and the multiples of 3 on Z_21 (92,377). Its random runs: Z_1155, at most 12 elements (29,347); Z_195 and Z_165, at most 14 (23,559 and 19,295); Z_105, at most 13 (26,504); Z_39, at most 14 (21,986). Its limits (its section 4): no decoration above 14 elements outside its aimed cases and none above 20; no modulus with a prime above 13; a positive term at a divisor with two primes from 5 on only in its 11 aimed cases (12 decorations of 14 to 20 elements on Z_35 and Z_105, which are not in the total above). I have not rerun its programs.

**C4** (`test_c5.py`, `test_c5.out`; 150 s). The formula A_p = Σ_(u odd) ∏ P_(n_t)(u) against all signings: 27,191 decorations on Z_5, 7, 11, 13, 15, 21, 35, 55, 65, 77, 105, 385 with at most 13 elements, 49,841 pairs (decoration, prime): equal in all; positive in 10,212; singles (A_p = f_p) in 9,068; the largest value met without singles is exactly (3/4)·f_p for p = 3, 5, 7, 11. By the formula alone, over all odd sizes in {1, 3, 5, 7, 9} for p = 5 and 7: singles give f_p, the largest other value is (3/4)·f_p.

## 4. What is used, and whether I read its proof

- **The text** (`../../kodd/result.final.md`): Proposition B's description of V_ε(D_𝒫) (§8), which is the second text's Proposition P (statement and proof read; the proof is ℚ(ξ_1) ∩ ℚ(ξ_2) = ℚ for roots of coprime orders) with the one-prime lemma (the second text's "Lemma (one prime)", its §6; for Z_p I derive what is needed in 2.4: an integer value at p iff the class sums S_1, …, S_(p−1) are equal; I read its statement and proof only after the referee's report, and they are what 2.4 has). In C5 it is used for p = 3, and Lemma C at the divisors 3e as well. **Lemma T** and **Lemma X** (§5; proofs read twice and redone for a squarefree modulus, see Steps 0 and 3). **Lemma Y** (§3; proof read once, not checked line by line; it stands on Steps 1 and 2 of the second text's proof of its Lemma C2, which I did not read). **Theorem 2** for the shapes other than (S11) (statement only; C3, and the word "shape" in C4). The line of §7 that ∏(1 + f_p) < 1.7495 (recomputed: 1.74478). The display in the proof of Proposition S (Remark R).
- **The first text** (`../../kconst/one/result.md`): the definition of "new at d" and **Lemma C** (statement read; proof NOT read). Used with k(e) ≥ 1 only.
- **The second text** (`../../kconst/two/result.md`): Proposition P (above); the parity fact, inside Lemma X.
- Outside facts: 1, ζ, …, ζ^(p−2) is a basis of ℚ(ζ_p) (2.4); c_n ≤ 1/2, and c_n ≤ 3/8 for odd n ≥ 3.
- NOT used: patterns, live levels, ranks, (T5), (T6), Lemma E°, Lemma Q, Lemma U, the term H, the third text.

## 5. What I am least sure of, in the order in which a referee should attack

1. **C2, Step 4**: that Lemma C may be applied to D\* on Z_(L″) with the divisor e and gives the bound for B_e as I define it (uniform signings of D\*), and that the event "new at pq, other parity" for D° is exactly the event of Lemma Y for D° mod pq (non-existence of v_p or v_q counting as "different"). Lemma C's proof I did not read; Lemma Y's I did not check line by line. Tested on 216,399 decorations, but with positive terms only at one or two primes.
2. **C2, Step 3**, and with it Lemma X: the whole constant rests on A_e·B_e = 0. Tested at 5,321 pairs.
3. **C1 (a)**: the bijection S ↦ S△N and "#N is even with probability 1/2 given F ≠ ∅". Tested against the definition on nine sets of primes; the link to signings is Proposition B.
4. **C1 (c)**: the tail; three lines, checked by hand only. If it were wrong by a constant the twelve places would still stand (the terms computed are stable to 10^(−17) from the prime 53 on), but that is not a proof.
5. **C4**: the inequality A_p ≤ (3/4)·f_p (it needs p − 1 ≥ 4 classes), and the use of U_∞ − U(L′) ≥ f_p for a missing prime.
6. **C3 (b)** for Z_105 and Z_1155 rests on Theorem 2 of the text for seven shapes that I did not check.
7. The search (§7) says little beyond Z_75 and Z_147: see §6.
8. **C5** (added after the report; the referee's argument, checked by me; refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made): line 2, Lemma C at a divisor 3e with one cell, giving (1/2)·∏f_p; and line 3. The numbers of (b) and (c) are four lines of `c5num.py`. It should be attacked before item 6, which it replaces if it stands.

## 6. What I tried that failed, and what was not done

- **A proof of (T3) on squarefree moduli.** C4's gap argument stops at the primes: to close the 3.62·10^(−8) one needs (i) Lemma Y for four primes or more (2.05·10^(−9)) and (ii) that every coincidence of the family is forced (3.4155·10^(−8)), which needs the cases of equality of Lemma C at two primes (that B_55 = f_5·f_11 forces the values v_1 ± 5 ± 11) and the joint law of the events at 13 and at 55. (T3) is an equality, so every loss of the family would have to be shown forced, not only the largest one ({3, 5, 11, 13}, which gives 2.98·10^(−8) of the 3.62·10^(−8)). Not done.
- **Climbs by all signings** are weak: 3,404 decorations on Z_525, 7,593 on Z_735, at most 13 elements. They can meet a value at a level of rank 2 only where the classes modulo p cancel in pairs: for instance {5, 10, 15, 20} with the pairs {1, 1}, {2, 2}, {3, 3}, {4, 4} on Z_25 (12 elements) has a new value of the other parity at 25 with probability 1/128, the bound of Lemma C with five cells, and none at 5 (`check_small.out`). A decoration that has BOTH a value of the other parity at the first level of p and a value at a deeper level needs classes of at least p elements (the text's Lemma U, referee A's sketch), about twenty elements for p = 5; only the class-sum climbs on Z_75 and Z_147 reach those. So the climbs by all signings say little about (T2); they confirm that nothing small beats the family.
- **No exact method without listing beyond Z_(3p²).** The class-sum evaluators cover shape (S11) on Z_75 and Z_147 only (two levels of one prime, no second prime). For a second prime I have only the bound (P1) of the second text for the product with singles. Z_375 (level 3 of 5) and non-product decorations on Z_525 with a level 2 of 5 were not searched by an exact method. The climbs are climbs: they are not exhaustive, and decorations with more than 4 or 5 elements in one residue were not visited.
- **Products.** `factor.py` lists small multisets E only: on Z_5 (up to 10 elements), Z_7 (8), Z_11 (10), Z_25 (5) the singles are best (on Z_25 the equal ones are the singles in other residues); on Z_13 (6 elements), Z_35 (4), Z_49 (3), Z_55 (3) the lists are too short to contain the singles and say nothing.
- **A check of C1 by listing signings on a member with a coincidence** (28 elements): not done by me. The referee has since done it, by its report: the 2^28 signings of the member for the primes 3, 5, 11, 13 on Z_2145 "were counted exactly by matching the two halves" (`../referee-c/mitm.py`), K_other = 21058579/33554432 and K_same = 35702817/33554432; formula C1 (a) gives these two fractions (`c5num.out`, `cstar.out`). It also listed every signing of the members for 3, 5, 7; for 3, 5, 11; and for 3, 5, 7, 11. I have not rerun its programs.
- **Shape (OO)**: the climbs found 31/64 at most, below referee B's 1997/4096; by the text's Theorem 2 this shape cannot reach c\* in any case.
- The machine: until the coordinator's limit arrived my runs by all signings used the library's default threads; after it, one thread a process and at most three processes.

## 7. The largest K_other found, by shape and by the squarefree part of the modulus

Exact values. "all signings" means `bf.py` (half the signings and the symmetry); "class sums" means `z75.py` (for Z_147 and the fourth climb on Z_75: `z3pp.py`); "formula" means C1 (a).

| shape | squarefree part | modulus, method, size of the run | largest K_other | the family's value / the bound |
|---|---|---|---|---|
| (S11) | 15 | Z_15, all signings, every decoration with up to 10 elements (32,175) | 5/8 | 5/8 = U({5}) |
| (S11) | 15 | Z_75, all signings, climb, at most 14 elements (25,983) | 5/8 | 5/8; the text's bound 5/8 + h_5 |
| (S11) | 15 | Z_75, class sums, four climbs, at most 30, 32, 36, 36 elements (134,758 + 196,024 + 140,644 + 671,343 evaluations; the second with the product objective) | 5/8; with a class mod 5 filled at level 2 by the multiples of 3: at most 37/64 (one class), 281/512 (two), 2173/4096 (three), 545545/1048576 (four) | 5/8 |
| (S11) | 21 | Z_147, class sums, two climbs, at most 48 and 54 elements (190,358 + 181,492 evaluations) | 17/32; with a class mod 7 filled at level 2 by the multiples of 3: at most 1059/2048 (one class), 66761/131072 (two), 4237179/8388608 (three), down to 0.500875 (six) | 17/32 = U({7}); the text's bound 17/32 + h_7 |
| (S11) | 105 | Z_105, all signings (the runs of §3) | 337/512 (the family) | 337/512 = U({5, 7}) |
| (S11) | 105 | Z_525 and Z_735, all signings, climbs from the family and from random starts, at most 13 elements (3,404 and 7,593) | 337/512 (the family; nothing off the sublattice equals it) | 337/512 |
| (S11) | 1155, 15015, … | formula | 86549/131072, 354788671/536870912, …, c\* = 0.660887260980… in the limit | U({5, 7, 11}) = 86549/131072; U_∞ < 0.6608872972 |
| (OO) | 15 | Z_45 (47,598 decorations, at most 13 elements), Z_135 (76,580; 12), Z_225 (80,428; 11), all signings, climbs | 55/128, 59/128, 59/128 | bound 0.656564 |
| (OO) | 105 | Z_315, all signings, climb, at most 11 elements (114,324) | 31/64 = 0.484375 at [15, 28, 47, 76, 90, 160, 179, 255, 275] | bound 0.656564 |
| all shapes | 105 | Z_105, all signings, one climb from random starts, at most 12 elements (105,497) | (S11) 5/8, (S1n) 17/32 at [15, 48, 59, 61, 67, 100], (OO) 7/16, (M2) 5/32, (M0) 19/128, (E0) 1/8, (EE) 1/8 | by C3 (b) the maximum on Z_105 is 337/512 |

In the product objective (the bound o·s_E + s·o_E of the second text's (P1) for the product of a decoration on Z_75 with the singles of the primes 7 to 61, (s, o) = (K_same, K_other)): the family's value is 0.660887295135 (the value without coincidences), 5,741 of the 196,024 decorations equal it, none exceeds it, and with a class filled at level 2 the largest is 0.6132.

A decoration of the kind for which the text's bound carries the term h_5 (`h_example.out`; class sums): on Z_75, b_1 ≡ b_2 ≡ 4 (mod 25), and as multiples of 3 the fifteen residues of the classes 1, 2, 3 modulo 5, one element ≡ 4, and 5, 10, 15, 20 (22 elements). Here D° has a value of the other parity at 5 (A_5 = 3125/131072) and D\* has a value of the parity of its size at 25 (with probability 2^(−16)). K_other = 549293/1048576 = 0.523847; the part of the prime 5 is K_other − 1/2 = 25005/1048576 = 0.02385, of which 5/1048576 comes from the level 25, against f_5 = 0.125. The term h_5 is nowhere near needed by it. (On Z_75 and Z_147 there are no composite divisors of L′, so the climbs by class sums test (T2) there directly, K_other ≤ 1/2 + f_p, which is what Road A's inequality (A) is for at p = 5 and p = 7 with two levels; they do not test (A) term by term.)

**No decoration with K_other above 0.6608872609 was found, and none above the family's value for the squarefree part of its modulus.**

## 8. Files (all in this folder)

`cstar.py`, `cstar.out` (C1, the enclosures of c\*, of U_∞ and of the value without coincidences); `relations.py`, `relations.out` (the sets with equal sums); `c3.py`, `c3.out` (U against the family); `bf.py`, `bf.out` (values by all signings); `test_sq.py` and `test_sq_exh.out`, `test_sq_rand.out`, `test_sq_shaped.out` (C2); `test_c5.py`, `test_c5.out` (C4); `test_y35.py`, `test_y35.out`, and the two outputs of its faulty first generators; `z75.py`, `z75_first.py`, `z75_selfcheck.out`, `z75_climb_51.out`, `z75_climb_52_prod.out`, `z75_climb_53.out` (class sums on Z_75); `z3pp.py`, `z3pp_selfcheck.out`, `z147_climb_54.out`, `z147_climb_55.out`, `z75_climb_56.out` (the same for Z_(3p²)); `climb.py`, `climb_S11_a.out`, `climb_OO_a.out`, `climb_OO_b.out`, `climb_c.out` (climbs by all signings); `factor.py`, `factor.out` (products); `check_small.out` (the 12-element example of §6 and three counts); `h_example.out` (the 22-element example of §7); `part1.md`, `part2.md` (the two halves of the text AS RETURNED); `result.as-returned.md` (the text as returned, kept by the author of the briefs; not changed); `cstar_73.out` (C1 with the primes up to 73); `c5num.py`, `c5num.out` (the numbers of C5; the member for 3, 5, 11, 13 by formula); `test_ref3.py`, `test_ref3_exh.out`, `test_ref3_rand.out` (C5 by all signings); `edit_after_referee.py` (it made the changes of §9 and wrote §9 from the same strings); `result.md` (this text). Nothing outside this folder was written; nothing is left running; I did not open the files whose names begin with `expect` or `score`, nor the folders of the other two roads.

## 9. Changes after the referee's report

One fresh instance refereed the text as it was returned (`result.as-returned.md`; its report is `../report-referee-c.md`, its programs are in `../referee-c/`). Below is every change made after its report: the place, the old wording, the new wording, and which of its required changes it answers. **The referee read these changes at a second look (see the head).** No statement C1 to C4 was changed in substance: C1 (d) has other digits in one sentence and a second enclosure; C3 and C4 name what they rest on; C4's last sentence claims less. One statement is new: C5, which is the referee's argument.

**Required changes that I did not make:** none.

**The referee's change 3: taken into the text, as its argument.** The choice was between a section of remarks that are not claimed and a statement with its proof. I took it in as Statement C5 with the proof written out (2.6), marked in its head as the referee's argument, checked by me and refereed by nobody, as it then was (since then C5 has been refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made). Why: it is four lines, each of which I could check against something already used here (the accounting and Lemma C with one cell are Steps 1 and 4 of C2's proof; the computation at 3 is 2.4's with p = 3); its numbers came out of my own program as the referee has them; and it held on 144,225 decorations of all shapes by all signings, with N_3 = t_3 exactly in each. C3 and C4 keep their wording and their first support (the text's Theorem 2; by the text's Status, its referee B found that "Theorem 2 holds for the seven shapes other than (S11)"); C5 is named beside it as a second support, so a reader who does not trust an argument that was then unrefereed loses nothing. What C5 adds that was not claimed before: the maxima over all decorations on Z_15, Z_21, Z_165.

**Where each required change went** (the numbers are those of the list below). The referee's change 1 (the digits): 2, 4, 13, 17, and the run `cstar_73.out`. Its change 2 (credits): 5, 7, 8, 12, 15, 19. Its change 3 (its own argument): 6, 8, 10, 14, 16, 18, 19, 20. Its change 4 (caps, not sizes reached): 3, 11. Its change 5 (C4's head and last sentence): 8, 9. Its change 6 (2.03 for 2.1): 2. Beside them: 1, 14, 17, 21, 22 (the status sentences, asked for with the report; facts that the report changes: its note on Z_2145 and its count of the 28-element member, which §3 and §6 said was not done; the list of files).

**1. Head, "Status".** Asked for with the report (the head is to say who refereed what).
Old:
```
Refereed by nobody, read by no person, nothing in Lean, nothing searched in print (no network).
```
New:
```
Read by no person, nothing in Lean, nothing searched in print (no network). **Refereed by one fresh instance on 28 November 2026**, briefed to assume that the text is wrong (its report: `../report-referee-c.md`; its programs: `../referee-c/`). Its verdict, in its words: "I found no gap, no wrong step and no counterexample in C1 to C4. One sentence about the digits of c\* is wrong as written (it appears twice), credits are missing, and two sentences overstate. No decoration above U(L′) was found." The six changes it required are made and listed in the new last section, "Changes after the referee's report" (§9: each with its place, the old wording and the new wording); **the referee has not yet read them.** Its change 3 is an argument of its own, which nobody has refereed; I checked it line by line and by exact counts and took it into the text as Statement C5, marked as the referee's. The text as returned is kept, untouched, as `result.as-returned.md`; the changes were made between 16:33 and 16:41 UTC on 28 November 2026.
```

**2. Head, "In one paragraph", (i).** Referee, required changes 1 and 6.
Old:
```
(i) The supremum of Proposition B's family is c\* = 0.660887260980332246…, enclosed in an interval of length 2.1·10^(−18) (Statement C1), by an exact formula
```
New:
```
(i) The supremum of Proposition B's family is c\* = 0.6608872609803322459…, enclosed in an interval of length 2.03·10^(−18) with the primes up to 61 and of length 4.95·10^(−22) with the primes up to 73 (Statement C1), by an exact formula
```

**3. Head, "In one paragraph", (iv).** Referee, required change 4.
Old:
```
on Z_75 and Z_147 it went up to 36 and 54 elements by an exact method that lists no signings.
```
New:
```
on Z_75 and Z_147 it ran with caps of 36 and 54 elements by an exact method that lists no signings (the outputs record no sizes reached; the largest decorations they name have 22 and 44 elements).
```

**4. §1, Statement C1 (d).** Referee, required change 1 (its words, then my own enclosure with the primes up to 73).
Old:
```
So c\* = 0.660887260980332246… or …247…, and to twelve places c\* = 0.660887260980.
```
New:
```
So c\* = 0.66088726098033224…, the next digit being 5, 6 or 7; with the primes up to 73 (tail 4.95·10^(−22)) c\* = 0.6608872609803322459…, and to twelve places c\* = 0.660887260980. (The primes up to 73, 20 primes, by the same program, `cstar_73.out`: **0.660887260980332245939973 < c\* < 0.660887260980332245940468**; the referee's program gives the same two ends.)
```

**5. §1, Statement C1 (e).** Referee, required change 2 (credit; the first coincidence is in the text).
Old:
```
and the first is {3, 5, 11, 13} (3 + 13 = 5 + 11; ∏f_p = 2^(−24);
```
New:
```
and the first is {3, 5, 11, 13} (3 + 13 = 5 + 11, which is the text's "13 = −3 + 5 + 11" of its §8; ∏f_p = 2^(−24);
```

**6. §1, Corollary C3, its head.** Referee, required change 3.
Old:
```
> **Corollary C3 (all shapes on squarefree moduli). Rests on the text's Theorem 2 for the shapes other than (S11), which I did not check.**
```
New:
```
> **Corollary C3 (all shapes on squarefree moduli). Rests on the text's Theorem 2 for the shapes other than (S11), which I did not check; or, instead of Theorem 2, on Statement C5 below (the referee's argument, checked by me, refereed by nobody), which also extends (b).**
```

**7. §1, Corollary C3 (c).** Referee, required change 2 (credit).
Old:
```
> (c) What separates U_∞ from c\*: the patterns
```
New:
```
> (c) (The common brief's expansion, nearly word for word; here with its numbers.) What separates U_∞ from c\*: the patterns
```

**8. §1, Statement C4, its head.** Referee, required changes 5 and 2.
Old:
```
> **Statement C4 (rigidity on squarefree moduli; bears on (T3) restricted to squarefree moduli).** Let D be
```
New:
```
> **Statement C4 (rigidity on squarefree moduli; bears on (T3) restricted to squarefree moduli). Rests on the text's Theorem 2 for the shape (or, instead, on Statement C5 below); the formula for A_p in its proof, and A_p ≤ f_p, are the second text's Lemma (one prime), part (ii), which is also (c) in the proof of the text's Lemma Q.** Let D be
```

**9. §1, Statement C4, last sentence.** Referee, required change 5 (and its note that the conclusion is about residues only).
Old:
```
and is the family's member at each of these primes separately; no search by listing signings can find one.
```
New:
```
and has the family's residues at each of these primes separately (one element in each nonzero class, b_1 and b_2 counted; this does not say that D is the family); a search over such decorations was out of reach of the programs used here.
```

**10. §1, after Statement C4 (new statement).** Referee, required change 3 (taken into the text as the referee's argument, checked by me; why: see the head of this section).
Old:
```
(nothing; inserted before the line that begins "**Search (not a theorem; §7).** No decoration above")
```
New:
```
> **Statement C5 (the shapes other than (S11) on squarefree moduli, without Theorem 2; bears on (T2) restricted to squarefree moduli). THE REFEREE'S ARGUMENT (its required change 3), written out here and checked by me line by line (2.6) and by exact counts (§3); refereed by nobody.** Let L be odd and squarefree and D any decoration on Z_L. Put X_L := ∏ over the primes p ≥ 5 of L of (1 + f_p). If 3 | L, let n_1, n_2 be the numbers of elements of D that are ≡ 1, 2 (mod 3), and t_3 := c_(n_1+n_2) if n_1 and n_2 are both odd, t_3 := 0 otherwise. Then
> (a) K_other(D) ≤ t_3 + (3/2)·(X_L − 1) if 3 | L, and K_other(D) ≤ X_L − 1 if 3 ∤ L; and X_L < 1.163035.
> (b) So on a squarefree modulus K_other(D) < 0.619553 in shape (S1n), < 0.557053 in shape (OO), < 0.244553 in the shapes (M0), (M2), (E0), (EE) and when every element is ≡ 0 (mod 3), and < 0.163035 when 3 ∤ L (the referee's rounded numbers: 0.6196, 0.5571, 0.2446, 0.1631).
> (c) For L = 3L′ squarefree and EVERY decoration D on Z_L: K_other(D) ≤ U(L′), with room of more than 0.0413 unless D is of shape (S11) (where it is C2 (c)). Hence, without the text's Theorem 2: C3 (a) holds; in C3 (b) the family's value is the maximum of K_other over ALL decorations on Z_(3L′), in particular on Z_15, Z_21 and Z_165 (5/8, 17/32, 5137/8192) as well as on Z_105 and Z_1155; and in C4 the shape is (S11), because K_other(D) > U_∞ − 2^(−23) > 0.619553.
> Used: the accounting (the text's (1.1)), the first text's Lemma C with one cell, and the second text's Lemma (one prime) for p = 3. With it, C3 and C4 rest only on the text's Lemmas T, X, Y, the first text's Lemma C and the one-prime lemma.
```

**11. §1, "Search", (2).** Referee, required change 4 (the same wording in the second place where it stood).
Old:
```
in four climbs with up to 30, 32, 36 and 36 elements, on Z_147, 371,850 evaluations in two climbs with up to 48 and 54 elements, so that
```
New:
```
in four climbs with caps of 30, 32, 36 and 36 elements, on Z_147, 371,850 evaluations in two climbs with caps of 48 and 54 elements (the largest decorations that the outputs name have 22 and 44 elements), so that
```

**12. Before §2 (new section 1a).** Referee, required change 2.
Old:
```
(nothing; inserted before the line that begins "## 2. Proofs")
```
New:
```
## 1a. Whose is what (added after the referee's report; from the records)

- **The common brief's** (`../brief-kodd2-COMMON.md`, by the author of the briefs). The road: c\* with a rigorous enclosure and a tail; the squarefree case of Proposition S's proof written out, "or find what is wrong with it"; the search, its moduli and shapes, and "a method that does not list all signings". For the family, given there "as I work it out (check it)": the flat primes with their signs; K_other as the expected number of DIFFERENT sums over the odd-sized sets of flat primes; the value without coincidences, (∏(1 + f_p) − ∏(1 − f_p))/2, and the digits 0.66088726…. And the expansion of the difference between the squarefree bound and the family: "the patterns with an even number (four or more) of primes from 5 on, which the bound counts whole and the family counts half, and the coincidences"; **that is C3 (c), nearly word for word**; mine there are the numbers. The steps (T1), (T2), (T3), and the statements of Roads A and B that Remark R joins.
- **The text's** (`../../kodd/result.final.md`). Proposition B and its description of the family (§8), with its program `below.py`, against whose fractions mine are compared; its sentence "The values grow with every prime added in this table" (C1 (b) proves that) and its first coincidence, "13 = −3 + 5 + 11" (the first set of C1 (e)). Lemma T, Lemma X, Lemma Y, and Proposition S with its proof: the accounting, A_e·B_e = 0, the maximum of A_e and B_e/2, the half weight at two primes. Statement C2 is that proof on a squarefree modulus; the display of Remark R is its display.
- **Referee B of the text** (the text's §13). The bound U_∞ and its number 0.6608872972; that on squarefree moduli Proposition S's proof gives it; and that "For the primes up to 5, up to 7 and up to 11 the proof's number equals the family's value exactly (5/8, 337/512, 86549/131072)". So of C3 (b), the equality U = family for the primes of L′ = {5}, {5, 7}, {5, 7, 11} is referee B's.
- **Referee A of the text** (the text's §13, §14). That the term H looks removable; and, by the text's account of its report, a decoration of 22 elements "in which D\* has a value at rank 2 of the prime 5 while D° has a value at 5": the example of my §7 is of that kind (I did not look at its decoration; mine was built from the conditions).
- **The first text**: "new at d" and Lemma C. **The second text**: Proposition P; its Lemma (one prime), §6 there: "v_p exists iff the signed sums S_x of the classes x ≢ 0 are all equal, to u say; then v_p − v_1 = p·u", and (ii) P(v_p exists, v_p ≢ r) ≤ f_p. So the formula A_p = Σ over odd u of ∏ P_(n_t)(u) and the bound A_p ≤ f_p of my 2.4 are that lemma's (and (c) in the proof of the text's Lemma Q); I derived them again in 2.4 without having looked the lemma up. Its bound (P1) for products (the product objective of §7). **The third text**: the criterion by class sums, (F1), as the text quotes it in its Lemma U; my class-sum evaluators stand on it, I did not read that text, and the evaluators are checked against all signings.
- **The referee of this text** (`../report-referee-c.md`). The argument of Statement C5 (its required change 3) and its numbers; the count by listing signings of the 28-element member on Z_2145 and of three smaller members (§6); the digits of c\* with the primes up to 73, which I then computed with my own program; the note that for L′ = 5·11·13 the bound exceeds the family's value by 2^(−25) (2.3).
- **Mine, as far as I can see** (the referee's list, in its words: "The author's own, as far as I can see: σ(F)/2 through S ↦ S△N, monotonicity, the tail, the enclosure, U(L′) for each modulus, C3 (b), the gap (3/4)·f_p and C4."). In more words: the formula C1 (a), half the expected number of subset sums, through S ↦ S△N; the proof of (b); the tail (c); the enclosure (d) and the list of (e) beyond its first set; U(L′) as a bound for each squarefree modulus and any set of primes, the condition under which it is the family's value, the instances {7}, {5, 11}, {5, 7, 13}, and the maximum over all decorations on Z_105 and Z_1155 (C3 (b) beyond referee B's three instances); the gap (3/4)·f_p and C4; the form of Remark R; the class-sum evaluators, the searches, the programs and tests. What I searched: the text, the four reports of its referees and the common brief, by a command, for "subset sum", "distinct sum", "different sum", "monoton", "grow with every", "symmetric difference"; the only hits are the text's two sentences named above. I did not search the three earlier texts for these; a referee should not take "mine" for more than that.
```

**13. §2.1 (d).** Referee, required change 1 (my own computation with the primes up to 73).
Old:
```
K_61 = 0.660887260980332245908305934…, and (14/3)·2^(−61) < 2.03·10^(−18).
```
New:
```
K_61 = 0.660887260980332245908305934…, and (14/3)·2^(−61) < 2.03·10^(−18). With the primes up to 73 (`cstar_73.out`, the same program with the argument 73): K_73 = 0.660887260980332245939973474…, and (14/3)·2^(−73) < 4.95·10^(−22); the enclosure of U_∞ becomes [0.66088729718573642562, 0.66088729718573642563].
```

**14. §2.3 (b), at its end.** From the referee's report (its section 3, "Not claimed by the text"); recomputed by me.
Old:
```
337/512 and 86549/131072 are above 0.656564, so on Z_105 and Z_1155 no other shape does better (Theorem 2 of the text).
```
New:
```
337/512 and 86549/131072 are above 0.656564, so on Z_105 and Z_1155 no other shape does better (Theorem 2 of the text; or C5 (c), on every such modulus). The hypothesis on the signed sums is needed (the referee's note, recomputed in `c5num.out`): for the primes of L′ = {5, 11, 13} the bound U exceeds the family's value by 2^(−25), the coincidence 3 + 13 = 5 + 11, so on Z_2145 the family is not shown best.
```

**15. §2.4, the formula for A_p.** Referee, required change 2 (credit).
Old:
```
(P_n(u) the probability that n signs add up to u). It is 0 unless every n_t is odd.
```
New:
```
(P_n(u) the probability that n signs add up to u; the criterion, v_p − v_1 = p·u and this sum are the second text's Lemma (one prime), and the next bound by f_p is its part (ii)). It is 0 unless every n_t is odd.
```

**16. After §2.5 (new section 2.6).** Referee, required change 3 (proof written out and checked).
Old:
```
(nothing; inserted before the line that begins "## 3. Tests (programs of mine, from the definitions; exact f")
```
New:
```
### 2.6 Statement C5 (the referee's argument, written out and checked)

Let L be odd and squarefree, D a decoration of r elements on Z_L, and for d | L, d > 1, N_d := P(v_d new at d, v_d ≢ r mod 2).

*Line 1 (the accounting; the text's (1.1), as Step 1 of 2.2).* Fix a signing. A value v ≢ r of V_ε(D) is not v_1; at the least divisor d of L with v_d = v it is new (the value at d/p is not v for any prime p | d), d > 1, and different values have different d. So K_other(D) ≤ Σ_(d | L, d > 1) N_d. Checked: this is the argument of Step 1 with L for L′.

*Line 2 (Lemma C of the first text).* L is squarefree, so d is its own radical, d/rad(d) = 1, and the only cell is the class of 0 modulo 1: k(d) = 1. Lemma C: N_d ≤ P(v_d new at d) ≤ ∏_(p | d) f_p, with f_3 = 1/2. Checked: this is the use of Lemma C in Step 4 of 2.2, now also for divisors with the prime 3.

*Line 3 (d = 3).* Let 3 | L and s_0, s_1, s_2 the signed sums of the classes modulo 3. For ω of order 3, Q_ε(ω) = s_0 + s_1 ω + s_2 ω² = (s_0 − s_2) + (s_1 − s_2)·ω is an integer iff s_1 = s_2 =: u, and then v_3 = v_1 + 3u (the second text's Lemma (one prime) with p = 3; 2.4's computation). The value is new at 3 and of the other parity iff u is odd. s_t ≡ n_t (mod 2), so N_3 = 0 unless n_1 and n_2 are both odd; and then every signing with s_1 = s_2 counts, and P(s_1 = s_2) = P(s_1 − s_2 = 0) = c_(n_1+n_2), s_1 − s_2 being a sum of n_1 + n_2 independent signs. So N_3 = t_3. Checked, and N_3 = t_3 holds exactly in every decoration of the test.

*Line 4 (the sum).* If L = 3L′, the divisors d > 1 of L are 3, the e > 1 dividing L′, and the 3e with e > 1 dividing L′. By lines 1 to 3, K_other(D) ≤ t_3 + Σ_(e > 1) ∏_(p | e) f_p + (1/2)·Σ_(e > 1) ∏_(p | e) f_p = t_3 + (3/2)·(X_L − 1). If 3 ∤ L, K_other(D) ≤ X_L − 1. And X_L ≤ ∏_(p ≥ 5)(1 + f_p), which lies in [1.16303469938667012277, 1.16303469938667012278] (`c5num.out`; the primes up to 73 and the tail of 2.2). This is (a).

*(b).* In shape (S1n), n_1 and n_2 are odd with n_1 + n_2 ≥ 4, so t_3 ≤ c_4 = 3/8 (c_n decreases along the even n). In shape (OO), n_1 + n_2 ≥ 6 and t_3 ≤ c_6 = 5/16. In the shapes (M0), (M2), (E0), (EE), and when every element is ≡ 0 (mod 3), one of n_1, n_2 is even (0 is even), so t_3 = 0. The numbers (`c5num.out`): 3/8 + (3/2)(X − 1) < 0.619552050, 5/16 + (3/2)(X − 1) < 0.557052050, (3/2)(X − 1) < 0.244552050, X − 1 < 0.163034700. (The shapes are those of D itself here; no division by 3 is needed, since the bound holds for every decoration.)

*(c).* U(L′) = 1/2 + (X_L − 1) − e_2/2 with e_2 the sum of f_p f_q over the pairs of primes of L′. So U(L′) − 3/8 − (3/2)(X_L − 1) = 1/8 − (X_L − 1)/2 − e_2/2, which is at least its value for all primes ≥ 5, more than 0.041335 (`c5num.out`). A decoration on Z_(3L′) that is not of shape (S11) has t_3 ≤ 3/8 by (b), hence K_other(D) ≤ 3/8 + (3/2)(X_L − 1) < U(L′) − 0.0413; one of shape (S11) has K_other(D) ≤ U(L′) by C2 (c). The three consequences: C3 (a), because U(L′) < U_∞ and, for 3 ∤ L, X_L − 1 < 0.163035; C3 (b), because the family attains U(L′) under its hypothesis; and the shape in C4, because a decoration with K_other(D) > U_∞ − 2^(−23) > 0.619553 has 3 | L (else K_other < 0.163035) and is of no shape but (S11). ∎

**What the check found.** No gap and no wrong number: the referee's four bounds and its 0.04 are roundings of the numbers above. In the shapes (S1n) and (OO) the largest quotients K_other / bound (a) met are 0.9994 and 0.9977 (§3; the program did not record at which decorations; at the largest K_other met in shape (S1n), 1091/2048 on Z_105, the quotient is 0.866). What it leans on that C2 does not: Lemma C at divisors with the prime 3, and the one-prime computation at 3. Neither the text's Theorem 2, nor (T5), (T6), nor the third text enters.
```

**17. §3, "C1".** A fact that the referee's report changes (its section 4); the two fractions compared by me.
Old:
```
**Not tested by listing signings:** a family member with a coincidence has at least 28 elements; the step from signings to flat sets is the text's Proposition B.
```
New:
```
**Not tested by listing signings by me:** a family member with a coincidence has at least 28 elements; the step from signings to flat sets is the text's Proposition B. (The referee has since counted such a member, see §6.) The enclosure with the primes up to 73 is `cstar_73.out` (the same program; 20 primes, 1,048,576 sets F).
```

**18. §3, before "C4" (new paragraph).** Referee, required change 3 (the exact counts).
Old:
```
(nothing; inserted before the line that begins "**C4** (`test_c5.py`, `test_c5.out`; 150 s).")
```
New:
```
**C5** (`test_ref3.py`, `test_ref3_exh.out`, `test_ref3_rand.out`; all signings). For every decoration, of any shape, on a squarefree modulus: the accounting of line 1; N_d ≤ ∏f_p at every divisor d > 1 (line 2); N_3 = t_3 exactly (line 3); the bound (a); and K_other ≤ U(L′) when 3 | L (c).
- *exh*: every multiset of 1 to 6 elements on Z_15 (54,263), 1 to 4 on Z_21 (12,649), 1 to 3 on Z_33 (7,139) and on Z_35 (8,435), 1 to 2 on Z_105 (5,670): 88,156 decorations.
- *rand* (150 s): 56,069 decorations of at most 14 elements on Z_15, 21, 33, 35, 39, 55, 105, 165, 195, 231, 385, 1155: first layers of 3 of the sizes (3, 3), (1, 3), (3, 5), (1, 5), (3, 0), (5, 0), (2, 1), (2, 3), (2, 2), (4, 0), (1, 1), (0, 0) and the mirrors (3, 1), (5, 3), (0, 3), with random multiples of 3 or with the singles of one or of several primes; on the moduli prime to 3, random residues with or without the singles of a prime.
- Totals: **144,225 decorations**, 605,591 pairs (decoration, divisor d > 1); N_d > 0 in 47,481; N_d equal to the bound of Lemma C in 16,000; the accounting with equality in all; the bound (a) never with equality; K_other = U(L′) in 284 (by (c) these can only be of shape (S11); the program did not record their shapes). No failure. By shape, in the random run: (S1n) 8,520 decorations, largest K_other 1091/2048 = 0.5327, largest K_other / bound (a) 0.9994; (OO) 8,514, largest 7/16, quotient 0.9977; (M0) 8,440, (M2) 5,732, (E0) 2,740, (EE) 2,849: largest 45/256 = 0.1758, quotients at most 0.75; every element ≡ 0 (mod 3): 2,604, largest 5/32; 3 ∤ L: 13,854, largest 1/8, quotient 0.9827; (S11) 2,816, largest 337/512.
- The referee's own count, by its report: "it held on 83,784 decorations of all shapes". I have not rerun its programs.
```

**19. §4, the text.** Referee, required change 2 (the lemma is named).
Old:
```
with the one-prime lemma (for Z_p I derive what is needed in 2.4: an integer value at p iff the class sums S_1, …, S_(p−1) are equal).
```
New:
```
with the one-prime lemma (the second text's "Lemma (one prime)", its §6; for Z_p I derive what is needed in 2.4: an integer value at p iff the class sums S_1, …, S_(p−1) are equal; I read its statement and proof only after the referee's report, and they are what 2.4 has). In C5 it is used for p = 3, and Lemma C at the divisors 3e as well.
```

**20. §5, new item.** Referee, required change 3 (where a referee should attack it).
Old:
```
7. The search (§7) says little beyond Z_75 and Z_147: see §6.
```
New:
```
7. The search (§7) says little beyond Z_75 and Z_147: see §6.
8. **C5** (added after the report; the referee's argument; refereed by nobody, checked by me alone): line 2, Lemma C at a divisor 3e with one cell, giving (1/2)·∏f_p; and line 3. The numbers of (b) and (c) are four lines of `c5num.py`. It should be attacked before item 6, which it replaces if it stands.
```

**21. §6, the check of C1 on a member with a coincidence.** A fact that the referee's report changes (its section 4).
Old:
```
- **A check of C1 by listing signings on a member with a coincidence** (28 elements): not done.
```
New:
```
- **A check of C1 by listing signings on a member with a coincidence** (28 elements): not done by me. The referee has since done it, by its report: the 2^28 signings of the member for the primes 3, 5, 11, 13 on Z_2145 "were counted exactly by matching the two halves" (`../referee-c/mitm.py`), K_other = 21058579/33554432 and K_same = 35702817/33554432; formula C1 (a) gives these two fractions (`c5num.out`, `cstar.out`). It also listed every signing of the members for 3, 5, 7; for 3, 5, 11; and for 3, 5, 7, 11. I have not rerun its programs.
```

**22. §8, Files.** New files of the changes.
Old:
```
`part1.md`, `part2.md` (the two halves of this text); `result.md` (this text).
```
New:
```
`part1.md`, `part2.md` (the two halves of the text AS RETURNED); `result.as-returned.md` (the text as returned, kept by the author of the briefs; not changed); `cstar_73.out` (C1 with the primes up to 73); `c5num.py`, `c5num.out` (the numbers of C5; the member for 3, 5, 11, 13 by formula); `test_ref3.py`, `test_ref3_exh.out`, `test_ref3_rand.out` (C5 by all signings); `edit_after_referee.py` (it made the changes of §9 and wrote §9 from the same strings); `result.md` (this text).
```

**Changes after the referee's second look** (made at 16:48 UTC on 28 November 2026). The referee read the text as changed above (kept as `result.as-at-second-look.md`); its second report is `../report-referee-c-2.md` ("passed with replacements"). The following was changed, word for word as it gives it, and nothing else. The copies of the earlier wording inside the entries of this section (in the "New" of entries 1 and 12 above) are left as they were: they are the record of the first round.

**R1. §1a, the bullet "Referee A of the text".**
Old:
```
the example of my §7 is of that kind (I did not look at its decoration; mine was built from the conditions).
```
New:
```
the example of my §7 has the modulus, the size and the two numbers of referee A's: its report has "Built on Z_75 with 22 elements: O_5 = 3125/131072 and B_25 = 1/65536", which are the A_5 and the 2^(−16) of my §7. So that example is referee A's, built again (I did not look at its decoration; mine was built from the conditions).
```

**R2a. Head, "Status".**
Old:
```
**the referee has not yet read them.**
```
New:
```
**the referee read them at a second look and passed the text with two replacements, which are made word for word; it has not read them as made.**
```

**R2b. Head, "Status", after "…took it into the text as Statement C5, marked as the referee's.".**
Old:
```
(nothing; added after that sentence)
```
New:
```
At its second look the referee read C5 and 2.6 line by line as the write-up of its own argument (complete; the numbers recomputed and equal). That is the reading of the argument's author, not of a referee: C5 is still refereed by nobody.
```

**R2c. §9, first paragraph.**
Old:
```
**The referee has not read these changes.**
```
New:
```
**The referee read these changes at a second look (see the head).**
```

**Changes after the referee of C5** (made at 18:17 UTC on 28 November 2026). A fresh instance that had not seen the first referee's report refereed Statement C5 and its proof 2.6 as they stood in `result.final.md` (the copy kept by the author of the briefs; not changed); its report is `../report-referee-c5.md`, its programs are in `../referee-c5/`. Its verdict, in its words: "C5 (a): holds as written. I found no gap in lines 1 to 4 and no counterexample." "C5 (b): holds as written. The four numbers are right." "C5 (c): holds, given C2 (c) for shape (S11), which I did not referee." "C3 and C4 claim no more than is proved when C5 stands in for Theorem 2". It required two changes of wording (Q1, Q2 below, made word for word) and recommended four more points; **it has not read these changes.**

Of its recommended points 3 to 6 I took all four, after checking each: point 3 (three places that named Theorem 2 alone: P3a, P3b, P3c; by C5 (b) every shape other than (S11), and every modulus prime to 3, is below 0.619553); point 4 (P4, with the line of proof it needs in 2.6, P4b: the division by 3 is the text's §4, and D and D/3 had the same counts in 600 decorations by all signings); point 5 (P5: its two facts recomputed by all signings: K_other = t_3 for every multiset of 1 to 10 elements on Z_3, the singles on Z_5 and Z_7 give X − 1, and its 14-element decoration on Z_165 has 2343/8192 against 2344/8192); point 6 (P6: the empty product). The checks are `check_c5ref.py`, `check_c5ref.out`.

The status of C5 is changed at every live place that said "refereed by nobody" or its like (T1 to T7): the head (twice), C3's head, C5's own head, §5 item 8, and the paragraph of this section on the first referee's change 3. C4's head, 2.6 and section 1a did not say it and are not changed for it. The copies of the earlier wording inside the entries of this section (the "New" of entries 1, 6, 10, 20 and of R2b above) are left as they were: they are the record of the earlier rounds. Section 8's list of files is not changed; the new files of this round are `check_c5ref.py`, `check_c5ref.out` and `edit_after_c5_referee.py` (it made these changes and wrote this list from the same strings). Nothing else was changed.

**Q1. §1, Statement C5, after "t_3 := 0 otherwise".** Required change 1 of the referee of C5, word for word.
Old:
```
t_3 := 0 otherwise. Then
```
New:
```
t_3 := 0 otherwise (c_n := C(n, ⌊n/2⌋)/2^n, as in the text's §2; for even n it is the probability that n independent signs add up to 0: c_2 = 1/2, c_4 = 3/8, c_6 = 5/16). Then
```

**Q2. §1, Statement C5, its last sentence.** Required change 2 of the referee of C5, word for word.
Old:
```
With it, C3 and C4 rest only on the text's Lemmas T, X, Y, the first text's Lemma C and the one-prime lemma.
```
New:
```
With it, the upper bounds of C3 and C4 rest only on the text's Lemmas T, X, Y, the first text's Lemma C and the one-prime lemma. What C3 and C4 say about the family (the lower end c\* in C3 (a), 'the family attains U(L′)' in C3 (b), 'for instance K_other(D) ≥ c\*' in C4) rests in addition on C1 (a), that is on the text's Proposition B (the second text's Proposition P).
```

**P3a. §1, Statement C4, its closing parenthesis.** Recommended point 3 (its words "or on C5").
Old:
```
(in shape (S11); the shape itself rests on Theorem 2 of the text).
```
New:
```
(in shape (S11); the shape itself rests on Theorem 2 of the text or on C5).
```

**P3b. §2.4, its last sentence.** Recommended point 3 (its words).
Old:
```
is of shape (S11) by the text's Theorem 2 (and then 3 | L). ∎
```
New:
```
is of shape (S11) by the text's Theorem 2, or, by C5 (b), already when K_other ≥ 0.619553 (and then 3 | L). ∎
```

**P3c. §1, Corollary C3 (b), its parenthesis.** Recommended point 3 (its words).
Old:
```
on Z_15, Z_21, Z_165 the same holds within shape (S11): 5/8, 17/32, 5137/8192).
```
New:
```
on Z_15, Z_21, Z_165 the same holds within shape (S11) and over all decorations by C5 (c): 5/8, 17/32, 5137/8192).
```

**P4. §1, Statement C5 (b).** Recommended point 4 (its words).
Old:
```
(EE) and when every element is ≡ 0 (mod 3), and < 0.163035 when 3 ∤ L
```
New:
```
(EE) and when every element is ≡ 0 (mod 3) (when every element is ≡ 0 (mod 3): in fact < 0.163035, after division by 3), and < 0.163035 when 3 ∤ L
```

**P4b. §2.6, (b), at its end.** Recommended point 4 (the line of proof that the new clause of (b) needs).
Old:
```
(The shapes are those of D itself here; no division by 3 is needed, since the bound holds for every decoration.)
```
New:
```
(The shapes are those of D itself here; no division by 3 is needed, since the bound holds for every decoration.) When every element is ≡ 0 (mod 3), division gives more: D/3 on Z_(L/3) has the same V_ε for every signing (the text's §4, by the first text's argument that Q_D(ζ) = Q_(D/3)(ζ³) and that ζ ↦ ζ³ maps the L-th roots of unity onto the (L/3)-th), and (a) for the modulus L/3, which is prime to 3, gives K_other(D) ≤ X_L − 1 < 0.163035 (the point of the referee of C5; the equality of the counts of D and D/3 on 600 decorations: `check_c5ref.out`).
```

**P5. §3, "C5", Totals.** Recommended point 5 (its words "in these runs", and its two facts, recomputed).
Old:
```
the accounting with equality in all; the bound (a) never with equality;
```
New:
```
in these runs the accounting with equality in all and the bound (a) never with equality (facts about this sample: by the report of the referee of C5, equality in (a) holds for every decoration on Z_3 and for the singles on Z_5 and Z_7, moduli that these runs do not have, and the accounting is strict for its 14-element decoration on Z_165, with K_other = 2343/8192 against Σ N_d = 2344/8192; I recomputed both, `check_c5ref.out`);
```

**P6. §1, Statement C5, the definition of X_L.** Recommended point 6 (its words).
Old:
```
Put X_L := ∏ over the primes p ≥ 5 of L of (1 + f_p).
```
New:
```
Put X_L := ∏ over the primes p ≥ 5 of L of (1 + f_p) (X_L = 1 when L has no prime ≥ 5).
```

**T1. Head, "Status".** The status of C5 (the sentence was true when written).
Old:
```
Its change 3 is an argument of its own, which nobody has refereed; I checked it
```
New:
```
Its change 3 is an argument of its own, which nobody had refereed then; I checked it
```

**T2. Head, "Status".** The status of C5.
Old:
```
That is the reading of the argument's author, not of a referee: C5 is still refereed by nobody.
```
New:
```
That is the reading of the argument's author, not of a referee. Since then C5 has been refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made.
```

**T3. §1, Corollary C3, its head.** The status of C5.
Old:
```
(the referee's argument, checked by me, refereed by nobody)
```
New:
```
(the referee's argument, checked by me; refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made)
```

**T4. §1, Statement C5, its head.** The status of C5.
Old:
```
and by exact counts (§3); refereed by nobody.**
```
New:
```
and by exact counts (§3); refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made.**
```

**T5. §5, item 8.** The status of C5.
Old:
```
(added after the report; the referee's argument; refereed by nobody, checked by me alone)
```
New:
```
(added after the report; the referee's argument, checked by me; refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made)
```

**T6. §9, the paragraph on the first referee's change 3.** The status of C5 (the paragraph tells what was done then).
Old:
```
checked by me and refereed by nobody. Why:
```
New:
```
checked by me and refereed by nobody, as it then was (since then C5 has been refereed by one fresh instance on 28 November, which had not seen the first referee's report (`../report-referee-c5.md`): it holds as written, with two changes of wording, which are made; that referee did not referee C2 (c), on which C5 (c) leans for the binding shape, and has not read the changes as made). Why:
```

**T7. §9, the same paragraph.** The status of C5.
Old:
```
a reader who does not trust an unrefereed argument loses nothing
```
New:
```
a reader who does not trust an argument that was then unrefereed loses nothing
```

**A1. §3, "C5", after the first referee's count (new item).** What the tests of the referee of C5 add, by its report.
Old:
```
(nothing; added after that item)
```
New:
```
- The referee of C5, by its report (`../report-referee-c5.md`; an evaluator of its own, in integers only; its programs are in `../referee-c5/`): 12,362,736 evaluations of decorations of all shapes on squarefree moduli; in its words, "They are not all different decorations: the two aimed runs repeat part of the exhaustive ones, and random runs can repeat small exhaustive ones." No failure of line 1, of Lemma C at every d > 1, of N_3 = t_3, of (a), of the numbers of (b) by shape, of K_other ≤ U(L′), or of the room of 0.0413 outside (S11). Its exhaustive ranges: every multiset of 0 to 9 elements on Z_15 (1,307,504), of 0 to 7 on Z_21 (1,184,040), of 0 to 6 on Z_33 (3,262,623), of 0 to 4 on Z_105 (5,563,251), of 0 to 14 on Z_3 (680), of 0 to 12 on Z_5 (6,188), of 0 to 9 on Z_7 (11,440), of 0 to 5 on Z_35 (658,008), of 0 to 3 on Z_55 (30,856), of 0 to 2 on Z_385 (74,691). Its two aimed runs: every multiset of 1 to 12 elements from the residues 0, 5, 10, 3, 6, 9, 12 on Z_15 (50,387) and of 1 to 10 from 0, 7, 14 and the multiples of 3 on Z_21 (92,377). Its random runs: Z_1155, at most 12 elements (29,347); Z_195 and Z_165, at most 14 (23,559 and 19,295); Z_105, at most 13 (26,504); Z_39, at most 14 (21,986). Its limits (its section 4): no decoration above 14 elements outside its aimed cases and none above 20; no modulus with a prime above 13; a positive term at a divisor with two primes from 5 on only in its 11 aimed cases (12 decorations of 14 to 20 elements on Z_35 and Z_105, which are not in the total above). I have not rerun its programs.
```
