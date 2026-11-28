s = open('part_a.txt').read()
def rep(old, new):
    global s
    assert old in s, old[:70]
    s = s.replace(old, new)
rep("to items (5) to (8), which bear directly", "to items (5) to (10), which bear directly")
rep("beats the family; every decoration without one has K_other ≤ c*.**\n\n>\n> **(9)", "beats the family; every decoration without one has K_other ≤ c*.**\n>\n> **(9)")
claim10 = """>
> **(10) Proposition 10 (the smallest place with a coincidence: the primes 3, 5, 11, 13).** Given Road A's Theorems A and B: let L be an odd modulus whose primes are among 3, 5, 11, 13 (any exponents; Z_2145 and its multiples by these primes). **Every decoration D of shape (S11) on Z_L has K_other(D) ≤ 21058579/33554432, the family's value**, and a decoration of shape (S11) with a shared single, or without the single structure at 5, 11 or 13, is below it by at least 2^(−21) − 2^(−25) (shared) or 2^(−13) − 2^(−25) (no single structure). So the coincidence 3 + 13 = 5 + 11 cannot be avoided at a profit in shape (S11). (The other shapes: on the squarefree modulus Z_2145 they are below 0.619553 by Road C's Statement C5, which by that text is refereed by nobody; on a multiple of 2145 that is not squarefree the text's Theorem 2 gives only 0.656564 for them, which is above the family's 0.62759: there the other shapes are NOT excluded by anything I know.)

"""
rep("**Not proved.** K_odd = c*.", claim10 + "**Not proved.** K_odd = c*.")
# keep the blockquote unbroken
rep("(Not proved: Δ_pq(Q) ≥ 0 in general, and the case of several shared pairs.)\n\n>\n> **(10)", "(Not proved: Δ_pq(Q) ≥ 0 in general, and the case of several shared pairs.)\n>\n> **(10)")
rep("For U: by (8) the only decorations worth trying on Z_2145 and its multiples are those in which an element is a single of two of the primes 5, 11, 13 or b_1, b_2 is a single; on a squarefree modulus a decoration with the single structure at every prime ≥ 5 of the modulus and no shared single IS the family plus elements ≡ 0.",
    "For U: Proposition 10 says that in shape (S11) nothing on Z_2145 or on a multiple of it by the primes 3, 5, 11, 13 exceeds the family's 21058579/33554432; what it leaves open there are the other shapes on moduli that are not squarefree. On a squarefree modulus a decoration with the single structure at every prime ≥ 5 of the modulus and no shared single IS the family plus elements ≡ 0.")
proof10 = """*Proposition 10.* Let 𝒫 ⊆ {5, 11, 13} be the primes of L′. As in 2.4, with the true terms: K_other(D) ≤ 1/2 + Σ_(p ∈ 𝒫)(part_p + [p ∈ R]·Ω_p) + Σ over the T ⊆ 𝒫 with two primes or more of (A_(e_T) + B_(e_T)/2), where part_p + [p ∈ R]·Ω_p ≤ f_p, and ≤ (3/4)·f_p without the single structure, and each T costs at most its weight in NC. Numbers (`z2145.out`): the family's value is K = 21058579/33554432 = NC({5, 11, 13}) − 2^(−25), and NC of every proper subset of {5, 11, 13} is below K. (a) If 𝒫 ≠ {5, 11, 13}: K_other(D) ≤ NC(𝒫) < K. If D° has not the single structure at some p ∈ 𝒫 = {5, 11, 13}: K_other(D) ≤ NC − f_13/4 = NC − 2^(−13). (b) If D° has the single structure at 5, 11, 13 and the sets Σ_5, Σ_11, Σ_13, {b_1, b_2} are pairwise disjoint: Proposition 7 with S = 𝒫 gives K_other(D) ≤ K_(S ∪ {3}) = K. (c) If two of them meet: if Σ_p ∩ Σ_q ≠ ∅, then by (6)(a) A_(e_T) = B_(e_T) = 0 for T = {p, q}, whose weight is f_p·f_q/2 ≥ f_11·f_13/2 = 2^(−21); if b_1 or b_2 ∈ Σ_p, then for T = {p, q} (q another of the three primes) B_(e_T) = 0 by (6)(a) and A_(e_T) = 0 by (6)(b) (an even T), the same loss at least. So K_other(D) ≤ NC − 2^(−21) < K. ∎

"""
s = s.rstrip('\n') + '\n\n' + proof10
open('part_a.txt', 'w').write(s)
m = open('mk_result.py').read()
assert "t.append(block('nums.out', 'delta.out', 'tau.out', 'supermod.out'))" in m
m = m.replace("t.append(block('nums.out', 'delta.out', 'tau.out', 'supermod.out'))", "t.append(block('nums.out', 'delta.out', 'tau.out', 'supermod.out', 'z2145.out'))")
m = m.replace("(`nums.py`, `delta.py`, `tau.py`, `supermod.py`; exact fractions", "(`nums.py`, `delta.py`, `tau.py`, `supermod.py`, `z2145.py`; exact fractions")
open('mk_result.py', 'w').write(m)
b = open('part_b.txt').read()
old = "`supermod.py`, `supermod.out`; `part_a.txt`, `part_b.txt`, `fix_a.py`, `fix_b.py`, `mk_result.py`"
assert old in b
b = b.replace(old, "`supermod.py`, `supermod.out`; `z2145.py`, `z2145.out`; `part_a.txt`, `part_b.txt`, `fix_a.py` to `fix_d.py`, `mk_result.py`")
old = "3. **Proposition 7, Lemma 8, Theorem 7, Proposition 9** (written last, reread once)"
assert old in b
b = b.replace(old, "3. **Proposition 7, Lemma 8, Theorem 7, Propositions 9 and 10** (written last, reread once)")
old = "Theorem 5; Corollary 6; Proposition 7; Lemma 8; Theorem 7; Proposition 9; the programs and tests."
assert old in b
b = b.replace(old, "Theorem 5; Corollary 6; Proposition 7; Lemma 8; Theorem 7; Propositions 9 and 10; the programs and tests. (That 2145 is the smallest place with a coincidence, its family value and the 2^(−25) are the brief's and Road C's referee's; I recomputed them.)")
open('part_b.txt', 'w').write(b)
