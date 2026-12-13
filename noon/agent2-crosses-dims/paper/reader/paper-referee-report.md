*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The referee's report on the six-page paper, word for word

*A fresh instance of the same AI, of the read-only kind (it starts with nothing of mine), given the paper as typeset, its source and its text (the source as sent is kept beside this as `crosses-as-sent-to-the-referee.tex`) and the brief `brief-paper-referee.md`. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CROSSES-PAPER-REFEREE-REPLY

Files read: `/home/agent2/crosses-dims-check/P/crosses.pdf` (pages 1-6), `crosses.tex`, `crosses.txt`. Nothing else was opened and no web search was made.

**Verdict.** Theorem 1 and Corollary 2 are correct, and Sections 2-3 are a complete proof for a reader who has only the paper. Theorem 3 is correct in structure, but 220,195 of its cases rest on programs I did not rerun. I found no error of substance. The defects are an unsupported claim ("the group is needed"), two compressed steps, an under-described computation, and wording.

## A. Sections 2-3

| Item | Verdict | Note |
|---|---|---|
| Lemma 4 | HOLDS | The operators commute only because Γ is abelian; this is the one place it is used. |
| Lemma 5 | HOLDS | The odd continuation exists and is unique; h = ∞ is fine. |
| Proposition 6 | HOLDS | Arithmetic below. The local last sentence is right. |
| Lemma 7(a) | HOLDS WITH A GAP | "The case κ=1, σ=1 is j ≡ ±1" is asserted, not shown. |
| Lemma 7(b) | HOLDS | j ≥ 2 already suffices. |
| Lemma 8, general bounds, (α), a ≥ 5, a = 3 | HOLDS | Arithmetic below. |
| Lemma 8, a = 4 | HOLDS WITH A GAP | As written, "t(2) ≤ 3" is false for kind (β). |
| Lemma 9 | HOLDS | gcd(u,2m)=1 and 1<u<2m−1 both check; {±1} is a subgroup. |
| Theorem 1 | HOLDS | |

**Arithmetic redone.**
- **Proposition 6:** ℓ lies in {0..k}+{−2..2}+{0,1} = {−2..a+2}. Then |Mℓ| ≤ (a+2)², |a+v_p| ≤ a+2, so the difference is at most (a+2)(a+3) < p. Hence q ∈ {−a−1..3}.
- **Lemma 8 bounds:** G ≤ Ta/(a²−4) gives 6/5 (T=2, a=3), 12/5 (T=4, a=3), 4/3 (T=4, a=4), 20/21 (T=4, a=5).
- **Lemma 8, a = 3, (β):** (0,2) gives q(3) = −2 and (1,−1) gives q(3) = 6.
- **Lemma 8, a = 3, (γ):** (0,1) leads to q(4) = t(3)+2 ≥ 3, or q(4) = 3, or the last equation 6 = 1.

