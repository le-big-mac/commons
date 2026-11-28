# Road A: the prime parts never exceed f_p, deeper levels never raise the bound in shape (S11), and K_odd ≤ 0.6608872972 (28 November 2026, a fresh instance)

**Status.** Found, written and tested by one instance in about an hour. Refereed by two fresh instances (the next paragraph); not in Lean; nothing searched in print (no network). A search in print made for the coordinator after this text was written (by its report, which I have not read) found that Lemma 1 follows in one line from Theorem 1 of Conway and Jones (1976) and from Theorem (2.2) of Lenstra's survey (1979); so Lemma 1 is not new, also outside these texts. The proofs are by hand and short; they stand on the text `../../kodd/result.final.md` ("the text": its Lemma T, the proof of its Proposition S (the accounting, the facts (α), (β), the bounds by rank at prime powers and by pattern at composite divisors, Corollary Y), its Theorem 2 for the other shapes, its Proposition B from below) and on what that text quotes there; the text's Lemma Q and Lemma U are not used by Theorems A and B; Corollaries C, D, E use them through the text's Theorem 2 (§4). Every lemma below was tested by exact counts (§3); no failure. Theorem B with R nonempty was met at 38 prime parts ([CH] of §3); referee A2's runs add 323 whole decorations (repetitions are possible along its climbs), by its report. The main result goes beyond the brief's Road A (it closes (T1) and (T2) if it is right), so a referee should attack Lemma 3 and Theorem B first (§5).

**Refereed.** Two fresh instances refereed the text as returned (`result.as-returned.md`) on 28 November 2026, each told to "assume it is wrong" (the message quoted at the head of each report). Referee A1 had the prime parts: by the title of its report, "Lemma 1, Lemma 2, Lemma 3, Theorem A, fact (α) at prime powers". Its verdict, in its words: "I found no gap, no wrong step, no wrong number and no counterexample in my part. All required changes are to credits and wording; none changes a statement or a constant." (`../report-referee-a1.md`.) Referee A2 had, by the title of its report, "Theorem B, the numbers, Corollaries C, D, E, and an attack from outside". Its verdict, in its words: "I found no gap, no wrong number and no counterexample in my part. Theorem B's bookkeeping is right as written, every number recomputes to the digits given, and no decoration in my runs exceeded SQ(𝒫) on any modulus. The required changes are about what the statements rest on and about credits; none changes a statement or a constant." (`../report-referee-a2.md`.) What each did not read or check is in section 5 of its report; in short, in their words. A1: "Not checked: Proposition S's bound for composite e, Corollary Y, (P2); Theorem B's Ω_p ≤ U·f_p, U, the monotonicity of SQ(𝒫); Corollaries C, D, E; Theorem 2 for the other shapes; Proposition B; C_0."; "The proofs of (T5) and (T6) not read"; the first text's proofs of Lemma C and Lemma E° "read once, not refereed"; "The author's programs: not run."; "Reach of the tests: no p ≥ 11 as the prime of the new case of Lemma 3; no modulus with three primes ≥ 5; exhaustive runs stop at 6 elements on Z_25, 4 on Z_49, 3 on Z_125." A2, not tested: "The new case of Lemma 3 through a composite e in shape (S11): it needs 26 elements."; "Three primes beyond the 42 lifts on Z_5775."; "Primes ≥ 11 on non-squarefree moduli."; "Which patterns occurred: I did not tabulate rank 3 or two primes at rank ≥ 2."; "Theorem B near its constant with R nonempty."; not read: "The author's programs other than the first 60 lines of `anum.py`."; "The proofs of Lemma X (read once), Lemma Y, Corollary Y, Lemma C, Lemma E°, Lemma N, (T5), (T6), Proposition P, Theorem L, and the third text's Theorem 1."; "I did not recheck the text's Theorem 2."; and of Lemmas 1 to 3 and Theorem A, which are the other referee's, and of which it redid by hand Lemma 1's proof and the steps of Lemma 3: "That is one reading, not a refereeing." Referee A1 required four changes and referee A2 eight. All twelve are made, with the offered points that I took after checking them, and listed in §8, "Changes after the referees' reports", each with its place, the old wording, the new wording and the referee. Both referees read the changes at a second look and each passed the text with four replacements, which are made word for word; they have not read the replacements as made. Asked whether Corollary C is proved by the text given the statements that it quotes from the earlier texts, each answered yes in its judgement; what each yes rests on and what each takes as given is in its second report (`../report-referee-a1-2.md`, `../report-referee-a2-2.md`): each checked its own half line by line and has the other's verdict for the other half, and neither rechecked the earlier text's Theorem 2. (One clause of referee A1's first replacement is made otherwise, because as worded it was not true of me: see the end of §8.)

## 1. What is claimed

Setting and notation of the text's Lemma T and Proposition S: 3^a ∥ L, a ≥ 1, L′ = L/3^a; D has exactly one element b_1 ≡ 1 and exactly one b_2 ≡ 2 (mod 3); L″ = gcd(L′, b_1 − b_2); D° = D mod L′ (r elements), D* = D without b_2, mod L″ (r − 1 elements); B°, B* are D°, D* with one element 0; A_e = P(v_e(D°) new at e, v_e ≢ r) for e | L′, B_e = P(v_e(D*) new at e, v_e ≡ r − 1) for e | L″ (B_e = 0 if e ∤ L″); O_p = K_other(D° mod p^b) for p^b ∥ L′; f_p = 2^(−(p−2)), q_p = 1/(2^(p−1) − 1), h_p = (1/2)·f_p²·q_p; c_n = C(n, ⌊n/2⌋)/2^n. For a prime p ≥ 5 of L′ put

 part_p := O_p + (1/2)·Σ_(i ≥ 1) B_(p^i),

and let i_1 = i_1(p) be the first live level of p for B° (if there is one), k = k(p^(i_1)) its number of cells. "D° has the single structure at p" means: for some j ≥ 0 with p^(j+1) | L′, every element of D° is ≡ 0 (mod p^j) and each of the p − 1 classes t·p^j (mod p^(j+1)), t = 1, …, p − 1, holds exactly one element of D° (then i_1 = j + 1 and k = 1).

> **Lemma 1 (a lone element; any decoration D on any odd modulus, any prime p).** Let d | L with p^i ∥ d, i ≥ 2. If some class modulo p^(i−1) other than the class of 0 holds exactly one element of D, then v_d exists for no signing. In particular: if every element of D is ≡ 0 (mod p^j) and some class t·p^j (mod p^(j+1)) with p ∤ t holds exactly one element of D, then no d with p^(j+2) | d has a value. (Credit: this is (K1) as the night text states it in its §1, where by that text's own words it is one of "Two consequences (both in its §2, §6)" of the text before it (`../../quarter/two/result.md`, which referee A1 did not open and of which I read no line: I searched it by command for the strings "(K1)" and "P(A_c = 0) = 0", and it has neither), "P(A_c = 0) = 0 if R = 1", with the value at the zero cell (first text, (1.2)), written through Lemma S; the night text's §10 ("What is not proved, and what I am least sure of") has the remark "a single element in a class stops every deeper level"; for p = 3, j = 0 it is the text's remark after Lemma T. See "Whose is what" in §4.)
>
> **Lemma 2 (the first live level).** In the setting above let p ≥ 5 be a prime of L′ with a live level, A := A_(p^(i_1)), B := B_(p^(i_1)). Then (i) O_p ≤ A + q_p·f_p, (1/2)·Σ_i B_(p^i) ≤ B/2 + h_p, and A·B = 0; (ii) if A = 0, then part_p ≤ 2·q_p·f_p ≤ (2/15)·f_p; (iii) if A > 0 and k ≥ 2, then part_p ≤ (1/2 + q_p)·f_p + h_p ≤ (137/240)·f_p; (iv) if A > 0 and k = 1, then every element of D° is ≡ 0 (mod p^(i_1−1)), the numbers n_t of elements of D° that are ≡ t·p^(i_1−1) (mod p^(i_1)), t = 1, …, p − 1, are all odd, and A ≤ ∏_(t ≠ t_0) c_(n_t) for every t_0.
>
> **Lemma 3 (the trade-off).** In the same setting suppose that, for some signing, D° has a value at some e | L′ with p^(i_1+1) | e, or D* has a value at some e | L″ with p^(i_1+1) | e (e a power of p or not). Then **part_p ≤ (137/240)·f_p**. (In the one case that is not already in Lemma 2 (ii), (iii): A ≤ (3/8)^(p−2) and part_p ≤ (473/960)·f_p.)
>
> **Theorem A (the prime parts; Road A).** In the setting of Proposition S, for every prime p ≥ 5 of L′: **O_p + (1/2)·Σ_i B_(p^i) ≤ f_p.** Equality holds if and only if D° has the single structure at p; then O_p = f_p, every B_(p^i) is 0, the only values of the other parity of D° at powers of p are at the first live level (rank 1), and no divisor e with p^(i_1+1) | e has a value for D° or for D* at any signing. If D° does not have the single structure at p, then part_p ≤ (3/4)·f_p. So the term H of Proposition S goes: K_other(D) ≤ 1/2 + A_5 + C_0 − corr_S < 0.661314 (0.6613139760, referee A's number) in shape (S11).
>
> **Theorem B (deeper levels never raise the bound in shape (S11)).** In the setting of Proposition S let 𝒫 be the set of the primes of L′ and R the set of those p ∈ 𝒫 for which some e with two primes or more and A_e + B_e > 0 has p at rank 2 or more in its pattern (the pattern of e for B°). Then
>
>  K_other(D) ≤ SQ(𝒫) − 0.40768·Σ_(p ∈ R) f_p − Σ_(p ∈ 𝒫 ∖ R) (f_p − part_p),  SQ(𝒫) := 1/2 + ∏_(p ∈ 𝒫)(1 + f_p) − 1 − (1/2)·Σ_(p < q in 𝒫) f_p·f_q.
>
> SQ(𝒫) increases with 𝒫 and is less than SQ := 1/2 + ∏_(p ≥ 5)(1 + f_p) − 1 − corr_S, and **0.6608872971857 < SQ < 0.6608872971858**. So K_other(D) < 0.6608872972 for every D of shape (S11): the bound that referee B read off for squarefree moduli holds for every modulus.
>
> **Corollary C ((T1), (T2), and K_odd).** Given the text's Theorem 2 (which uses its Lemma Q and, for five shapes, the third text's Theorem 1) and its Proposition B: with the text's Theorem 2 for the other seven shapes (the largest bound there is 0.656564), **K_other(D) < 0.6608872972 for every decoration D on every odd modulus**, and with the text's Proposition B **0.6608872609 < K_odd ≤ 0.6608872972**: from the family's value 0.6608872609462 to SQ, an interval of length less than 3.624·10^(−8) (before: 0.00096). By Theorem L the limit of β(m)·√m along odd m lies between 0.5273117 and 0.5273118.
>
> **Corollary D (exact maxima on moduli with few primes).** Given the text's Theorem 2 (which uses its Lemma Q and, for five shapes, the third text's Theorem 1) and its Proposition B: if 105 | L and L has no prime other than 3, 5, 7, the largest K_other of a decoration on Z_L is exactly 337/512. If 1155 | L and L has no prime other than 3, 5, 7, 11, it is exactly 86549/131072. (SQ({5, 7}) = 337/512, SQ({5, 7, 11}) = 86549/131072, and Proposition B's family attains them. That the proof's number equals the family's value for the primes up to 5, up to 7 and up to 11 is referee B's remark in the text's §13, for squarefree moduli.)
>
> **Corollary E (what a decoration that beats the family must look like).** Let D be of shape (S11) and p ≥ 5 a prime. If p ∤ L′, or D° does not have the single structure at p, then K_other(D) ≤ SQ − f_p/4. Hence, given the text's Theorem 2 (which uses its Lemma Q and, for five shapes, the third text's Theorem 1) and its Proposition B, a decoration with K_other > 0.6608872609462 (the value of Proposition B's ten primes) is, after the division by 3, of shape (S11), each of 5, 7, 11, 13, 17, 19, 23 divides L′, and D° has the single structure at each of them. (Referee A2's form, offered by it and by its report the form it tested: K_other(D) ≤ SQ(𝒫) − (1/4)·Σ f_p over all p ∈ 𝒫 without the single structure at once; attained on Z_75.)

