"""The changes after the referee's report (section 12 of result.md lists them).  Each replacement must match exactly once.
usage: edit_result3.py   (run once, on the text as returned)"""
p = 'result.md'
s = open(p, encoding='utf-8').read()
assert '## 12.' not in s, "already applied"
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)

# item 5: title, "Whose is what", one sentence in 8(a)
rep("K_even ≥ 1.176974; no transfer for every decoration (28 November 2026",
    "K_even ≥ 1.176974; the transfer of lead 2 is false in its natural forms (28 November 2026")
rep("its question (an inequality for every decoration) is answered by counterexamples and replaced by Lemma C2, which is not a transfer:",
    "its question (an inequality for every decoration, with the pair of some decoration on Z_(L′)) is false in its natural forms (D′ = D modulo L′, or D′ = the part of D that is ≡ 0 modulo p; §8a) and open as asked, with \"some decoration\"; what is proved here in its place is Lemma C2, which is not a transfer:")
rep("The heavy element need not sit at the centre of the product.",
    "The heavy element need not sit at the centre of the product. These two readings are all that is refuted. With \"some decoration on Z_(L′)\", as the lead asks, the question is open: here D′ = {1, 2, 3, 4} on Z_5, with the pair (1, 1/8), gives K_same ≤ 1 + (1/2)(1/8) = 17/16, with equality (the referee's remark).")

# item 6: credit
rep("Theorem B itself uses none of the texts except (T3) and the number 17/128, recomputed.",
    "Theorem B itself uses none of the texts except (T3) and the number 17/128, recomputed. The values of the chain of pairs of 3 (9/8, 37/32, 149/128, 597/512), the remark that they point to 7/6, and the factor 1 + 1/128 for pairs of 5 are computed observations of earlier texts (the first text's §8; `limits.md` §4, which says by whom each value was computed); this text proves the formula, for every p and every depth (§4).")

# item 2: Corollary B'
rep("has limsup β_sf(m)·√m ≤ √(2/π)·1.23754 < 0.98741 < 1 along even m",
    "has limsup β_sf(m)·√m ≤ √(2/π)·1.2375342 < 0.98741 < 1 along even m")
rep("≤ sup over those of K_same(D′) ≤ 1.23754 along even m,",
    "≤ sup over those of K_same(D′) < 1.2375342 along even m,")

# item 3: Theorem C, K_other
rep("then **K_same(D) < 1.23788 < √(π/2)** and K_other(D) < 0.83746.",
    "then **K_same(D) < 1.23788 < √(π/2)** and K_other(D) < 0.83740.")
rep("and the primes ≥ 17 through s′ = s·s_p + o·o_p ≤ max(s, o)·(s_p + o_p) with ∏_(p ≥ 17)(s_p + o_p) ≤ 1/(1 − 2^(−13)). The largest value is at \"all same\": 1.2377275, times 1.000123: **K_same(D) < 1.23788.** K_other(D) < 0.83746 (at \"all other\"). ∎",
    "and the primes ≥ 17 through s′ = s·s_p + o·o_p ≤ max(s, o)·(s_p + o_p) and o′ = s·o_p + o·s_p ≤ max(s, o)·(s_p + o_p), with ∏_(p ≥ 17)(s_p + o_p) ≤ 1/(1 − 2^(−13)). The largest value is at \"all same\": 1.2377275, times 1.000123: **K_same(D) < 1.23788.** For K_other this step gives only the bound for max(s, o); instead (the referee's step, §12): with s_p ≤ 1 + a_p, o_p ≤ b_p and a_p + b_p ≤ δ_p := Σ_j f(p, j), one has o′ = s·o_p + o·s_p ≤ o + max(s, o)·δ_p and s′ ≤ s + max(s, o)·δ_p, hence max(s′, o′) ≤ max(s, o)·(1 + δ_p); Σ_(p ≥ 17) δ_p < 3.87·10^(−5); so K_other(D) ≤ 0.8373489 (the largest value over the choices for the primes ≤ 13, at \"all other\") + 1.23778·3.87·10^(−5) **< 0.83740** (`const.py`, (R3)). ∎")

# item 4: Theorem E, statement
rep("Let 9 ∤ L and let n_1, n_2 be the numbers of elements of D that are ≡ 1, 2 (mod 3). If n_1 and n_2 are not both even and positive (types OO and mixed, or an empty class), then",
    "Let 9 ∤ L. If 3 ∤ L, or 3 ∥ L and the numbers n_1, n_2 of elements of D that are ≡ 1, 2 (mod 3) are not both even and positive (types OO and mixed, or an empty class), then")
rep("So K_same(D) ≤ 1 + [17/128 if n_1, n_2 are even and positive] +",
    "So K_same(D) ≤ 1 + [17/128 if 3 | L and n_1, n_2 are even and positive] +")