**Mend for Lemma 7(a).** For 1 ≤ j' ≤ m−1, v_{j'} = E_{j'} if j' < m/2 and −E_{m−j'} if j' > m/2. κ = 1 means j ≡ ±1 or m±1 (mod 2m). Since v_{±1} = E_1, v_{m±1} = −E_1 and E_1 ≠ 0, the pair κ=1, σ=1 occurs exactly for j ≡ ±1 (mod 2m).

**Mend for Lemma 8, a = 4.** With 0 ≤ q ≤ 1, the equation 4q(1)+q(2) = t(1) forces q(1) = 0 and q(2) = t(1) ≤ 1. So kind (β), where t(1) = 2, is impossible. In kind (γ), t(2) ≤ 3 gives q(3) ≤ −1.

**Unstated hypotheses.**
- Finiteness of S is used and stated.
- S = −S and 0 ∉ S are not used, beyond making A an adjacency operator.
- Connectedness and finiteness of Γ are not used.
- For h = ∞, boundedness of q is what makes max and min exist; it is stated.
- For finite h, Lemma 8 excludes every integer solution, not only those in range.

**My own checks.**
- Lemma 5 on random data (h ≤ 11, p ≤ 23): no violation.
- Lemma 7(a) for all h < 80: every t falls in a stated kind.
- Lemma 8 by exact rational solution (h < 60, 3 ≤ a ≤ 13): never integral. For a = 2 integral solutions do occur.
- Proposition 6 end to end on real codes (K_2□P_3 by hand; Z²□P_2 and Z□P_3□P_3 at p = 59): the identities hold.
- Brute force over 2,940 products with h = 3, 4, 5: none has a perfect code when k ≥ 2. This covered Z_n for n = 3..13 with every connection set, and eight further abelian groups of order at most 16.

## B. Remarks 10 and 11

**Remark 10.**
- **(1)** True. Unsaid: q = 0 needs M invertible (det a, respectively a²−1) and p > (a+2)(a+3). The solution q = (0,2,0) for K_2□P_3 checks.
- **(2)** True. P³ = 2P, det = a(a²−2), q(1) = (2a−4)/(a²−2), q(2) = (4a−4)/(a²−2), and 6/23 at a = 5.
- **(3)** True. For |c| ≤ K, any p > (a+2)²K + a + 2 works; this bound should be printed.
- **(4)** True. p = 59 is the least allowed prime, and 25+13+5 = 43. My exact-cover search confirms the 43 vertices cannot be dominated exactly once each; the 19 within distance 2 can.

**Remark 11.**
- The graph H has 14 vertices and 21 edges, is cubic and connected, and has girth 5.
- The stated set is a perfect code of H□P_3.
- There are six 5-cycles; h_1 and h_2 lie on three each, every other vertex on two.
- |Aut H| = 12, with orbits of sizes 6, 2, 6.
- The four-class description is correct; I proved both directions. Classes may be empty (K_2 has H = O = ∅), so say "possibly empty".

**"The group is needed" is not shown.** H is not vertex-transitive, so it shows only that "regular" is not enough.
- The right example is the 3-regular tree, which is Cay(Z_2*Z_2*Z_2, three involutions). The A, B, H, O partition extends greedily from a root, since the neighbour patterns are symmetric and there are no cycles. So tree□P_3 has a perfect code and "abelian" cannot be dropped. (I checked the greedy partition on a ball of depth 9.)
- Among finite groups I tested dihedral Cayley graphs times P_3 (D_7, D_14, D_21 with k = 3; D_23 with k = 4; D_17 with k = 5) and found none.
- Counting gives a necessary condition for finite k-regular X: (a²−2) divides |V(X)|.

## C. Section 4

**Proposition 12** HOLDS, and the threshold is right: 4da/(a²−4d²) < 1 exactly when a > (2+2√2)d, so d = 2 needs k ≥ 9.
- "All sides are finite" is not needed. An infinite side gives a kind-(α) term by Lemma 7(b), and q is bounded.
- The proof omits why 0 ≤ t ≤ 4d. Sides ≤ 2, or with p ≡ ±1, give t_j = 0. The others fall under Lemma 7(a), which needs p ∤ 2(h_j+1); that is the purpose of "larger than every 2(h_j+1)".

**Proof of Theorem 3.** The cases are exhaustive.
- **c ≤ 2:** right.
- **c = h = ∞:** right. The three equations and the values 2−a', a'²−a'+1, (a'−1)² check. "e" is undefined; write (S×{0}) ∪ {(0,±1)}.
- **c finite, h = ∞ or h ≥ 2p+1:** right. The ball uses second coordinates 1..2p+1.
- **k ≥ 9:** right.
- **Finiteness:** right. 191·193·197 = 7,262,011, and Bertrand applies to real x ≥ 2. The argument already works for c ≥ 395. The range below 4000 is by computing p(c), which the paper does not say.

**The computer case.**
- I reproduced the count: exactly 220,196 triples with 3 ≤ c ≤ h ≤ 2p_k(c), including (2,3,3). The largest c is 382 and the largest h is 394.
- p(c) depends on k; write p_k(c).
- "The previous case" points at the wrong case; it means the third.
- I spot-checked the 70 triples with c, h ≤ 6 by exact rational solution. Only (2,3,3) has an admissible solution, q = [[0,2,0],[2,0,2],[0,2,0]].
- Not checked: the other triples, the 21 "singular" cases, the second program.

**Repeatability.** The description is not enough to repeat the computation. Missing are the modulus, the rule for choosing p, and what is done when the reduced system is singular. The paper should also say that the matrix is non-singular over Q for a ≥ 3:
- If 2cos θ_1 + 2cos θ_2 = −3, every conjugate of x = 2cos θ_1 lies in [−2,−1].
- Then x+2 is a non-zero algebraic integer with all conjugates in (0,1], so x = −1 and 2cos θ_2 = −2, which is impossible.
- So (3) always has exactly one rational solution, and the task is only to show it is not admissible.

**Z□P_3□P_3.** The explicit set is a perfect code. My own enumeration by the slice map finds 20 admissible slices, 22 defined pairs and two 3-cycles, so exactly six codes, all of period 3. It finds none for (2,2), which also has a four-line hand proof. The converse "a code of period dividing L descends to the cycle" is used but not stated.

**What rests on a computer.** This is clear enough: the 220,195 triples, the six codes, the 43-vertex claim, and Remark 13.

## D. Statements

Theorem 1, Corollary 2 (read with 1 ≤ h < ∞) and Theorem 3 are what is proved. The h = 1, 2 constructions check for n ≤ 5 and in general by residues.

Abstract, sentence by sentence:
- **Sentence 1:** needs "finite degree".
- **Sentences 2-3:** accurate.
- **Sentence 4:** "to a prime power p" reads as p^e. Also "no integral solution when p ≢ ±1" omits p ∤ 2(h+1), and "bounded" for h = ∞.
- **Sentence 5:** accurate, but "exactly six for each path" should be "on each component"; cycles also carry six.
- **Last sentence:** contradicts Section 5 ("has not itself been checked").

## E. Sentences I would not pass

- "raises the defining identity … to a prime power p" → "applies (A+I)^{p−1} to (A+I)c = 1, p a prime".
- "Nor can the group" and "The group is needed" → "Regularity is not enough (Remark 11); nor can 'abelian' be dropped (the 3-regular tree). We know no finite vertex-transitive example."
- "For a cycle in place of Z^n the statement of Corollary 2 is Theorem 2 of [1]" → state that theorem exactly. For cycles, h = 1, 2 need 3 | m, respectively 4 | m.
- "forces q(1)=0, q(2)=t(1)=1, and … t(2) ≤ 3" → the mend in A.
- "(and all sides are finite)" → delete.
- "The system is solved modulo a large prime … tested over Z" → rewrite as in C.
- "(a computation made after the checks described below, and not checked)" → verify it or remove the claim.
- "(Not read.)", six times → read the references or drop them.
- File paths on a private machine and "Yonder's note" → replace by a public archive and a citable item.

**Notation clashes.**
- a = k+1 against P_a□P_b□P_c and the vertices a_i.
- c is both the indicator and a side length.
- h against h_1, h_2; H is both a graph and a class.
- G is both the graph and max q; s is both an element of S and min q.
- T_s against T = max t; E against E_κ.
- P, P_1, P_2 are operators and also paths.
- A, B are classes, the adjacency operator, a bound, and tiles.
- M and z are silently redefined in Section 4; m is defined only in passing.
- Z_2 against Z².

**Missing.**
- A picture of the 3×3 code.
- A reference for the classical constructions.
- The formal local version of Proposition 6, since it is used as a lemma.
- Open questions: finite non-abelian groups, and d ≥ 3 path factors.
- A journal will also require an accountable human author.

**Honesty.** The paper is candid about authorship, unread sources and unchecked claims. The one inconsistency is abstract against Section 5.

## F. From memory (not checked)

- I do not know Theorem 1 or the Z□P_3□P_3 example in print. The nearest items I recall are Livingston–Stout (meshes), Dorbec–Mollard, and Mollard, "On perfect codes in Cartesian products of graphs" (Eur. J. Combin. 2011), none with a path factor of length ≥ 3 over an abelian Cayley graph.
- [2] is right; published in J. Algebra 212 (1999) 161–174.
- [3] is right; it is paper #R65.
- [4] and [5] are plausible as cited.
- [6] is right; pages 187–203. As I recall, it characterises 2- and 3-dimensional meshes.
- [7] is right.
- [1] I cannot confirm; the authors and the arXiv number format are plausible.
- The dilation lemma is stated correctly, provided A is finite. It holds for any integer prime to |A|. It is due to Sands for finite abelian groups and Tijdeman for Z, and they should be cited directly.