**Which step each bears on.** Theorem A: the term H of the accounting (Road A as set; its inequality and the question of equality were set in the brief, see "Whose is what" in §4). Theorem B and Corollary C: (T1) and (T2), both in full if the proofs stand (the terms H and "patterns with a prime of rank ≥ 2" both go; what is left of C_0 is the patterns with all ranks 1); Theorem B's conclusion is the brief's (T2). Corollaries D, E: (T3), partially: K_odd is the supremum of the family if and only if no decoration with the single structure at 5, …, 23 beats it; the 3.624·10^(−8) left is, in the brief's expansion (`../brief-kodd2-COMMON.md`: the patterns with an even number, four or more, of primes counted whole against half, and the coincidences; only the numbers are mine or the text's), the family's loss by coincidences (3.4155·10^(−8) for the primes up to 23 or up to 31, by the text's `after_referees.out`), the patterns with all ranks 1 and an even number (four or more) of primes, counted whole here where the family has them at half weight (2.0503·10^(−9), `anum.out`), and, which the sentence left out (referee A2), the primes above 31, about 3.4·10^(−11) (its number; it is what the other two numbers leave of the 3.624·10^(−8)).

**Not proved.** (T3). Nothing about the patterns with all ranks 1 beyond what Proposition S has (Road B's Lemma Y for more primes) and nothing about coincidences (Road C). A remark on how the coincidences might be forced is in §6; it is not a proof.

**A form that combines with the other roads.** The accounting of Proposition S, K_other(D) ≤ 1/2 + Σ_p part_p + Σ_(e composite)(A_e + B_e/2), is used unchanged. Theorem B says: every composite e in whose pattern some prime has rank ≥ 2 is paid for by the prime parts, so that K_other(D) ≤ 1/2 + Σ_(p ∈ 𝒫) f_p + Σ over the composite e whose pattern has all ranks 1 of (A_e + B_e/2). Any bound for the last sum (Road B) can be put in there directly. By the coordinator's word, Road B's text (refereed in two looks: no gap) proves by another argument that the patterns with exactly two primes and a rank ≥ 2 are paid for by the pattern p·q at half weight (its Theorem P). By the coordinator's word, Road C's text (refereed in two looks: no gap) has the squarefree case written out and the family's supremum c* = 0.6608872609803322459… by an exact formula. I have read neither text, and nothing here leans on them.

## 2. Proofs

**What Proposition S's proof gives and I use** (text §5; refereed there). (P0) K_other(D) ≤ 1/2 + Σ_(p | L′) O_p + Σ_(e composite) A_e + (1/2)·Σ_(e > 1) B_e. (α) A_e·B_e = 0. (β) For e | L″, B° and B* occupy the same classes modulo e: the same cells, live levels, ranks, patterns. (γ) O_p ≤ Σ_i A_(p^i) (a value met at powers of p is new at the least of them; the other half of the text's (γ), O_p ≤ f_p by Lemma Q, is not used: Theorem A gives it again). (P1) A positive A_(p^i) or B_(p^i) makes i a live level of p for B°, the j-th say, with k(p^i) ≥ 1 + (j − 1)(p − 1) cells, and then A_(p^i) ≤ 2^(−(j−1)(p−1))·f_p (first text's Lemma C) and B_(p^i) ≤ 2^(−(j−1)(p−1))·f_p² (first text's Lemma E° for D*); more exactly A_(p^i) ≤ 2^(−(k(p^i)−1))·f_p. (P2) A composite e with A_e + B_e > 0 is fully live for B°, with a pattern e* on the primes of L′; different e have different patterns; A_e + B_e/2 ≤ ω(e*) = 2^(−(G(e*)−1))·∏_(p ∈ e*) f_p, and ≤ ω(e*)/2 if e* is p·q with both ranks 1 (Corollary Y). By the definition of the rank (the position of the level v_p(e) among the live levels of p), if p has rank ≥ 2 in e* then v_p(e) > i_1(p).

For the prime parts I use only the case e = p^i of (α), which has a proof from the criterion (F1) of the third text alone; Theorem B uses (α) at composite e as the text has it (Lemma X). The case e = p^i: *Let p^i | L″. If v_(p^i)(D°) exists for some signing and v_(p^i)(D*) exists for some signing, then p^i | b_1 and v_(p^i)(D°) − r ≡ v_(p^i)(D*) − (r − 1) (mod 2).* Proof: let n_x, n*_x be the numbers of elements of D°, D* that are ≡ x (mod p^i); n*_x = n_x − [x = x_0], x_0 the residue of b_2, which is that of b_1. By (F1), within every class modulo p^(i−1) the p numbers s_x + v·[x = 0] are equal, so the numbers n_x + v·[x = 0] have one parity; the same for n*, v*. The class of x_0 modulo p^(i−1) holds a residue y other than x_0 and 0 (p ≥ 3). If x_0 ≠ 0: n_y ≡ n_(x_0) and n_y = n*_y ≡ n*_(x_0) = n_(x_0) − 1, a contradiction. So x_0 = 0, and n_y ≡ n_0 + v ≡ n_0 − 1 + v*: v ≡ v* − 1. ∎ (So a level cannot give D° a value of the other parity and D* a value of the parity of its size: A_(p^i)·B_(p^i) = 0.)

**Proof of Lemma 1.** The second text's Lemma S for d = p^i·d′ (p ∤ d′; η of order d′, Q_x = Σ over the elements b ≡ x (mod p^i) of ε_b η^b): v_d exists and equals v iff for every class c modulo p^(i−1) the p numbers Q′_x, x ≡ c, are equal, where Q′_0 = Q_0 + v and Q′_x = Q_x otherwise. Let c be a class other than that of 0 that holds exactly one element b. None of its p residues x is 0, one of them has Q_x = ε_b η^b ≠ 0, and the other p − 1 ≥ 2 have Q_x = 0 (empty sums). They are not equal. For the second sentence: let b be the one element in the class t·p^j (mod p^(j+1)) and i = v_p(d) ≥ j + 2. The class of b modulo p^(i−1) lies in the class of b modulo p^(j+1) (i − 1 ≥ j + 1), so it holds b only, and it is not the class of 0 because b ≢ 0 (mod p^(j+1)). ∎

**Proof of Lemma 2.** (i) By (γ) and (P1), summing over the ranks j ≥ 2 (Σ_(j ≥ 2) 2^(−(j−1)(p−1)) = q_p): O_p ≤ A + q_p·f_p and Σ_i B_(p^i) ≤ B + q_p·f_p²; A·B = 0 by (α) at p^(i_1) (if p^(i_1) ∤ L″ then B = 0). (ii) A = 0 and B ≤ f_p² by (P1) with j = 1: part_p ≤ q_p·f_p + (1/2)·f_p²·(1 + q_p) = 2·q_p·f_p, because 1 + q_p = 2^(p−1)·q_p and f_p·2^(p−2) = 1; and q_p ≤ 1/15. (iii) A ≤ f_p/2 by (P1) (k ≥ 2), B = 0, and h_p = f_p·(f_p·q_p/2) ≤ f_p/240: part_p ≤ (1/2 + 1/15 + 1/240)·f_p = (137/240)·f_p. (iv) k = 1 means that B° lies in one class modulo p^(i_1−1), that of 0. A > 0: for some signing v := v_(p^(i_1))(D°) exists and v ≢ r. By (F1) at level i_1 for D° mod p^b (one occupied class modulo p^(i_1−1)): s_0 + v = s_1 = … = s_(p−1) =: u, where s_t is the sum of the signs of the elements ≡ t·p^(i_1−1) (mod p^(i_1)). The sum of all signs is s_0 + (p − 1)·u = p·u − v, and it is ≡ r; so v ≡ u + r (mod 2), u is odd, and n_t ≡ s_t = u is odd for every t. By (F1) again the value exists exactly when s_1 = … = s_(p−1), so A ≤ P(s_1 = … = s_(p−1)) = Σ_u ∏_t P_(n_t)(u) ≤ ∏_(t ≠ t_0) c_(n_t) (bound the factors t ≠ t_0 by c_(n_t) and sum the factor t_0 over u). ∎

**Proof of Lemma 3.** By Lemma 2 (ii), (iii) let A > 0 and k = 1, and take n_t from (iv): all odd. Put j = i_1 − 1; every element of D°, hence of D*, is ≡ 0 (mod p^j). *If D° has a value at e | L′ with p^(j+2) | e:* by Lemma 1 no n_t is 1, so every n_t ≥ 3. *If D* has a value at e | L″ with p^(j+2) | e:* D* is a decoration on Z_(L″); p^(j+2) | L″ because e | L″; D* is reduced modulo L″, not divided, so the residues of its elements modulo p^(j+2) are those of the elements of D; let n*_t be the number of its elements ≡ t·p^j (mod p^(j+1)). D* is D° without b_2 (reduced modulo L″), so n*_t = n_t except for the one t = t_2 with b_2 ≡ t_2·p^j (mod p^(j+1)), if there is one. By Lemma 1 for D*, no n*_t is 1; so n_t ≥ 3 for every t ≠ t_2. In both cases, with t_0 = t_2 (any t_0 if there is no t_2): A ≤ ∏_(t ≠ t_0) c_(n_t) ≤ c_3^(p−2) = (3/8)^(p−2) = (3/4)^(p−2)·f_p ≤ (27/64)·f_p (c_n does not increase with n; c_3 = 3/8). With Lemma 2 (i) and B = 0: part_p ≤ (27/64 + 1/15 + 1/240)·f_p = (473/960)·f_p < (137/240)·f_p. ∎ *Referee A1's remark (its words):* "when t_2 exists, b_1 ≡ b_2 (mod p^(j+2)) lies in the same class, so n_(t_2) ≥ 2 and, being odd, ≥ 3. Thus in the new case every n_t ≥ 3 and any factor may be left out." I agree (b_1 and b_2 are two elements of D°, and p^(j+2) divides L″, which divides b_1 − b_2); counted: every n_t ≥ 3 in all 1,584 decorations of the new case met by `acheck_ref.py` (264 on Z_147, 395 on Z_25, 925 on Z_75; 1,319 of them with a value of D* only; failures: 0).

