import re
d = 'parts/'
s = open(d + 'p1.md').read()
# Lemma M: add the second clause
old = "χ_m being the signing with − at m and + elsewhere.\n"
new = "χ_m being the signing with − at m and + elsewhere. **And every signing of N′(U) that is not bad at 5^(i_1) (the signings of N_7(U)) has sum ±2 or ±12** (seven signs against five, or twelve equal signs).\n"
assert old in s; s = s.replace(old, new)
old = "- (c) so **s_C ≤ 80 and |Z(C)| ≤ 8432 + s_C ≤ 8512**;\n"
new = "- (c) (the bound of (a) alone is 80 once (b) is used; (e) has 54);\n"
assert old in s; s = s.replace(old, new)
old = "So s_C > 36 needs a union A^c with a signing of N′ that is bad at 7^l·5^(i_1) and not at 5^(i_1); such a union has n_c ∈ {4, 6}, a live level of 7, and a class of at least six elements modulo 5^(i_1) (Lemma N12).\n"
new = ("\n- (e) if exactly one of the three unions has a signing of N′ with a sum other than ±10, then |S′(C)| ≤ 32; if exactly two, |S′(C)| ≤ 26; if all three, |S′(C)| ≤ 54 (by (a): then every n_c ≤ 6). So **s_C ≤ |S′(C)| ≤ 54 and |Z(C)| ≤ 8432 + s_C ≤ 8486 for every C with 3-split (6,6,6)**, and **|S′(C)| > 36 only if each of the three unions of two classes has a signing of N′ that is bad at 7^l·5^(i_1) and not at 5^(i_1)**; each union then has n_c ∈ {4, 6}, a live level of 7 and a class of at least six elements modulo its 5^(i_1) (Lemma N12). (No such multiset with s_C > 0 was met: part 3.)\n")
assert old in s; s = s.replace(old, new)
s = s.replace("for (b) the count of `exh15.py` and `p7b.py`; for (d) the enumeration `ftab.py`.*", "for (b) the count of `p7b.py`; for (d) the enumeration `ftab.py`.*")
s = s.replace("| (6,6,6) | 8432 + s_C ≤ **8512** | Proposition 7 | 8468 |", "| (6,6,6) | 8432 + s_C ≤ **8486** | Proposition 7 | 8468 |")
old = "So **|Z(C)| ≤ 8512 for every C** (this number uses neither remark), **and |Z(C)| > 8432 only if the 3-split is (6,6,6) with s_C > 0, (10,4,4) with s_C > 104, or (8,6,4) with s_C > 128** (given Remark N16′; without it also (14,2,2), up to 8444). The largest |Z(C)| lies between 8468 and 8512."
new = "So **|Z(C)| ≤ 8486 for every C given T14's Remark N14′, and ≤ 8498 without it** (neither number uses Remark N16′), **and |Z(C)| > 8432 only if the 3-split is (6,6,6) with s_C > 0, (10,4,4) with s_C > 104, or (8,6,4) with s_C > 128** (given Remark N16′; without it also (14,2,2), up to 8444). The largest |Z(C)| lies between 8468 and 8486 (8498)."
assert old in s; s = s.replace(old, new)
s = s.replace("Without them the numbers are 8444 for 8430 and 8498 for 8460; Theorem 8's 8512 and Theorems 9, 11 do not use them.", "Without them the numbers are 8444 for 8430 and 8498 for 8460 (and so 8498 for 8486 in Theorem 8); Theorems 9, 11 do not use them.")
s = s.replace("- A count by program, used as a step of proof in Proposition 7 (b) only: `exh15.py` (all multisets of Z_15 with classes (6,6,6) modulo 3 that can have a signing of S′; part 3).", "- Two computations used as steps of proof, in Proposition 7 only: `p7b.py` (exact counts of three multisets of Z_15, for (b)) and `ftab.py` (the largest value of a function of six integers, for (d)); part 3.")
s = s.replace("**Lemma M (twelve elements: N_5 by the sum).** *Given: Lemma N12 (N′ = N_5 ∪ N_7 with the definitions of its statement; \"no signing outside F_0 is bad at 7^l alone\"; |N′| ≤ 8); Tool 1; (★1), (★2); (8.4), (8.5), (8.6).*", "**Lemma M (twelve elements: N_5 and N_7 by the sum).** *Given: Lemma N12 (N′ = N_5 ∪ N_7 with the definitions of its statement; \"no signing outside F_0 is bad at 7^l alone\"; |N′| ≤ 8); Tool 1; (★1), (★2); (8.2), (8.4), (8.5), (8.6).*")
open(d + 'p1.md', 'w').write(s)
p = open(d + 'p2.md').read()
old = "*The last sentence:* N_5 ∪ N_7 = N′, one of the two is empty (Lemma N12), N′(U) is closed under negation and has at most 8 signings. ∎"
new = ("*N′ = {±χ_m}:* N_5 ∪ N_7 = N′, N′(U) is closed under negation and has at most 8 signings. *The sums of N_7.* Let η ∈ N′(U) not be bad at 5^(i_1); as above it is bad at 7^l·5^(i_1), G is a full group at level l of 7 with k ≥ 2 single elements, all of one sign v, and every other subclass T of G has r ≥ 3 elements with (η|T, −v) bad at 5^(i_1): σ(T) = v for r = 3 (8.4); σ(T) = −4v for r = 4 (8.5); σ(T) = v for r = 5 (8.6); σ(T) = v ± 5, that is 6v or −4v, for r = 6 (Tool 1: the sum of the seven signs is an odd multiple of 5). Outside G there are at most five elements, in subclasses V of groups that are not full, with η|V bad at 5^(i_1) and |V| ≠ 1, 3 (★1): σ(V) = 0 for |V| = 2, 4 ((8.2), (8.4)), ±5 for |V| = 5 (8.5). G has seven subclasses and at most twelve elements: k = 7 (five elements outside, one subclass of five): σ(η) = 7v ± 5; k = 6 with r = 4 (two outside) or r = 6 (none; r = 3 and r = 5 leave three and one outside): σ(η) = 6v − 4v, or 6v + 6v, or 6v − 4v; k = 5 with (r, r′) = (3,4) (none outside; (3,3) leaves one): σ(η) = 5v + v − 4v; k ≤ 4 needs thirteen elements. So σ(η) is 2v or 12v. ∎")
assert old in p; p = p.replace(old, new)
old = "(c) The values of n_c are 0, 4, 6, 8 (Lemma N12). The bound of (a) is largest, 96, for (8,8,8), where (b) gives 36, and next for (8,8,6): 80.\n"
new = "(c) The values of n_c are 0, 4, 6, 8 (Lemma N12). The bound of (a) is largest, 96, for (8,8,8), where (b) gives 36, and next for (8,8,6): 80.\n"
assert old in p
old = "So N_5(A^3) = ∅, and by the hypothesis N′(A^3) = ∅. ∎\n"
new = ("So N_5(A^3) = ∅, and by the hypothesis N′(A^3) = ∅.\n"
"(e) For ε ∈ S′(C) and two classes K_a, K_b with different sums, (ε|K_a, −ε|K_b) ∈ N′(A^c), so the difference d_ab = σ(K_a) − σ(K_b) is 0 or the sum of a signing of N′(A^c): 0 or ±10 if A^c has no signing of N′ with another sum; 0, ±2 or ±12 if it has one (then N_5(A^c) = ∅ by Lemma N12, and Lemma M gives the sums); and n_c ≤ 6 in that case (|N_7| is 0, 4 or 6). *Exactly one such union, A^3.* d_12 = d_13 − d_23 is in {0, ±10, ±20} and in {0, ±2, ±12}: d_12 = 0, so K_3 is the class whose sum differs, and by the count of (d) for c = 3 (it uses the sets M_2, M_1 of A^2, A^1 only) |S′(C)| ≤ 2·(q_1·r_2 + min(q_3, r_3)) ≤ 32 (the largest value with q_1 + q_3 ≤ 4, r_2 + r_3 ≤ 4 is 16). *Exactly two, A^2 and A^3.* d_12, d_13 ∈ {0, ±2, ±12}, d_23 = d_13 − d_12 ∈ {0, ±10}. If d_23 = 0: K_1 is the class whose sum differs, and there are at most n_2·n_3/2 ≤ 18 such signings (proof of Lemma E666 (1), for c = 1). If d_23 = 10s (s = ±1): (d_12, d_13) is (2s, 12s) or (−12s, −2s). In the first, σ(K_1) = 6s, σ(K_3) = −6s, σ(K_2) = 4s: ε is s on K_1, −s on K_3, and s on K_2 but −s at one m; (ε|K_2, −ε|K_3) = s·χ_m ∈ N′(A^1), so m ∈ M_1 ∩ K_2. In the second, σ(K_1) = −6s, σ(K_2) = 6s, σ(K_3) = −4s: ε is −s on K_1, s on K_2, −s on K_3 but s at one m, and m ∈ M_1 ∩ K_3. So at most |M_1| ≤ 4 signings for each s: at most 8 with d_23 ≠ 0, and |S′(C)| ≤ 18 + 8 = 26. *All three:* n_c ≤ 6 for the three, and (a) gives 54. ∎\n")
assert old in p; p = p.replace(old, new)
p = p.replace("8432 + 80 = 8512 is the largest of 8512, 8468, 8498, 8444. ∎", "The largest of the four first rows: 8486, 8468, 8460, 8430 given the remarks; 8486, 8468, 8498, 8444 without them. ∎")
open(d + 'p2.md', 'w').write(p)
z = open(d + 'p0.md').read()
z = z.replace("the largest value between 8468 and 8512", "the largest value between 8468 and 8486")
z = z.replace("|Z(C)| ≤ **8512**; more exactly at most 8432 + s_C ≤ 8512 for the 3-split (6,6,6)", "|Z(C)| ≤ **8486** given one referee's remark of T14 (≤ 8498 without it); more exactly at most 8432 + s_C ≤ 8486 for the 3-split (6,6,6)")
z = z.replace("for (6,6,6): |S′| ≤ 36 whenever no union of two classes has a signing of N′ with a sum other than ±10, so on every modulus prime to 7 (Proposition 7 (d), with Lemma M), and |S′| ≤ 80 always.", "for (6,6,6): |S′| ≤ 36 unless EACH of the three unions of two classes has a signing of N′ with a sum other than ±10 (so always on a modulus prime to 7), and |S′| ≤ 54 always (Proposition 7 (d), (e), with Lemma M: a signing of N′ of twelve elements is bad at the power of 5 exactly if it has eleven equal signs, and has sum ±2 or ±12 otherwise).")
z = z.replace("the exact maximum of |Z(C)| (between 8468 and 8512; the gap is (6,6,6) with a union of two classes that has a signing bad at 7^l·5^i and not at 5^i: there s_C ≤ 80 is proved and nothing above 36 was met)", "the exact maximum of |Z(C)| (between 8468 and 8486; the gap is (6,6,6) with three unions of two classes that each have a signing bad at 7^l·5^i and not at 5^i: there s_C ≤ 54 is proved, and no such multiset with s_C > 0 was met)")
open(d + 'p0.md', 'w').write(z)
for f in ('p4.md',):
    q = open(d + f).read()
    q = q.replace("8528 to 8512", "8528 to 8486")
    q5 = q
    open(d + f, 'w').write(q)