# item 1: the missing statement, head and 8(e)
rep("**The one missing statement** (§8): *K_same(D) ≤ sup of K_same over product decorations, for every decoration D* (then Theorem C gives Conjecture E with C = 1.2379).",
    "**The one missing statement** (§8e; reworded after the referee's report, §12): *Conjecture E itself on the moduli that are left: a constant C < √(π/2) with K_same(D) ≤ C for every decoration on them.* I have no smaller statement that implies it; in the terms of this text it is enough that the values that occur only at multiples of 3 add at most 0.19 to K_same (§8e). The statement given here first (K_same(D) ≤ the supremum of K_same over product decorations) is withdrawn.")
a = s.index("**(e) The missing statement.**"); b = s.index("\n\n## 9. Tests")
assert "with ranks." in s[a:b] and s[a:b].count("\n") == 0
s = s[:a] + (
    "**(e) The missing statement** (reworded after the referee's report; the first wording is quoted in §12). *Conjecture E itself on the moduli that are left: a constant C < √(π/2) with K_same(D) ≤ C for every decoration D on a modulus divisible by 9, and for every decoration of type EE on a modulus divisible by 3 and by the square of another prime.* I have no smaller statement that implies it. In the terms of this text it is enough to show, for every decoration, that the values v ≡ r that occur only at multiples of 3 (v is not the value at any divisor prime to 3) number at most 0.19 in expectation: the other values apart from v_1 number less than 0.06282 in expectation (for such a v take d(v) minimal inside a divisor prime to 3 at which v is the value, and argue as in case 1 of the proof of Theorem E, which does not use 9 ∤ L), and 1 + 0.06282 + 0.19 < √(π/2). (In the decoration on Z_127575 below this number is at most 1382/8192 = 0.1687, the share that the multiples of 3 get when each value is credited to the smallest divisor at which it is met; the chain of 3 alone tends to 1/6.) This reduction is new in this section; no referee has seen it.\n\n"
    "*Withdrawn:* the statement given here first, K_same(D) ≤ sup{K_same(E) : E a product decoration}. By this text that supremum is only known to lie between 1.1769746 (Theorem A) and 1.23788 (Theorem C); everything computed about products sits at ∏_p(1 + κ_p) = 1.1769748; and a decoration that is not a product lies above that value: the referee's pairs at 5104, 6615, 9479, 42525, 45201, 48195, 53952, 56160, 56880, 62703, 70875, 85050 on Z_127575 = 3^6·5^2·7 (24 elements) have K_same = 9645/8192 = 1.1773682 (recomputed by `ktensor.py`, `ktensor_referee.out`; 5104, for one, is nonzero modulo 3, 5 and 7). So K_even ≥ 9645/8192, and the first wording could hold only if some decoration on a prime power beat its chain, which nothing suggests. (The referee's pairs at 6, 18, 27, 164, 244, 246, 297, 333 on Z_405, not a product either, have 38529/32768 = 1.1758118, with 1/512 at d = 15: recomputed; this one is below ∏_p(1 + κ_p).) The evidence that I gave for the first wording does not support it beyond Z_15: the brief's exhaustive maxima (Z_15 with up to 12 elements: 2337/2048 = 1.14111, below the product (145/128)(33025/32768) = 4788625/4194304 = 1.14170 of fours for 3 and for 5, 24 elements, which has no coincidences by (P2): the differences of values are ±6, ±12 for 3 and ±10, ±20 for 5; confirmed directly, `pairs_15_fours.out`) and the test of (b) for the same parity concern Z_15 only, where Theorem B already proves Conjecture E; and Theorem B, which I had listed as evidence, says nothing about products. A version divisor by divisor (the same-parity part of (M), with ranks) is not formulated here."
) + s[b:]

# my own second look: the status line and remark (3)
rep("**Status.** By hand, with exact tests by programs of mine (§9). Read by nobody; no referee; not in Lean. Nothing was searched in print (no network).",
    "**Status.** By hand, with exact tests by programs of mine (§9). Not in Lean; read by no person. One fresh instance, briefed as a referee by the author of the brief, has read the text as it stood before §12 (`../report-referee-two.md`; that text is kept as `../two-result.as-returned.md`): what it found, what it did not check and what was changed are in §12; it has not read the text since. Nothing was searched in print (no network).")
rep("\"everything found is a sum, or a product, of structures of single primes\" holds for the large K_same it lists, but on Z_15 there are structures of another kind:",
    "\"everything found is a sum, or a product, of structures of single primes\" is the brief's account of the large K_same it lists (I did not check it); on Z_15 there are structures of another kind:")

s = s.rstrip("\n") + "\n\n" + open('section12.md', encoding='utf-8').read().rstrip("\n") + "\n"
open(p, 'w', encoding='utf-8').write(s)
print("edited; words:", len(s.split()))