**Proof of Theorem A.** If p has no live level, no A_(p^i), B_(p^i) is positive (P1) and part_p = 0. Otherwise, by Lemma 2 (ii), (iii) and Lemma 3, part_p ≤ (137/240)·f_p unless A > 0, k = 1 and no e with p^(i_1+1) | e has a value for D° (e | L′) or for D* (e | L″) at any signing. In that last case: every element of D° is ≡ 0 (mod p^(i_1−1)), so D° has the value v_1 at p^i for i < i_1 (Q_ε(ζ) is the sum of the signs); at p^(i_1) it has a value exactly when s_1 = … = s_(p−1), and then v − v_1 = p·u with u odd (Lemma 2 (iv); all n_t are odd, so every common value u is odd); at p^i, i > i_1, it has none. So O_p = Σ_u ∏_t P_(n_t)(u). And B_(p^i) = 0 for i > i_1 (no value), for i = i_1 ((α), A > 0) and for i < i_1 (not a live level, (P1)). So part_p = Σ_u ∏_t P_(n_t)(u). If every n_t = 1 this is 2·2^(−(p−1)) = f_p. If some n_(t_1) ≥ 3, take t_0 ≠ t_1: part_p ≤ ∏_(t ≠ t_0) c_(n_t) ≤ (3/8)·2^(−(p−3)) = (3/4)·f_p. Hence part_p ≤ f_p always; part_p ≤ (3/4)·f_p unless A > 0, k = 1 and every n_t = 1, which is the single structure at p with j = i_1 − 1 (conversely, with the single structure at p the levels up to j are not live, level j + 1 is, k = 1, and A = P(s_1 = … = s_(p−1)) = f_p > 0, since then u = ±1 is odd); and with the single structure, by Lemma 1 (for D°: n_t = 1; for D*: n*_t = 1 for the p − 2 ≥ 3 values t ≠ t_2), no e with p^(i_1+1) | e has a value, so we are in the last case and part_p = O_p = f_p with every B_(p^i) = 0. The bound: (P0), part_p ≤ f_p, and Proposition S's bound C_0 − corr_S for the composite e. ∎