q = open(d + 'p4.md').read()
q = q.replace("for the numbers 8430, 8440, 8458, 8460, 8468, 8512 and found none", "for the numbers 8430, 8440, 8458, 8460, 8468, 8486 and found none")
q = q.replace("Lemma M; Proposition 7 (b), (d) with the bound by the sets M_c;", "Lemma M (both halves); Proposition 7 (b), (d), (e) with the bound by the sets M_c;")
q = q.replace("1. **Proposition 7 (d) with Lemma M** (written last, read by nobody). Lemma M's proof goes through the sizes of one full group of 7 with (★2); a size that I missed, or a use of (8.5), (8.6) outside what they say (they are about divisors prime to 3; I use them at 5^(i_1)), breaks it.", "1. **Proposition 7 (d), (e) with Lemma M** (written last, read by nobody). Lemma M's proof goes through the sizes of one full group of 7 with (★2); a size that I missed, or a use of (8.5), (8.6) outside what they say (they are about divisors prime to 3; I use them at 5^(i_1)), breaks it; (e) takes the sums ±2, ±12 from it.")
q = q.replace("Missing is s_C ≤ 36 for (6,6,6) when a union of two classes has a signing of N′ bad at 7^l·5^i and not at 5^i (N_7 of T12's Lemma N12; then n_c is 4 or 6 and the union has a class of at least six elements modulo 5^i). The road would be Lemma M's kind of argument for those signings (their shape under (★2)), which needs the proof of Lemma N12; I did not read it.", "Missing is s_C ≤ 36 for (6,6,6) when all three unions of two classes have a signing of N′ bad at 7^l·5^i and not at 5^i (N_7 of T12's Lemma N12; then every n_c is 4 or 6, 54 is proved, and I met no such multiset with s_C > 0). The road: the proof of Lemma M gives the shapes of those signings ((6,1^6), (4,1^6) with a pair, (1^7) with five, (4,3,1^5) at the level of 7, the single elements congruent modulo the power of 5); three unions that share classes pairwise can hardly all have such a shape, but I did not go through it.")
open(d + 'p4.md', 'w').write(q)
print('ok')
