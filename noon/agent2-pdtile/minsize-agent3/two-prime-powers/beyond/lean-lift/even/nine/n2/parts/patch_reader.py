import io
s = io.open('p2.md', encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:60])
    s = s.replace(old, new)
# 2.0: subclasses, empty ones; index for residue; beta(9)
rep("the *subclasses* of a group are the blocks of π_(p,i) inside it (at most p). A group is *full* if it has p subclasses;",
    "the *subclasses* of a group are the blocks of π_(p,i) inside it (at most p; the group lies in p residue classes modulo p^i, and those of them that hold no element are its *empty subclasses*, with slice 0; \"the p subclasses\" of a group counts them too). A group is *full* if none of its p subclasses is empty;")
rep("σ_T = s_T(1) is the sum of the weights on T.",
    "σ_T = s_T(1) is the sum of the weights on T. Where it cannot be misread I write an index for its residue: x^c for x^(b_c), \"c and c′ are congruent modulo 3^i\" for b_c ≡ b_c′, t − e for b_t − b_e. β(9) is the largest share of bad signings over all multisets of nine elements on all odd moduli.")
# (1c)
rep("(its subclass has slice ±x^b ≠ 0, and p − 1 ≥ 2 subclasses are empty)", "(its subclass has slice ±x^b ≠ 0, and the other subclasses are empty, with slice 0)")
# Theorem 2
rep("(n, n′ need not be odd here.)", "(n, n′ need not be odd here: Lemma 1 and (1a) do not use that n is odd.)")
# Lemma 3 (c): a full group; the second live level is called l
old_c = s[s.index("(c) The numbers are (b) with m = 9."):s.index("**Corollary 4.**")]
new_c = old_c.replace("j′", "l").replace("Let G be the full group at the first live level j", "Let G be a full group at the first live level j")
assert old_c.count("j′") == 5 and "Let G be the full group at the first live level j" in old_c
s = s.replace(old_c, new_c)
# (star)
rep("By Lemma 3 (c),\n\n (★) Bad(B) = X ∪ L_5 ∪ L_7.", "By Lemma 3 (c), and because Bad_1 = ∅,\n\n (★) Bad(B) = X ∪ L_5 ∪ L_7.\n\nEvery B has one of 780 structures: s_3 is one of the 12 partitions of 9 into one, two or three parts ((9), four into two parts, seven into three); st_5 is \"none\" or a partition of 9 − R into exactly five parts with 0 ≤ R ≤ 4 (there are 5, 3, 2, 1, 1 of these for R = 0, …, 4), 13 possibilities; st_7 is \"none\", (3, 1, 1, 1, 1, 1, 1) or (2, 2, 1, 1, 1, 1, 1) with R = 0, (2, 1, 1, 1, 1, 1, 1) with R = 1, or (1, 1, 1, 1, 1, 1, 1) with R = 2, 5 possibilities.")
# Theorem 6 proof
rep("(five subclasses of two or more need ten elements), so λ is given by the first formula of the third text, λ =", "(five subclasses of two or more need ten elements, seven need fourteen), so λ is given by the formula of G2, λ =")
# Lemma 7
old7 = s[s.index("**Lemma 7 (three and four elements).**"):s.index("### 2.5 Theorem 7")]
new7 = """**Lemma 7 (three and four elements).** *Let A ⊂ I and let η be a weight with values ±1 on A and 0 outside A that vanishes at a divisor d = 3^i·5^l of n (any i, l ≥ 0).* (i) *If |A| = 4, then Σ_e η_e = 0.* (ii) *If |A| = 3, then η has the same value at the three elements of A.*

*Proof.* η|A is a bad signing, at d, of the list (b_e)_(e∈A). No level of 5 is live for that list (a full group of 5 needs five elements), so by Lemma 3 (a) for the prime 5, applied l times, η vanishes at 3^i. If i ≥ 1, Lemma 1 (p = 3, x = 1) says that in every block K of the partition of A modulo 3^(i−1) the three subclasses have the same sum t_K, so Σ η = 3·Σ_K t_K; and if Σ η ≠ 0, some t_K ≠ 0, and the three subclasses of that K are nonempty with sizes of one parity. (i) If i = 0, Σ η = 0 is the claim. If i ≥ 1 and Σ η ≠ 0: with at most four elements the sizes are (1, 1, 1), and the fourth element of A is alone in its block, which is then not flat (as in (1c)). (ii) Σ η is odd, so i ≥ 1 and Σ η ≠ 0; the sizes are (1, 1, 1), K = A, and each of the three values of η is t_K. ∎

"""
assert "3^(i*)" in old7
s = s.replace(old7, new7)
# Theorem 7 (c): the statement and the paragraph on B°
rep("*and Bad(B) = Bad(B°) for the list B° on Z_105 whose classes modulo 3, 5, 7 are the blocks of π_(3,i_0), π_(5,j), π_(7,k).*",
    "*and Bad(B) = Bad(B°) for any list B° on Z_105 whose classes modulo 3, 5, 7 are the blocks of π_(3,i_0), π_(5,j), π_(7,k) (such lists exist: three, five and seven blocks, different residues for different blocks, Chinese remainder theorem).*")
rep("So Bad(B) is the union of the Bad_d over the seven d = 3^(0 or i_0)·5^(0 or j)·7^(0 or k) other than 1 (for the other d: Bad_d is empty or contained in one of these, Lemma 5 applied prime by prime).",
    "By Lemma 3 (c), Bad(B) is the union of the Bad_d over divisors d = 3^α·5^β·7^γ; by Lemma 5 for 3, then for 5, then for 7, such a Bad_d is empty (an exponent beyond i_0, j or k) or contained in the Bad_d* for the d* that has the exponents of d equal to i_0, j, k and drops the others; and Bad_1 = ∅. So Bad(B) is the union of the Bad_d over the seven d = 3^(0 or i_0)·5^(0 or j)·7^(0 or k) other than 1. (This paragraph does not use the case list of (b).)")
# Theorem 7 (e): the order of y_1 / y_2
rep("and y_1 ≠ y_2 gives 3^i ∤ t_1 − t_2.", "and y_1/y_2 = x^(t_1 − t_2), a quotient of the two different primitive cube roots of 1, has order 3 too, which in the same way gives 3^i ∤ t_1 − t_2.")
# Theorem 8: the hand check
rep("(By hand: without the pair, T3 ≤ 32/256 or λ(st_5) ≤ 9/256, and T3 ≤ 35/256, λ(st_5) ≤ 12/256, λ(st_7) ≤ 3/256 always: at most max(32 + 12 + 3, 35 + 9 + 3)/256.)",
    "(The same from five values of List I: T3 is 35/256 for (7, 1, 1) and at most 32/256 for every other first split; λ(st_5) is 12/256 for ((5, 1, 1, 1, 1); 0) and at most 9/256 for every other structure of 5; λ(st_7) is at most 3/256. So without the pair the sum is at most max(32 + 12 + 3, 35 + 9 + 3)/256.)")
io.open('p2.md', 'w', encoding='utf-8').write(s)
print('patched; i* left:', s.count('i*'), '; j′ in Lemma 3 (c):', s[s.index("(c) The numbers are (b)"):s.index("**Corollary 4.**")].count("j′"))