**Proof of Theorem B.** Let p ∈ R: some composite e with A_e > 0 (then e | L′ and D° has a value at e for some signing) or B_e > 0 (then e | L″ and D* has one) has p at rank ≥ 2 in its pattern for B°, so p^(i_1+1) | e by (P2), and Lemma 3 gives part_p ≤ (137/240)·f_p. (Why rank ≥ 2 gives p^(i_1+1) | e, in referee A2's words: "A live level and a rank depend only on the classes modulo p^i with i ≤ v_p(e). For e | L″ these are the same for B° and B*, because p^(v_p(e)) | L″. That is what (β) says, for every e | L″. A fully live e has v_p(e) live, so rank ≥ 2 means a live level of B° below v_p(e), hence i_1 < v_p(e). Levels of p above v_p(L″) may be live for B° only, but they do not enter.") By (P2) the composite e with a positive term have different patterns on the primes of 𝒫. Those whose pattern has all ranks 1 (G = 1, ω = ∏ f_p) add up to at most ∏_(p ∈ 𝒫)(1 + f_p) − 1 − Σ_(p ∈ 𝒫) f_p − (1/2)·Σ_(p < q in 𝒫) f_p·f_q (the patterns p·q at half weight). Each of the others has a prime of rank ≥ 2, which belongs to R; give the pattern to one such prime. The patterns given to p are patterns with two primes or more, all ≥ 5, in which p has rank ≥ 2; let Ω_p be the sum of ω over all such patterns. Then by (P0)

 K_other(D) ≤ 1/2 + Σ_(p ∈ 𝒫) part_p + Σ_(p ∈ R) Ω_p + (the patterns with all ranks 1) ≤ SQ(𝒫) − Σ_(p ∈ R)((103/240)·f_p − Ω_p) − Σ_(p ∈ 𝒫 ∖ R)(f_p − part_p).

*Ω_p ≤ U·f_p with U < 0.0214862, for every p ≥ 5.* The patterns counted in Ω_p with G ≤ g (g odd) have Σ ∏ f = (J(p, g) − 1)·f_p·(∏_(q ≥ 5, q ≠ p)(1 + J(q, g)·f_q) − 1), J(q, g) = 1 + ⌊(g − 1)/(q − 1)⌋ the number of ranks of q with 1 + (j − 1)(q − 1) ≤ g (the text's §7). This is at most ⌊(g − 1)/4⌋·f_p·(∏_(q ≥ 5)(1 + J(q, g)·f_q) − 1), and by the text's summation by parts Ω_p ≤ f_p·Σ over odd g of (3/4)·2^(−(g−1))·⌊(g − 1)/4⌋·(∏_(q ≥ 5)(1 + J(q, g)·f_q) − 1) =: f_p·U. `anum.py` computes U < 0.0214861151 in exact fractions with the two upward truncations described in its head (primes above 199; g above 301). So (103/240)·f_p − Ω_p ≥ (103/240 − 0.0214862)·f_p > 0.40768·f_p. (For p = 5, 7: Ω_5 < 0.000363, Ω_7 < 0.000145, against (103/240)·f_p = 0.0536, 0.0134.)

*SQ(𝒫).* Adding a prime q to 𝒫 changes SQ by f_q·(∏_(p ∈ 𝒫)(1 + f_p) − (1/2)·Σ_(p ∈ 𝒫) f_p) ≥ f_q > 0. So SQ(𝒫) < SQ, the limit over all primes ≥ 5; its enclosure is in `anum.out`. ∎

**Proof of Corollary C.** The text's Theorem 2: every decoration, after division by 3, is of shape (N) or of one of seven shapes; (S11) is Theorem B, the others are below 0.656564. The lower bound is the text's Proposition B (the ten primes: 0.6608872609462…, the fraction of its `below.out`). Theorem L: √(2/π)·K_odd; the two products are in `anum.out`. What the corollary rests on beyond Theorems A and B is in §4: the text's Theorem 2, which uses its Lemma Q and, for five shapes, the third text's Theorem 1, and its Proposition B. ∎

**Proof of Corollary D.** Let the primes of L be among 3, 5, 7 (or 3, 5, 7, 11). A decoration on Z_L is, after division by 3 (which keeps the modulus among the divisors of L), of shape (N) (K_other < 0.163462), of a shape other than (S11) (below 0.656564 < 337/512 = 0.658203…), or of shape (S11), where K_other ≤ SQ(𝒫) ≤ SQ({5, 7}) = 337/512 (or SQ({5, 7, 11}) = 86549/131072), by Theorem B and the monotonicity. The family of Proposition B with the primes 3, 5, 7 (or 3, 5, 7, 11) has exactly this value (the text's §8, counted by listing signings by both referees for 1155), and it lives on Z_L when 105 | L (1155 | L) after multiplying its elements by L/105 (L/1155), which changes no V_ε. ∎

**Proof of Corollary E.** If p ∤ L′: K_other(D) ≤ SQ(𝒫) ≤ SQ(all primes ≥ 5 but p) ≤ SQ − f_p. If p ∈ R: K_other(D) ≤ SQ − 0.40768·f_p. If p ∈ 𝒫 ∖ R and D° has not the single structure at p: f_p − part_p ≥ f_p/4 (Theorem A). The second sentence: SQ − 0.6608872609462 < 3.624·10^(−8) < f_p/4 for p ≤ 23 (f_23/4 = 2^(−23) > 1.19·10^(−7)), and a decoration of another shape (after the division by 3) has K_other < 0.656564. *Referee A2's form:* a prime of R has not the single structure (with it no e with p^(i_1+1) | e has a value, Theorem A), and 0.40768 > 1/4; for p ∈ 𝒫 ∖ R without the single structure f_p − part_p ≥ f_p/4 (Theorem A); so the display of Theorem B gives K_other(D) ≤ SQ(𝒫) − (1/4)·Σ f_p over the p ∈ 𝒫 without the single structure. Attained (referee A2's example, recomputed with my library, `acheck_ref.out`): [0, 3, 3, 3, 25, 27, 50, 51, 54] on Z_75 has K_other = 19/32 = SQ({5}) − f_5/4. ∎

## 3. Tests (programs of mine, from the definitions; exact counts; no failure in any run)

**The instrument.** `alib.py`: a decoration is a list of residues with multiplicities; a row gives the sum of the signs of the copies of each distinct residue and carries the number of signings with these sums (a product of binomial coefficients); with all multiplicities 1 the rows are the signings. For every row and every divisor d, Q_ε(ζ_d) = −v is decided as in the definition: the remainder of Σ_x s_x·X^(x mod d) modulo the cyclotomic polynomial Φ_d is the constant −v. So decorations with repeated residues of up to 27 elements are counted over all their signings without listing them. Its self-check reproduces the five known values of the text's `kodd_lib.out` ((1, 1/2) on Z_3; (277/256, 337/512) for the twelve elements on Z_105; 1/32 on Z_15; 145/128 for the fours on Z_3; (17/16, 5/8) on Z_15). `across.py`: for 360 random multisets of 2 to 10 elements with repeated residues on Z_25, Z_75, Z_175, Z_125, Z_45, Z_105, K_same, K_other and P(v_e new at e) for every e agree with the author's `kodd_lib.py`, which lists every signing (differences: 0; the author's library is used there only).

**What is checked** (`atest.py`, function `check`). Given E on Z_M with two marked elements b1, b2 (E plays D°; M″ = gcd(M, b1 − b2) and E* = E without b2 modulo M″ play L″ and D*), all A_e and B_e are computed from the values, and for every prime p ≥ 5 of M: **[TA]** part_p ≤ f_p; **[EQ]** part_p = f_p if and only if the single structure at p (both directions); **[TO]** Lemma 3: if some e with p^(i_1+1) | e has a value for E (e | M) or for E* (e | M″) at some signing, then part_p ≤ (137/240)·f_p, and in the new case (A > 0, k = 1) also A ≤ (3/8)^(p−2), every n_t odd and at least p − 2 of them ≥ 3; **[F]** Lemma 1 for every prime q, every e with q² | e, for E and for E*; **[X]** fact (α) at prime powers with p^i | b1 and the agreement of the types; **[beta]** the same cells and live levels for E with 0 and E* with 0 up to the level of M″; **[C]**, **[Eo]**, **[rank]** the bounds (P1) as used (Lemma C, Lemma E°, the count of cells by rank), and that a new value sits at a live level; **[OA]** O_p ≤ Σ_i A_(p^i); and, if 3 ∤ M, **[CH]** part_p + Σ over the composite e with p at rank ≥ 2 of (A_e + B_e/2) ≤ f_p with the true terms, and **[TB]** Σ_p part_p + Σ_(e composite)(A_e + B_e/2) ≤ SQ(𝒫) − 1/2 for the primes 𝒫 of M. `as11.py` builds the whole decoration D of shape (S11) on Z_(3M) (b1 ≡ 1, b2 ≡ 2, the others ≡ 0 modulo 3), counts K_other(D) from the definition on Z_(3M) and checks **[T]** K_other(D) ≤ SQ(𝒫) (Theorem B) and **[ACC]** K_other(D) ≤ 1/2 + Σ_p part_p + Σ_(e composite)(A_e + B_e/2) with the true terms from E and E* ((P0)).

*Moduli with the prime 3 in the runs of `atest.py`/`atarget.py`.* Lemmas 1 to 3 and the inequality and equality of Theorem A, at a prime p ≥ 5, nowhere use that 3 ∤ L′: they hold for a decoration E on any odd modulus with two marked elements, and that is what is tested on Z_75 and Z_147. There three elements that differ modulo 3 only can vanish together, which gives the new case of Lemma 3 with few elements and through composite e. ([CH], [TB], [T] are for 3 ∤ M only.)

**The runs** (`asummary.py`, `asummary.out`; the generators are in `atest.py` and `atarget.py`; at most three test runs at a time, one thread each from the coordinator's note on, see §6; `anum.py` and the cross-check, a few seconds each, ran beside them).
- *Exhaustive*: every multiset of 2 or 3 elements on Z_25 and on Z_49 and of 2 elements on Z_125, Z_75, Z_175, with every marked pair: 188,175 decorations with a marked pair. (A run with 4 elements on Z_25 was stopped by its clock before its summary and is not counted.)
- *Generic shaped* (Z_25, Z_75, Z_175; up to 25 elements): 5,487. Each class modulo p gets nothing, a single, a pair, a triple, a "fan" (one element in each subclass modulo p²), a fan with one or two more; the inner part nothing, p·singles, random multiples of p, zeros, singles of another prime; b1 ≡ b2 modulo p² mostly.
- *Targeted* (`atarget.py`; Z_25, Z_75, Z_125, Z_147, Z_175, Z_245; up to 27 elements): 14,677. `c3`, `c3s`, `c3d`: every nonzero class modulo p holds an odd set that can vanish at the next level (fans; three or five copies of one residue; on Z_75, Z_147 triples that differ modulo 3 only), with b1 = b2 inside a class of three copies (so that D* has values where D° has none: `c3s`) or in the inner part (`c3d`); `c1`: a pair in a class prime to 5 above 5·(fans) on Z_125 (first live level with two cells and a deeper value); `comp`: pairs in the classes prime to p, p·singles, p²·(singles of q) on Z_175 (p = 5) and Z_245 (p = 7): values at composite e with p at rank 2.
- Together **208,339 decorations with a marked pair, 242,834 prime parts** (20,504 of them with a live level; 222,330 without, nearly all from the exhaustive runs). **No failure of any check.**
- **Lemma 3**: its hypothesis held for 5,647 prime parts, for 4,821 of them through a composite e (too). By case: A = B = 0: 314; B > 0: 594; A > 0 and k ≥ 2: 5 (all on Z_125, from `c1`); **the new case A > 0, k = 1: 4,734** (on Z_25, values at 25 only: 222, of them 212 from `c3s`; on Z_75: 4,145, all with a value at 75, of them 1,615 from `c3d` and 2,514 from `c3s`; on Z_147 with p = 7: 367, all with a value at 147, 52 from `c3d` and 315 from `c3s`; in the decorations of `c3s` only D* can have such a value, D° having a class of three or five copies of one residue). The largest part_p/f_p under the hypothesis: 41/128 = 0.320 (p = 5) and 365/2048 = 0.178 (p = 7) in the new case, 3125/32768 with k ≥ 2, 3/32 with B > 0, 1/16 with A = B = 0; the bound is 137/240 = 0.571 (473/960 = 0.493 in the new case), so the lemma was never near its bound.
- **Theorem A**: [TA] at all 242,834 prime parts; equality 93 times, each time with the single structure, and never the single structure without equality. The case A > 0, k = 1 without the hypothesis of Lemma 3 (the last case of the proof): 8,050.
- **Lemma 1** [F]: 239,913 cases (a decoration, a divisor e, a prime q with q² | e, a class with one element): a value at no signing in any of them; in 11,342 cases without such a class a value did exist.
- (α) at prime powers [X]: 10,421 cases where both have a value. (P1): 13,656 new values of E at a p^i (194 at a level of rank ≥ 2), 928 positive B_(p^i) (161 at rank ≥ 2).
- **Theorem B's bookkeeping with true terms**: [TB] on 189,792 decorations on moduli prime to 3, 90 of them with a positive composite term; [CH] 38 prime parts with a positive composite term in which p has rank 2.
- **Whole decorations of shape (S11)** (`as11.py`; six runs): 37,811 decorations of up to 24 elements on Z_75, Z_375 (bound SQ({5}) = 5/8), Z_525 and Z_735 (bound SQ({5, 7}) = 337/512): [T] and [ACC] never failed; 5/8 was attained 39 times on Z_75 and 35 times on Z_375 and never exceeded; the largest K_other on Z_525 was 5/8 and on Z_735 161/256.
- **An attack where Theorem B is sharp** (`aclimb.py`, `out_climb_*.txt`; not in the totals above): one to four random changes (add an element ≡ 0 (mod 3), move such an element by a multiple of 105, double one, remove one) of Proposition B's twelve elements for 3, 5, 7, first multiplied by s or lifted at random from Z_105, on Z_(105·s) for s = 5, 7, 25, the shape (S11) kept: 6,502, 5,137 and 1,469 decorations of 8 to 16 elements (9 to 16 for s = 25); K_other = 337/512 = SQ({5, 7}) in 344, 275 and 81 of them, above it in none.

**The numbers** (`anum.py`, `anum.out`; exact fractions, every bound rounded against me; primes up to 199 exactly, the others and the ranks with G > 301 by the two truncations in its head).
A_5 ∈ (0.158730039404, 0.158730039405); ∏_(p ≥ 5)(1 + f_p) ∈ (1.163034699386, 1.163034699387); corr_S ∈ (0.002147402200, 0.002147402201); C_0 < 0.004731338758 (the text: 0.004731339), of which the patterns with all ranks 1 less than 0.004304659983 and those with a rank ≥ 2 less than 0.000426678776; Theorem A's bound 1/2 + A_5 + C_0 − corr_S < 0.6613139760; **SQ ∈ (0.6608872971857, 0.6608872971858)**; the family's ten primes 0.6608872609462 (the fraction of the text's `below.out`), so the interval for K_odd has length less than 3.624·10^(−8); U < 0.0214861151 and 137/240 + U < 0.592320; Ω_5 < 0.000362870750, Ω_7 < 0.000144007184 (a plain list of the 5,395 and 4,533 patterns with primes ≤ 23 and G ≤ 21 gives the same as the formula with the same limits); SQ({5}) = 5/8, SQ({5, 7}) = 337/512, SQ({5, 7, 11}) = 86549/131072, SQ({5, 7, 11, 13}) = 177394345/268435456, which is 3.54·10^(−8) above the family's value 354788671/536870912 for 3, …, 13; SQ minus the family's value without coincidences, (3·∏(1 + f_p) − ∏(1 − f_p))/4 = 0.66088729513…, is less than 2.0503·10^(−9), half the weight of the patterns with all ranks 1 and an even number (four or more) of primes; 0.797884560802 < √(2/π) < 0.797884560803 and the limit of β(m)·√m along odd m lies between 0.5273117419 and 0.5273117709.

**Not tested by counting.** (1) The new case of Lemma 3 through a composite e on a modulus prime to 3: for p = 5 it needs four fans and the singles of another prime, 26 elements with 2^26 rows or more, beyond my programs; it is tested on Z_75 and Z_147 (where the lemma holds as well), through prime-power e on Z_25, and through Lemma 1 separately. (2) Lemma 3 for p ≥ 11, and for p = 7 on a modulus prime to 3 in the new case. (3) Theorems A and B near their constants beyond what the text's and the referees' runs have (the family on Z_1155, 86549/131072 = SQ({5, 7, 11}), counted by both referees by the text's account; my whole-decoration runs reach 5/8 = SQ({5}) on Z_75 and Z_375 only). (4) The tail arithmetic of `anum.py` (a few lines).

**What the referees' tests add to this reach, by their reports** (their programs are in `../referee-a1/` and `../referee-a2/`; I have not run them, and the numbers are copied from the reports). *Referee A1*, by its report: "Large decorations on moduli prime to 3 (`rtarget.py`, 19 to 60 elements): 3,181 built, all in the new case of Lemma 3 with the hypothesis certified at a composite e", on Z_175, Z_275, Z_875 (p = 5) and Z_245, Z_539 (p = 7); "In 1,443 the certificate is for D°; in 1,738 it is for D* only, D° holding an odd number of copies of one residue. This is the case the author could not reach" (my points (1) and (2) above). There part_p is counted from the residues modulo the powers of p, and the hypothesis "is certified by one explicit signing whose value at the composite e is verified by reduction modulo Φ_e". The largest part_p/f_p it met in the new case on moduli prime to 3: 3125/16384 (p = 5) and 303125/4194304 (p = 7), against 137/240. Over all its runs it reports 2,790,180 prime parts, equality 324,028 times, (a prime part being a decoration with a marked pair and a prime ≥ 5 of its modulus; 298,070 of these equalities are from its runs around the single structure, whose decorations are, by its report, "not necessarily distinct"), "each with the single structure, never the reverse", and "Largest part_p/f_p without the single structure: exactly 3/4": its example {1, 1, 1, 2, 3, 4} on Z_25 with the two copies of 1 marked has part_5 = 3/32 (recomputed with my library, `acheck_ref.out`), so the 3/4 of Theorem A is attained. It notes that my test line "at least p − 2 of them ≥ 3" is "true but weak"; the stronger line (every n_t ≥ 3) is counted in `acheck_ref.out` (§2, end of the proof of Lemma 3). *Referee A2*, by its report: "No failure in 245,117 decorations", whole decorations of shape (S11) with K_other counted on Z_L itself, on Z_75, Z_375, Z_525, Z_735, Z_1575, Z_2625, Z_3675 and Z_5775, the longest of 36 elements (in its words: "Repetitions are possible along climbs."; "For all but 753 of them every term of Theorem B was computed from D° and D*."); "R nonempty: 323 decorations" (my runs: 38 prime parts in [CH]), the nearest to the bound of Theorem B being 0.0196 below it, a decoration of 24 elements on Z_735 with K = 20507/32768 (recomputed with my library, `acheck_ref.out`); the hypothesis of Lemma 3 in 1,064 decorations; and from outside, in any shape, 211,496 evaluations on Z_315 and 214,876 on Z_525 with nothing above 337/512 (Corollary D). On Z_735, where the largest K_other of my `as11.py` run was 161/256, it met 337/512 = SQ({5, 7}) 2,812 times, "also by decorations that are not 7 times a decoration on Z_105" (its example of 13 elements recomputed with my library: 337/512, `acheck_ref.out`), and nothing above it; my `aclimb.py` run on Z_735 has 337/512 too (275 times, above).

## 4. What is used from the texts, by name and place, and whether I read its proof

- **The text** (`../../kodd/result.final.md`), read whole once. Used: the setting and identity of **Lemma T** (§5; proof read); from the **proof of Proposition S** (§5; read line by line): its first display ((P0) here), fact (β), fact (α) at prime powers only (for which §2 above has a proof from (F1); the text's Lemma X with its norm argument I read but do not need for the prime parts; for composite e it enters through (P2)), the bound of the terms A_(p^i), B_(p^i) by rank ((P1)), the bounds for composite e with **Corollary Y** ((P2); the proof of Lemma Y read once, not checked line by line); **Theorem 2** for the seven other shapes (§4, §6, §7 read once; not checked) in Corollaries C, D, E; **Proposition B** (the value of the ten primes, the fraction in its `below.out`; not recomputed by me) in Corollaries C, E; its §7 for the product formula and the summation by parts (redone in `anum.py`, with truncations of my own). NOT used by Theorems A and B: Lemma Q, Lemma U (both read), the term H, the number 0.661843. Corollaries C, D, E do use them, through the text's Theorem 2; in referee A2's words: "all seven of its other bounds use Lemma Q through (1.3), hence Lemma U"; "(OO), (E0), (EE) also use the third text's K_other ≤ 1/2 on powers of 3"; "(M0), (M2) use its K_same < 7/6, which rests on 309/8192"; "By its report, the text's referee B checked the seven shapes line by line and the K_other half of that Theorem 1. The K_same half it "read once, not checked"." (that report has these words, under "Third text"; looked up); "The room has shrunk: (OO) is 0.004323 below the new constant (0.005279 below the old), (M0) 0.024249."
- **First text** (`../../kconst/one/result.md`): **Lemma C** and **Lemma E°** as stated at its head, as Proposition S uses them (their proofs NOT read by me; at prime powers both were tested here by exact counts, [C] and [Eo] of §3); its §2 (Lemma N and the sentence after it: a new value at d makes d fully live and v_p(d) a live level; proof read).
- **The night text** (`../../root/one/result.md`): the definitions of live level, rank, pattern, G (its §1 and the first lines of its §4, read); (T6), different fully live divisors have different patterns, through (P2) (proof not read); the count N_i ≥ N_(i−1) + p − 1 at a live level, through (P1) (three lines; in the text's Lemma U).
- **Second text** (`../../kconst/two/result.md`): **Lemma S** (statement and proof read, with its Lemma S0), in Lemma 1; Corollary S1 only in the remark of §6.
- **Third text** (`../../kconst/three/result.md`): the criterion **(F1)** (proof read), in (α) at prime powers and in Lemma 2 (iv). Its Lemma 2 (the recursion) is not used.
- **The text on the limits** (`../../limit/limits.md`): the definitions (§1, read) and Theorem L for the translation (not read beyond its statement).
- From memory: nothing beyond c_n non-increasing, c_1 = c_2 = 1/2, c_3 = 3/8, and Σ_u P_n(u) = 1.

**Whose is what.** The statement of Theorem A's inequality and the three-case sketch of its proof are referee A's remark in the text's §13 (with Lemma U and (5/16)^(p−2) in the third case, for a value of D* at a power of p). Here the third case is done with Lemma 1 instead (a class with one element; (3/8)^(p−2)), which is weaker in the constant but covers a value of D° or of D* at ANY divisor, composite ones included; that is what Theorem B needs. The number 0.6608872972 and the remark that Proposition S's proof gives it on squarefree moduli are referee B's (§13 of the text). Lemma 1 is (K1) as the night text states it in its §1, where by that text's own words it is one of "Two consequences (both in its §2, §6)" of the text before it (`../../quarter/two/result.md`, which referee A1 did not open and of which I read no line: I searched it by command for the strings "(K1)" and "P(A_c = 0) = 0", and it has neither) with the value at the zero cell (first text, (1.2)), written through Lemma S; for p = 3 it is the text's remark after Lemma T. Its use for the trade-off (Lemma 3) is mine. (This is referee A1's wording. Referee A2 names a second place in the night text, its §10 ("What is not proved, and what I am least sure of"): "one multiset cannot make all patterns expensive at once (a single element in a class stops every deeper level); a recursion on the tree, as in the first text, would see that"; in referee A2's words, "Lemma 1 is that remark made a statement for values". I looked both places up in `../../root/one/result.md` before writing this: (K1) is in its §1, which I had listed as read, and says "P(A_c = 0) = 0 if R = 1".) The statements were set in the brief (`../brief-kodd2-COMMON.md`; looked up): its Road A states Theorem A's inequality and asks "is equality possible only at rank 1?"; its (T2) is Theorem B's conclusion, and the words "paid for" are from its Road B ("should carry nothing that the squarefree ones have not paid for"); the expansion of what is left between the bound and the family (the even patterns counted whole against half, and the coincidences) is the brief's as well. The answers and the proofs are mine. That the proof's number equals the family's value for the primes up to 5, up to 7 and up to 11 is referee B's remark in the text's §13, for squarefree moduli (looked up). Mine, as far as I can see from the texts I read: Lemma 3, the proof of Theorem A with the answer to the question of equality, the proof of Theorem B with its bookkeeping, Corollary D for every modulus with those primes, Corollary E (its sharper form with the sum is referee A2's), the programs and tests. I searched the texts for none of these beyond the places named; a referee should not take "mine" for more than that.

## 5. What I am least sure of, in the order in which a referee should attack

1. **Lemma 3, the case of a value of D*.** That n*_t = n_t for t ≠ t_2, that the factor left out of the product may be chosen as t_0 = t_2, and that Lemma 1 applies to D* as a decoration on Z_(L″) with the classes modulo p^(j+1) (p^(j+2) | L″ there). And the reduction "by Lemma 2 (ii), (iii) we may assume A > 0 and k = 1". This lemma carries everything that is new.
2. **Theorem B's bookkeeping.** That "p has rank ≥ 2 in e*" gives p^(i_1+1) | e with i_1 taken for B° (for e | L″ with B_e > 0 the pattern is that of B° by (β)); that every pattern with a rank ≥ 2 can be given to a prime of R; that the remaining composite terms keep Proposition S's bounds unchanged; Ω_p ≤ U·f_p. The margin is wide: the theorem needs only part_p ≤ (1 − U)·f_p ≈ 0.978·f_p under the hypothesis of Lemma 3, and the lemma gives 0.571·f_p.
3. **What I take over unread:** the proofs of Lemma C and Lemma E° of the first text and of (T6); and Proposition S's bound for composite e, which I use exactly as the text has it (refereed there, by the text's account).
4. **Lemma 2**: the arithmetic of (ii) and (iii), and in (iv) the parity (v ≡ u + r).
5. **Theorem A's equality statement** and the 3/4: the last case of its proof (that O_p is exactly Σ_u ∏ P_(n_t)(u) there).
6. **The numbers**: U and SQ (`anum.py`; the two truncations are those of the text's §7, with one more factor ⌊(g − 1)/4⌋ ≤ g in the tail).
7. **Corollary D**: it leans on the text's Theorem 2 for all the other shapes on the same moduli.
8. **The tests' reach** (§3, last paragraph): the new case of Lemma 3 with a composite e was met only on moduli with the prime 3 in L′ (Z_75, Z_147), where the lemma holds as well but which are not moduli of D° in shape (S11).

## 6. What I tried that failed, and what I did not do

- I began on referee A's road for the third case (Lemma U: a class that is flat at a deeper level with an odd sum has at least p elements). It proves Theorem A, but I could not carry it to composite e: there the partial sums are sums of roots of unity of the order of e/p^i, and "an odd number of them vanishes only if there are at least p" is false in general (three vanish when 3 divides the order) and for the primes ≥ 5 would need a theorem on vanishing sums that I did not want to quote from memory. Lemma 1 needs none of it and suffices.
- The first exhaustive run (every multiset of up to 4 elements on Z_25 with every marked pair) was stopped by its clock before its summary; its output is kept under a name that says so, and the run was repeated with up to 3 elements.
- The generic random generator met the new case of Lemma 3 a handful of times only (the case needs every nonzero class modulo p to hold an odd number, at least 3, of elements that can vanish together); the targeted generators `c3`, `c3s`, `c3d`, `c1`, `comp` of `atarget.py` were written for it.
- My early runs (the exhaustive ones, the generic shaped ones and the first three targeted ones) used the numerical library with its default of sixteen threads; the coordinator told me, and from then on every run was started with one thread (the launcher now sets it). The outputs do not depend on it.
- **(T3) is not done.** A remark, NOT proved and NOT tested: with the single structure at p and at q, a value at a divisor e in which both sit at their first live level forces (Lemma S at p, as in the second text's Corollary S1) the p − 1 single elements of p to have equal signs and to be congruent modulo the part of e prime to p; if their common residue modulo q^(j_q+1) were not 0, they would be p − 1 ≥ 4 elements in a class that holds one. So among the primes with the single structure the decoration looks like the family's product wherever it has composite values, and I would expect its values, hence its coincidences, to be the family's. If that can be made a proof, the upper bound comes down by the family's loss by coincidences among 3, 5, …, 23 (3.4155·10^(−8) by the text's `after_referees.out`), and what is left is about 2·10^(−9): the patterns with all ranks 1 and four or more primes in even number (Road B), and the primes above 23.
- Not attempted: anything on the shapes other than (S11); Lemma Y for more primes; a search from below.

## 7. Files (all in `/home/agent3/lean/lift-check/even/kodd2/a/`)

`alib.py` (values of a decoration from the definition, by rows of class sums; self-check at its foot), `atest.py` (the checks; exhaustive and generic shaped runs), `atarget.py` (targeted generators), `as11.py` (whole decorations of shape (S11) on Z_(3M)), `aclimb.py` (the attack around the family), `across.py`, `across.out` (cross-check with the author's library, of which `kodd_lib_copy_of_the_authors.py` is a copy, used there only), `anum.py`, `anum.out` (the numbers), `asummary.py`, `asummary.out` (totals of the runs), the outputs `out_*.txt` (one of them, named so, of a run stopped by its clock), `part1.txt`, `part2.txt`, `part3.txt` (the pieces of the text as returned), `result.as-returned.md` (the text as returned; the coordinator's copy, untouched), `acheck_ref.py`, `acheck_ref.out` (the checks of the referees' offered points and examples, made after their reports), `edit_after_referees.py` (which made the changes of §8 and wrote their list from the same strings) and `result.md` (this text). Nothing outside this folder was written; nothing is left running. I did not open the files whose names begin with `expect` or `score`, nor the folders `b/` and `c/`.

## 8. Changes after the referees' reports

Two fresh instances refereed the text as returned (`result.as-returned.md`; `../report-referee-a1.md`, `../report-referee-a2.md`; their programs are in `../referee-a1/`, `../referee-a2/`). Below is every change made after their reports: the place, the old wording, the new wording, and which referee and item. No statement of a lemma, theorem or corollary was changed in substance, no constant and no proof step, beyond what the referees required: the definition of the single structure has the condition that referee A1 required; Theorem B has a new title and names the pattern as that for B°; the corollaries say what they rest on; the length of the interval is given as 3.624·10^(−8) in place of 3.63·10^(−8). Both referees read the changes at a second look and each passed the text with four replacements, which are made word for word; they have not read the replacements as made. Asked whether Corollary C is proved by the text given the statements that it quotes from the earlier texts, each answered yes in its judgement; what each yes rests on and what each takes as given is in its second report (`../report-referee-a1-2.md`, `../report-referee-a2-2.md`): each checked its own half line by line and has the other's verdict for the other half, and neither rechecked the earlier text's Theorem 2. (One clause of referee A1's first replacement is made otherwise, because as worded it was not true of me: see the end of §8.) This list is written by `edit_after_referees.py` from the strings with which it made the changes.

**Required changes that I did not make:** none. I agree with all twelve.

**Offered points taken, each marked as the referee's where it stands:** referee A1's remark that in the new case of Lemma 3 every n_t ≥ 3 (checked by hand and by counting); referee A2's form of Corollary E with the sum over all primes without the single structure (checked by hand; its example on Z_75 recomputed); the referees' examples of sharpness (3/4 on Z_25; 19/32 on Z_75; 337/512 on Z_735), each recomputed with my library (`acheck_ref.out`).

**Left as they were:** §5 ("least sure") and §6, which are the record of the text as returned; in §5 the doubt of item 2 is now answered in the proof of Theorem B by referee A2's two lines, and item 8 by referee A1's large decorations (§3, last paragraph). The totals of §3, which are of my runs. `asummary.out`, which does not include `acheck_ref.out`.

**1. The title.** Referee A2, item 7 (it asks for the title of Theorem B; the head title had the same words, so it is changed too).

Old:
```
# Road A: the prime parts never exceed f_p, deeper levels never help in shape (S11), and K_odd ≤ 0.6608872972 (28 November 2026, a fresh instance)
```
New:
```
# Road A: the prime parts never exceed f_p, deeper levels never raise the bound in shape (S11), and K_odd ≤ 0.6608872972 (28 November 2026, a fresh instance)
```

**2. Head, "Status", second sentence.** The coordinator's instruction that came with the reports.

Old:
```
Refereed by nobody; not in Lean;
```
New:
```
Refereed by two fresh instances (the next paragraph); not in Lean;
```

**3. Head, "Status", on Lemma Q and Lemma U.** Referee A2, item 1.

Old:
```
the text's Lemma Q and Lemma U are not used (§4).
```
New:
```
the text's Lemma Q and Lemma U are not used by Theorems A and B; Corollaries C, D, E use them through the text's Theorem 2 (§4).
```

**4. Head, "Status", on the tests.** Referee A2, item 8.

Old:
```
Every lemma below was tested by exact counts (§3); no failure.
```
New:
```
Every lemma below was tested by exact counts (§3); no failure. Theorem B with R nonempty was met at 38 prime parts ([CH] of §3); referee A2's runs add 323 whole decorations, by its report.
```

**5. Head, a new paragraph after "Status".** The coordinator's instruction that came with the reports.

Old:
```
(nothing; added after: so a referee should attack Lemma 3 and Theorem B first (§5).)
```
New:
```
**Refereed.** Two fresh instances refereed the text as returned (`result.as-returned.md`) on 28 November 2026, each told to "assume it is wrong" (the message quoted at the head of each report). Referee A1 had the prime parts: by the title of its report, "Lemma 1, Lemma 2, Lemma 3, Theorem A, fact (α) at prime powers". Its verdict, in its words: "I found no gap, no wrong step, no wrong number and no counterexample in my part. All required changes are to credits and wording; none changes a statement or a constant." (`../report-referee-a1.md`.) Referee A2 had, by the title of its report, "Theorem B, the numbers, Corollaries C, D, E, and an attack from outside". Its verdict, in its words: "I found no gap, no wrong number and no counterexample in my part. Theorem B's bookkeeping is right as written, every number recomputes to the digits given, and no decoration in my runs exceeded SQ(𝒫) on any modulus. The required changes are about what the statements rest on and about credits; none changes a statement or a constant." (`../report-referee-a2.md`.) What each did not read or check is in section 5 of its report; in short, in their words. A1: "Not checked: Proposition S's bound for composite e, Corollary Y, (P2); Theorem B's Ω_p ≤ U·f_p, U, the monotonicity of SQ(𝒫); Corollaries C, D, E; Theorem 2 for the other shapes; Proposition B; C_0."; "The proofs of (T5) and (T6) not read"; the first text's proofs of Lemma C and Lemma E° "read once, not refereed"; "The author's programs: not run."; "Reach of the tests: no p ≥ 11 as the prime of the new case of Lemma 3; no modulus with three primes ≥ 5; exhaustive runs stop at 6 elements on Z_25, 4 on Z_49, 3 on Z_125." A2, not tested: "The new case of Lemma 3 through a composite e in shape (S11): it needs 26 elements."; "Three primes beyond the 42 lifts on Z_5775."; "Primes ≥ 11 on non-squarefree moduli."; "Theorem B near its constant with R nonempty."; not read: "The proofs of Lemma X (read once), Lemma Y, Corollary Y, Lemma C, Lemma E°, Lemma N, (T5), (T6), Proposition P, Theorem L, and the third text's Theorem 1."; "I did not recheck the text's Theorem 2."; and of Lemmas 1 to 3 and Theorem A, which are the other referee's and which it redid by hand: "That is one reading, not a refereeing." Referee A1 required four changes and referee A2 eight. All twelve are made, with the offered points that I took after checking them, and listed in §8, "Changes after the referees' reports", each with its place, the old wording, the new wording and the referee. **The referees have not yet read the changes.**
```

**6. §1, the definition of the single structure.** Referee A1, item 3.

Old:
```
means: for some j ≥ 0, every element of D° is ≡ 0 (mod p^j)
```
New:
```
means: for some j ≥ 0 with p^(j+1) | L′, every element of D° is ≡ 0 (mod p^j)
```

**7. §1, Lemma 1, its parenthesis.** Referee A1, item 1, and referee A2, item 4 (second point).

Old:
```
(For p = 3, j = 0 this is the text's remark after Lemma T.)
```
New:
```
(Credit: this is (K1) as the night text states it in its §1, where by that text's own words it is one of "Two consequences (both in its §2, §6)" of the text before it (`../../quarter/two/result.md`, which referee A1 did not open and of which I read no line: I searched it by command for the strings "(K1)" and "P(A_c = 0) = 0", and it has neither), "P(A_c = 0) = 0 if R = 1", with the value at the zero cell (first text, (1.2)), written through Lemma S; the night text's §10 ("What is not proved, and what I am least sure of") has the remark "a single element in a class stops every deeper level"; for p = 3, j = 0 it is the text's remark after Lemma T. See "Whose is what" in §4.)
```

**8. §1, Theorem B, its title and the words "its pattern".** Referee A2, items 7 and 3.

Old:
```
> **Theorem B (deeper levels never help in shape (S11)).** In the setting of Proposition S let 𝒫 be the set of the primes of L′ and R the set of those p ∈ 𝒫 for which some e with two primes or more and A_e + B_e > 0 has p at rank 2 or more in its pattern. Then
```
New:
```
> **Theorem B (deeper levels never raise the bound in shape (S11)).** In the setting of Proposition S let 𝒫 be the set of the primes of L′ and R the set of those p ∈ 𝒫 for which some e with two primes or more and A_e + B_e > 0 has p at rank 2 or more in its pattern (the pattern of e for B°). Then
```

**9. §1, Corollary C.** Referee A2, items 1 (what it rests on; its wording) and 6 (3.624 for 3.63).

Old:
```
> **Corollary C ((T1), (T2), and K_odd).** With the text's Theorem 2 for the other seven shapes (the largest bound there is 0.656564): **K_other(D) < 0.6608872972 for every decoration D on every odd modulus**, and with the text's Proposition B **0.6608872609 < K_odd ≤ 0.6608872972**: an interval of length less than 3.63·10^(−8) (before: 0.00096).
```
New:
```
> **Corollary C ((T1), (T2), and K_odd).** Given the text's Theorem 2 (which uses its Lemma Q and, for five shapes, the third text's Theorem 1) and its Proposition B: with the text's Theorem 2 for the other seven shapes (the largest bound there is 0.656564), **K_other(D) < 0.6608872972 for every decoration D on every odd modulus**, and with the text's Proposition B **0.6608872609 < K_odd ≤ 0.6608872972**: from the family's value 0.6608872609462 to SQ, an interval of length less than 3.624·10^(−8) (before: 0.00096).
```

**10. §1, Corollary D, its first sentence.** Referee A2, item 1.

Old:
```
> **Corollary D (exact maxima on moduli with few primes).** If 105 | L and L has no prime other than 3, 5, 7,
```
New:
```
> **Corollary D (exact maxima on moduli with few primes).** Given the text's Theorem 2 (which uses its Lemma Q and, for five shapes, the third text's Theorem 1) and its Proposition B: if 105 | L and L has no prime other than 3, 5, 7,
```

**11. §1, Corollary D, its parenthesis.** Referee A2, item 4 (fourth point).

Old:
```
(SQ({5, 7}) = 337/512, SQ({5, 7, 11}) = 86549/131072, and Proposition B's family attains them.)
```
New:
```
(SQ({5, 7}) = 337/512, SQ({5, 7, 11}) = 86549/131072, and Proposition B's family attains them. That the proof's number equals the family's value for the primes up to 5, up to 7 and up to 11 is referee B's remark in the text's §13, for squarefree moduli.)
```

**12. §1, Corollary E, its second sentence.** Referee A2, items 1 and 5, and its offered form (taken after checking; the proof is in §2).

Old:
```
Hence a decoration with K_other > 0.6608872609462 (the value of Proposition B's ten primes) is of shape (S11), each of 5, 7, 11, 13, 17, 19, 23 divides L′, and D° has the single structure at each of them.
```
New:
```
Hence, given the text's Theorem 2 (which uses its Lemma Q and, for five shapes, the third text's Theorem 1) and its Proposition B, a decoration with K_other > 0.6608872609462 (the value of Proposition B's ten primes) is, after the division by 3, of shape (S11), each of 5, 7, 11, 13, 17, 19, 23 divides L′, and D° has the single structure at each of them. (Referee A2's form, offered by it and by its report the form it tested: K_other(D) ≤ SQ(𝒫) − (1/4)·Σ f_p over all p ∈ 𝒫 without the single structure at once; attained on Z_75.)
```

**13. §1, "Which step each bears on".** Referee A2, items 4 (first, third and fifth points) and 6; referee A1, item 2.

Old:
```
Theorem A: the term H of the accounting (Road A as set). Theorem B and Corollary C: (T1) and (T2), both in full if the proofs stand (the terms H and "patterns with a prime of rank ≥ 2" both go; what is left of C_0 is the patterns with all ranks 1). Corollaries D, E: (T3), partially: K_odd is the supremum of the family if and only if no decoration with the single structure at 5, …, 23 beats it; the 3.63·10^(−8) left is, in my expansion, the family's loss by coincidences (3.4155·10^(−8) for the primes up to 23 or up to 31, by the text's `after_referees.out`) and the patterns with all ranks 1 and an even number (four or more) of primes, counted whole here where the family has them at half weight (2.0503·10^(−9), `anum.out`).
```
New:
```
Theorem A: the term H of the accounting (Road A as set; its inequality and the question of equality were set in the brief, see "Whose is what" in §4). Theorem B and Corollary C: (T1) and (T2), both in full if the proofs stand (the terms H and "patterns with a prime of rank ≥ 2" both go; what is left of C_0 is the patterns with all ranks 1); Theorem B's conclusion is the brief's (T2). Corollaries D, E: (T3), partially: K_odd is the supremum of the family if and only if no decoration with the single structure at 5, …, 23 beats it; the 3.624·10^(−8) left is, in the brief's expansion (`../brief-kodd2-COMMON.md`: the patterns with an even number, four or more, of primes counted whole against half, and the coincidences; only the numbers are mine or the text's), the family's loss by coincidences (3.4155·10^(−8) for the primes up to 23 or up to 31, by the text's `after_referees.out`), the patterns with all ranks 1 and an even number (four or more) of primes, counted whole here where the family has them at half weight (2.0503·10^(−9), `anum.out`), and, which the sentence left out (referee A2), the primes above 31, about 3.4·10^(−11) (its number; it is what the other two numbers leave of the 3.624·10^(−8)).
```

**14. §1, "A form that combines with the other roads", two sentences at its end.** The coordinator's message that came with the reports (its facts; I have not read the two texts and nothing here leans on them).

Old:
```
(nothing; added after: Any bound for the last sum (Road B) can be put in there directly.)
```
New:
```
By the coordinator's word, Road B's text (refereed in two looks: no gap) proves by another argument that the patterns with exactly two primes and a rank ≥ 2 are paid for by the pattern p·q at half weight (its Theorem P). By the coordinator's word, Road C's text (refereed in two looks: no gap) has the squarefree case written out and the family's supremum c* = 0.6608872609803322459… by an exact formula. I have read neither text, and nothing here leans on them.
```

**15. §2, the paragraph on (α).** Referee A2, item 2 (its wording).

Old:
```
Of (α) I use only the case e = p^i, which has a proof from the criterion (F1) of the third text alone: *Let p^i | L″.
```
New:
```
For the prime parts I use only the case e = p^i, which has a proof from the criterion (F1) of the third text alone; Theorem B uses (α) at composite e as the text has it (Lemma X). The case e = p^i: *Let p^i | L″.
```

**16. §2, proof of Lemma 3, the case of D*.** Referee A1, item 4 (its wording).

Old:
```
D* is a decoration on Z_(L″), p^(j+2) | L″; let n*_t be the number of its elements
```
New:
```
D* is a decoration on Z_(L″); p^(j+2) | L″ because e | L″; D* is reduced modulo L″, not divided, so the residues of its elements modulo p^(j+2) are those of the elements of D; let n*_t be the number of its elements
```

**17. §2, proof of Lemma 3, a remark at its end.** Referee A1, offered and not required; taken after checking by hand and by counting.

Old:
```
(nothing; added after: part_p ≤ (27/64 + 1/15 + 1/240)·f_p = (473/960)·f_p < (137/240)·f_p. ∎)
```
New:
```
*Referee A1's remark (its words):* "when t_2 exists, b_1 ≡ b_2 (mod p^(j+2)) lies in the same class, so n_(t_2) ≥ 2 and, being odd, ≥ 3. Thus in the new case every n_t ≥ 3 and any factor may be left out." I agree (b_1 and b_2 are two elements of D°, and p^(j+2) divides L″, which divides b_1 − b_2); counted: every n_t ≥ 3 in all 1,584 decorations of the new case met by `acheck_ref.py` (264 on Z_147, 395 on Z_25, 925 on Z_75; 1,319 of them with a value of D* only; failures: 0).
```

**18. §2, proof of Theorem B, its first sentence.** Referee A2, item 3 (the two lines are its words, from section 1 of its report).

Old:
```
has p at rank ≥ 2, so p^(i_1+1) | e by (P2), and Lemma 3 gives part_p ≤ (137/240)·f_p.
```
New:
```
has p at rank ≥ 2 in its pattern for B°, so p^(i_1+1) | e by (P2), and Lemma 3 gives part_p ≤ (137/240)·f_p. (Why rank ≥ 2 gives p^(i_1+1) | e, in referee A2's words: "A live level and a rank depend only on the classes modulo p^i with i ≤ v_p(e). For e | L″ these are the same for B° and B*, because p^(v_p(e)) | L″. That is what (β) says, for every e | L″. A fully live e has v_p(e) live, so rank ≥ 2 means a live level of B° below v_p(e), hence i_1 < v_p(e). Levels of p above v_p(L″) may be live for B° only, but they do not enter.")
```

**19. §2, proof of Corollary C, a sentence at its end.** Referee A2, item 1.

Old:
```
(nothing; added after: Theorem L: √(2/π)·K_odd; the two products are in `anum.out`.)
```
New:
```
What the corollary rests on beyond Theorems A and B is in §4: the text's Theorem 2, which uses its Lemma Q and, for five shapes, the third text's Theorem 1, and its Proposition B.
```

**20. §2, proof of Corollary E, its end.** Referee A2, item 5 and its offered form with its example (taken after checking).

Old:
```
and a decoration of another shape has K_other < 0.656564. ∎
```
New:
```
and a decoration of another shape (after the division by 3) has K_other < 0.656564. *Referee A2's form:* a prime of R has not the single structure (with it no e with p^(i_1+1) | e has a value, Theorem A), and 0.40768 > 1/4; for p ∈ 𝒫 ∖ R without the single structure f_p − part_p ≥ f_p/4 (Theorem A); so the display of Theorem B gives K_other(D) ≤ SQ(𝒫) − (1/4)·Σ f_p over the p ∈ 𝒫 without the single structure. Attained (referee A2's example, recomputed with my library, `acheck_ref.out`): [0, 3, 3, 3, 25, 27, 50, 51, 54] on Z_75 has K_other = 19/32 = SQ({5}) − f_5/4. ∎
```

**21. §3, a new paragraph at its end.** The coordinator's instruction that came with the reports (what the referees' tests add; all of it by their reports).

Old:
```
(nothing; added after: (4) The tail arithmetic of `anum.py` (a few lines).)
```
New:
```
**What the referees' tests add to this reach, by their reports** (their programs are in `../referee-a1/` and `../referee-a2/`; I have not run them, and the numbers are copied from the reports). *Referee A1*, by its report: "Large decorations on moduli prime to 3 (`rtarget.py`, 19 to 60 elements): 3,181 built, all in the new case of Lemma 3 with the hypothesis certified at a composite e", on Z_175, Z_275, Z_875 (p = 5) and Z_245, Z_539 (p = 7); "In 1,443 the certificate is for D°; in 1,738 it is for D* only, D° holding an odd number of copies of one residue. This is the case the author could not reach" (my points (1) and (2) above). There part_p is counted from the residues modulo the powers of p, and the hypothesis "is certified by one explicit signing whose value at the composite e is verified by reduction modulo Φ_e". The largest part_p/f_p it met in the new case on moduli prime to 3: 3125/16384 (p = 5) and 303125/4194304 (p = 7), against 137/240. Over all its runs it reports 2,790,180 prime parts, equality 324,028 times, "each with the single structure, never the reverse", and "Largest part_p/f_p without the single structure: exactly 3/4": its example {1, 1, 1, 2, 3, 4} on Z_25 with the two copies of 1 marked has part_5 = 3/32 (recomputed with my library, `acheck_ref.out`), so the 3/4 of Theorem A is attained. It notes that my test line "at least p − 2 of them ≥ 3" is "true but weak"; the stronger line (every n_t ≥ 3) is counted in `acheck_ref.out` (§2, end of the proof of Lemma 3). *Referee A2*, by its report: "No failure in 245,117 decorations", whole decorations of shape (S11) with K_other counted on Z_L itself, on Z_75, Z_375, Z_525, Z_735, Z_1575, Z_2625, Z_3675 and Z_5775, the longest of 36 elements; "R nonempty: 323 decorations" (my runs: 38 prime parts in [CH]), the nearest to the bound of Theorem B being 0.0196 below it, a decoration of 24 elements on Z_735 with K = 20507/32768 (recomputed with my library, `acheck_ref.out`); the hypothesis of Lemma 3 in 1,064 decorations; and from outside, in any shape, 211,496 evaluations on Z_315 and 214,876 on Z_525 with nothing above 337/512 (Corollary D). On Z_735, where the largest K_other of my `as11.py` run was 161/256, it met 337/512 = SQ({5, 7}) 2,812 times, "also by decorations that are not 7 times a decoration on Z_105" (its example of 13 elements recomputed with my library: 337/512, `acheck_ref.out`), and nothing above it; my `aclimb.py` run on Z_735 has 337/512 too (275 times, above).
```

**22. §4, first point, its last sentence.** Referee A2, item 1 (the facts after the colon are its words).

Old:
```
NOT used: Lemma Q, Lemma U (both read), the term H, the number 0.661843.
```
New:
```
NOT used by Theorems A and B: Lemma Q, Lemma U (both read), the term H, the number 0.661843. Corollaries C, D, E do use them, through the text's Theorem 2; in referee A2's words: "all seven of its other bounds use Lemma Q through (1.3), hence Lemma U"; "(OO), (E0), (EE) also use the third text's K_other ≤ 1/2 on powers of 3"; "(M0), (M2) use its K_same < 7/6, which rests on 309/8192"; "By its report, the text's referee B checked the seven shapes line by line and the K_other half of that Theorem 1. The K_same half it "read once, not checked"." (that report has these words, under "Third text"; looked up); "The room has shrunk: (OO) is 0.004323 below the new constant (0.005279 below the old), (M0) 0.024249."
```

**23. §4, "Whose is what", from the sentence on Lemma 1 to the end.** Referee A1, items 1 and 2; referee A2, item 4. For the credit of Lemma 1 the two referees ask for the same thing in different words; I took referee A1's wording, the fuller one, and added the place that referee A2 names.

Old:
```
Lemma 1 for p = 3 is the text's remark after Lemma T. Mine, as far as I can see from the texts I read: Lemma 1 for every prime, Lemma 3, the equality statement of Theorem A, Theorem B with its bookkeeping, Corollaries D and E, the programs and tests. I searched the texts for none of these beyond the places named; a referee should not take "mine" for more than that.
```
New:
```
Lemma 1 is (K1) as the night text states it in its §1, where by that text's own words it is one of "Two consequences (both in its §2, §6)" of the text before it (`../../quarter/two/result.md`, which referee A1 did not open and of which I read no line: I searched it by command for the strings "(K1)" and "P(A_c = 0) = 0", and it has neither) with the value at the zero cell (first text, (1.2)), written through Lemma S; for p = 3 it is the text's remark after Lemma T. Its use for the trade-off (Lemma 3) is mine. (This is referee A1's wording. Referee A2 names a second place in the night text, its §10 ("What is not proved, and what I am least sure of"): "one multiset cannot make all patterns expensive at once (a single element in a class stops every deeper level); a recursion on the tree, as in the first text, would see that"; in referee A2's words, "Lemma 1 is that remark made a statement for values". I looked both places up in `../../root/one/result.md` before writing this: (K1) is in its §1, which I had listed as read, and says "P(A_c = 0) = 0 if R = 1".) The statements were set in the brief (`../brief-kodd2-COMMON.md`; looked up): its Road A states Theorem A's inequality and asks "is equality possible only at rank 1?"; its (T2) is Theorem B's conclusion, and the words "paid for" are from its Road B ("should carry nothing that the squarefree ones have not paid for"); the expansion of what is left between the bound and the family (the even patterns counted whole against half, and the coincidences) is the brief's as well. The answers and the proofs are mine. That the proof's number equals the family's value for the primes up to 5, up to 7 and up to 11 is referee B's remark in the text's §13, for squarefree moduli (looked up). Mine, as far as I can see from the texts I read: Lemma 3, the proof of Theorem A with the answer to the question of equality, the proof of Theorem B with its bookkeeping, Corollary D for every modulus with those primes, Corollary E (its sharper form with the sum is referee A2's), the programs and tests. I searched the texts for none of these beyond the places named; a referee should not take "mine" for more than that.
```

**24. §7, the list of files.** Mine (the new files).

Old:
```
`part1.txt`, `part2.txt`, `part3.txt` (the pieces of this text) and `result.md` (this text).
```
New:
```
`part1.txt`, `part2.txt`, `part3.txt` (the pieces of the text as returned), `result.as-returned.md` (the text as returned; the coordinator's copy, untouched), `acheck_ref.py`, `acheck_ref.out` (the checks of the referees' offered points and examples, made after their reports), `edit_after_referees.py` (which made the changes of §8 and wrote their list from the same strings) and `result.md` (this text).
```

**25. New §8** (this section).

**Where each required item went.** Referee A1: item 1 → changes 7 and 23; item 2 → changes 13 and 23; item 3 → change 6; item 4 → change 16; its offered remark → change 17. Referee A2: item 1 → changes 3, 9, 10, 12, 19, 22; item 2 → change 15; item 3 → changes 8 and 18; item 4 → changes 7, 11, 13, 23; item 5 → changes 12 and 20; item 6 → changes 9 and 13; item 7 → changes 1 and 8; item 8 → change 4; its offered form of Corollary E and its examples → changes 12, 20 and 21. The coordinator's instructions → changes 2, 5, 14 and 21 (the paragraph of §3 on the referees' tests). Mine → change 24 (the list of files).

**Changes after the referees' second looks.** Both referees read the text as changed above (`result.as-at-second-look.md`); their second reports are `../report-referee-a1-2.md` and `../report-referee-a2-2.md`, each "passed with replacements", four each. The following was changed, word for word as they and the coordinator give it, with one exception that is said at its place (S6), and nothing else. The copies of the earlier wording inside this section (in the "New" of entries 4, 5, 15 and 21 above) are left as they were: they are the record of the first round; the "New" of entries 7 and 23 follow the credit of (K1) and the place of the remark, as referee A1 says. This list is written by `edit_after_second_looks.py` from the strings with which it made the changes. The referees have not read these replacements as made.

**S1. Head, "Status", after "nothing searched in print (no network)."** The coordinator's message that came with the second reports (its sentence, word for word).

Old:
```
nothing searched in print (no network).
```
New:
```
nothing searched in print (no network). A search in print made for the coordinator after this text was written (by its report, which I have not read) found that Lemma 1 follows in one line from Theorem 1 of Conway and Jones (1976) and from Theorem (2.2) of Lenstra's survey (1979); so Lemma 1 is not new, also outside these texts.
```

**S2. Head, "Status", on the 323.** Referee A2, second look, replacement 4.

Old:
```
referee A2's runs add 323 whole decorations, by its report.
```
New:
```
referee A2's runs add 323 whole decorations (repetitions are possible along its climbs), by its report.
```

**S3. Head, "Refereed", on what referee A2 redid by hand.** Referee A2, second look, replacement 1.

Old:
```
and of Lemmas 1 to 3 and Theorem A, which are the other referee's and which it redid by hand: "That is one reading, not a refereeing."
```
New:
```
and of Lemmas 1 to 3 and Theorem A, which are the other referee's, and of which it redid by hand Lemma 1's proof and the steps of Lemma 3: "That is one reading, not a refereeing."
```

**S4. Head, "Refereed", referee A2's limits.** Referee A2, second look, replacement 2.

Old:
```
"Theorem B near its constant with R nonempty."; not read: "The proofs of Lemma X
```
New:
```
"Which patterns occurred: I did not tabulate rank 3 or two primes at rank ≥ 2."; "Theorem B near its constant with R nonempty."; not read: "The author's programs other than the first 60 lines of `anum.py`."; "The proofs of Lemma X
```

**S5. Head, "Refereed", its last sentence.** The coordinator's message that came with the second reports (its two sentences, word for word; the parenthesis after them is mine).

Old:
```
**The referees have not yet read the changes.**
```
New:
```
Both referees read the changes at a second look and each passed the text with four replacements, which are made word for word; they have not read the replacements as made. Asked whether Corollary C is proved by the text given the statements that it quotes from the earlier texts, each answered yes in its judgement; what each yes rests on and what each takes as given is in its second report (`../report-referee-a1-2.md`, `../report-referee-a2-2.md`): each checked its own half line by line and has the other's verdict for the other half, and neither rechecked the earlier text's Theorem 2. (One clause of referee A1's first replacement is made otherwise, because as worded it was not true of me: see the end of §8.)
```

**S6. §1, Lemma 1's parenthesis; §4, "Whose is what"; and, following as referee A1 says, the "New" of §8's entries 7 and 23: the credit of (K1).** Referee A1, second look, replacement 1 (it corrects referee A1's own wording). Made word for word but for one clause: for its "which neither I nor referee A1 opened" I put what is true of me, since after the first reports I searched that file by command for two strings (the search printed nothing, and I read no line of it).

Old:
```
the night text's (K1)
```
New:
```
(K1) as the night text states it in its §1, where by that text's own words it is one of "Two consequences (both in its §2, §6)" of the text before it (`../../quarter/two/result.md`, which referee A1 did not open and of which I read no line: I searched it by command for the strings "(K1)" and "P(A_c = 0) = 0", and it has neither)
```

**S7. §1, Lemma 1's parenthesis, and the "New" of §8's entry 7: where the remark is.** Referee A1, second look, replacement 2.

Old:
```
the night text's closing discussion
```
New:
```
the night text's §10 ("What is not proved, and what I am least sure of")
```

**S8. §4, "Whose is what", and the "New" of §8's entry 23: where the remark is.** Referee A1, second look, replacement 2.

Old:
```
its closing discussion
```
New:
```
its §10 ("What is not proved, and what I am least sure of")
```

**S9. §2, the paragraph on (α).** Referee A1, second look, replacement 4.

Old:
```
For the prime parts I use only the case e = p^i,
```
New:
```
For the prime parts I use only the case e = p^i of (α),
```

**S10. §3, last paragraph, the 324,028 equalities.** Referee A1, second look, replacement 3 (an insertion).

Old:
```
equality 324,028 times,
```
New:
```
equality 324,028 times, (a prime part being a decoration with a marked pair and a prime ≥ 5 of its modulus; 298,070 of these equalities are from its runs around the single structure, whose decorations are, by its report, "not necessarily distinct"),
```

**S11. §3, last paragraph, the kind of referee A2's count.** Referee A2, second look, replacement 3.

Old:
```
the longest of 36 elements;
```
New:
```
the longest of 36 elements (in its words: "Repetitions are possible along climbs."; "For all but 753 of them every term of Theorem B was computed from D° and D*.");
```

**S12. §8, its head.** The coordinator's message that came with the second reports (its two sentences, word for word; the parenthesis after them is mine).

Old:
```
**The referees have not read these changes.**
```
New:
```
Both referees read the changes at a second look and each passed the text with four replacements, which are made word for word; they have not read the replacements as made. Asked whether Corollary C is proved by the text given the statements that it quotes from the earlier texts, each answered yes in its judgement; what each yes rests on and what each takes as given is in its second report (`../report-referee-a1-2.md`, `../report-referee-a2-2.md`): each checked its own half line by line and has the other's verdict for the other half, and neither rechecked the earlier text's Theorem 2. (One clause of referee A1's first replacement is made otherwise, because as worded it was not true of me: see the end of §8.)
```

