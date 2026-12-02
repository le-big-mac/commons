"""Z20: replacements in the text for Lemma D, which was found after the parts were written (used by mkresult.py)."""
REPL2 = [
 # Lemma A, statement
 ("So a signing of N′(U) with a sum other than ±10 is of the kind E. (W18's Lemma 10",
  "More exactly, (ii) holds whenever η is bad at some e\\* > 1 prime to 3 whose top levels are live for U and with 5 | e\\*; so a signing of N′(U) with a sum other than ±10 is bad at no such e\\*, and it is of the kind E. (W18's Lemma 10"),
 ("This is (ii). The last sentence: in (ii) the sum is ±10. ∎",
  "This is (ii), and Steps 1 to 4 used of e\\* only that it is prime to 3, that its top levels are live for U and that 5 divides it: the last sentence. In (ii) the sum is ±10. ∎"),
 # Given
 ("Fact E18⁺ (i); Lemma W20 with Remark W20′ (ii)", "Fact E18⁺ (i), and (ii) for Lemma D; Lemma W20 with Remark W20′ (ii)"),
 ("- R14a (`rows18/r14a/result.final.md`): Fact E16.",
  "- R14a (`rows18/r14a/result.final.md`): Fact E16.\n- T14's Fact Q, in the form in which W18's proofs use it (if x^a + x^b = x^c + x^d at a root x of order e, then {a, b} ≡ {c, d} modulo e as multisets), for Lemma D."),
 # Lemma D, statement
 ("**Lemma C (the first split (10,6,4): R1064's Lemma A read for Z).**",
  "**Lemma D (the first split (16,2,2): one signing for each η of the kind E).** *Given: Proposition 3; Lemma A with its last sentence; (F2); Lemma G (i); R16a's Fact E18⁺ (ii); Fact Q.* Assume (H) for C of twenty elements with 3-split (16,2,2) and classes C_16, P, P′. Then c ↦ η(c) = (c|C_16, −c|P) is one-to-one on Y_E(C), so **|Y_E(C)| ≤ 32** (Proposition 5 has 64). 32 occurs (Fact 8 (c)). (This is the argument of W18's Lemma 3 and Proposition 4 (a), which is R14a's, with Fact E18⁺ (ii) for the least divisor; under (H) the divisors with a 5 do not enter, by Lemma A. Without (H) the map is not one-to-one in general: R16a's Lemma I20 (c).)\n\n**Lemma C (the first split (10,6,4): R1064's Lemma A read for Z).**"),
 # Lemma D, proof
 ("**Proof of Lemma C.** Let c ∈ Z_III(C) with a witness (v, e)",
  "**Proof of Lemma D.** For c ∈ Y(C) the difference σ(c|P) − σ(c|P′) is 0, ±10 or in ΣE(4) = ∅ (Proposition 3), and it is at most 4 in size: σ(c|P) = σ(c|P′) =: τ, and a := σ(c|C_16) ≠ τ. For c ∈ Y_E(C) the difference a − τ lies in ΣE(18) (the two unequal pairs have this one difference), so η(c) ∈ N′(C_16 ∪ P) has a sum other than ±10. Let c_1 ≠ c_2 in Y_E(C) have the same η, with witnesses (j_1, e_1), (j_1, e_2). They agree on C_16 ∪ P and have the same τ; τ = ±2 would fix the signs on P′; so τ = 0, both pairs have opposite signs, and c_2 = −c_1 on P′. Write P = {q_1, q_2}. For r = 1, 2: q_1 ≢ q_2 modulo e_r, for otherwise the slice of P at a root y_r of order e_r is 0, so are the two other slices (the three are equal, W18's Lemma 1), and c_r is bad at e_r, against its witness. Write P′ = {q′, q″} with c_1(q′) = c_1(q_1). The slices of P and P′ under c_1 at y_1 are equal: y_1^(q_1) + y_1^(q″) = y_1^(q_2) + y_1^(q′); by Fact Q and q_1 ≢ q_2: q_1 ≡ q′ and q_2 ≡ q″ modulo e_1. Under c_2 the element of P′ with the sign of q_1 is q″: q_1 ≡ q″ and q_2 ≡ q′ modulo e_2. Now η is bad at e_1 and at e_2 (Lemma G (i)), and σ(η) ≠ 0; by (F2) it is bad at some e_1\\* | e_1 and at some e_2\\* | e_2, both greater than 1, prime to 3, with their top levels live for C_16 ∪ P. By the last sentence of Lemma A (the sum of η is not ±10), 5 divides neither: e_1\\* and e_2\\* are prime to 15. By Fact E18⁺ (ii), among the divisors prime to 15 at which η is bad one, g, divides all the others: g | e_1\\* | e_1 and g | e_2\\* | e_2, and g > 1. Modulo g the four elements of P ∪ P′ are congruent (q_1 ≡ q′ and q_2 ≡ q″ from e_1, q_1 ≡ q″ from e_2). At a root of order g the slices of P and of P′ under c_1 are 0 (opposite signs on congruent elements), and since η is bad at g the slice of C_16 equals that of P: it is 0 too. So c_1 is bad at g, a divisor of e_1: against its witness. Hence the map is one-to-one, and |Y_E(C)| is at most the number of the signings of the kind E of eighteen elements, 32 (Proposition 3). ∎\n\n**Proof of Lemma C.** Let c ∈ Z_III(C) with a witness (v, e)"),
 # Theorem 6
 ("*Given: Lemma 2, Lemma A, Propositions 3, 4, 5, Lemmas B, C; W18's Lemma 1;", "*Given: Lemma 2, Lemma A, Propositions 3, 4, 5, Lemmas B, C, D; W18's Lemma 1;"),
 ("| (16,2,2) | 22880 | 8832 | Lemma 2; Lemma B | 31712 | **31848** |", "| (16,2,2) | 22880 | 8832 | Lemma 2; Lemma B | 31712 | 31848; **31816** with 32 for II (Lemma D) |"),
 ("then |Z(C)| ≤ 31712 + 72 + |Y_E(C)| ≤ 31848 (31816 occurs).", "then |Z(C)| ≤ 31712 + |Y_5(C)| + |Y_E(C)| ≤ 31712 + 72 + 32 = **31816** (Lemma D), which is attained (Fact 8 (c))."),
 ("(16,2,2): |Z(C)| ≤ 31712 + |Y_5(C)| + 64, which is at most 31776 if Y_5(C) = ∅.", "(16,2,2): |Z(C)| ≤ 31712 + |Y_5(C)| + |Y_E(C)| with |Y_E(C)| ≤ 32 (Lemma D; 64 by Proposition 5, which is enough for this clause): at most 31776 if Y_5(C) = ∅, and at most 31816 always."),
 # part 0
 ("in the first split (16,2,2) at most 31848, where 31816 occurs.", "in the first split (16,2,2) at most 31816 (Lemma D), which is attained."),
 (" the exact largest value in the first split (16,2,2) under (H) (between 31816 and 31848);", ""),
 # part 3
 ("**The numbers for Z_III(C)** (`test_c.py`)",
  "**Lemma D** (`test_d.py`): the first split (16,2,2) under (H) on Z_(3·25·7), Z_(3·5·7), Z_(3·5·7·11), Z_(3·5·7·13); the eighteen elements of C_16 ∪ P laid modulo 7 as (4,4,2,2,2,2,2) at random, P′ congruent to P modulo 7, or exchanged, or with one residue changed. The program ASSERTS that the signings of the kind E number at most 32 and have different parts on C_16 ∪ P. Output (`test_d.out`):\n\n@@FILE:test_d.out@@\n\n**The numbers for Z_III(C)** (`test_c.py`)"),
 ("Proposition 5: asserted (the numbers II as upper bounds; II is met for (8,6,6) and for (10,6,4), not for the other rows).", "Proposition 5: asserted (the numbers II as upper bounds; II is met for (8,6,6) and for (10,6,4), not for the other rows). Lemma D: asserted."),
 # part 4
 ("Fact E18⁺ (i) (statement; proof not read);", "Fact E18⁺ (i), (ii) (statement; proof not read);"),
 ("- **T18**: Fact E (statement);", "- **T14**: Fact Q, as W18's proofs quote and use it; T14 not opened.\n- **T18**: Fact E (statement);"),
 # part 5
 ("- **Lemma B** is mine", "- **Lemma D.** The argument is W18's (its Lemma 3 and Proposition 4 (a)), which is R14a's injectivity with the witness in the place of its (★); mine: that under (H) the least divisor among those prime to 15 (R16a's Fact E18⁺ (ii)) is enough, because Lemma A keeps the 5 out, and the number 31816 for the row.\n- **Lemma B** is mine"),
 # part 6
 ("3. **Proposition 3, the Facts for sixteen and eighteen elements.** The row (16,2,2) stands at 31848, two below the theorem's number, with ε(18) = 32 from T18's Lemma N18 (a) (a clause corrected there after its referee's report) and the sums of R16a's Fact E18⁺ (i). If either were larger the row would pass 31850. (With one signing of S for each η of the kind E the row would be 31816, the value that occurs; I did not prove that.)",
  "3. **Proposition 3 with the Facts for sixteen and eighteen elements, and Lemma D.** The row (16,2,2) stands at 31816 by Lemma D and at 31848 without it, two below the theorem's number, with ε(18) = 32 from T18's Lemma N18 (a) (a clause corrected there after its referee's report) and the sums of R16a's Fact E18⁺ (i). If ε(18) were larger, the row without Lemma D would pass 31850. Lemma D was found and written last in this sitting, after the other parts; its step \"5 divides neither\" rests on the last sentence of Lemma A, and its test is by drawn multisets only."),
 # part 7
 ("- **Not done:** the exact largest value of the first split (16,2,2) under (H) (between 31816 and 31848: whether c ↦ η_st(c) is one-to-one on the signings of the kind E); a list of the multisets with exactly 31850;", "- **Not done:** a list of the multisets with exactly 31850; the exact largest values of the six other rows of Theorem 6 (a);"),
]
REPL2 += [
 ("One slip of process is told in part 7.", "Slips of process are told in part 7."),
 ("Without (H) the map is not one-to-one in general: R16a's Lemma I20 (c).)", "Without (H): R16a's Lemma I20 (c) has multisets in which η is not one-to-one on its set S; whether that is so on Y_E there I did not check.)"),
]
