"""Assemble result.md from its parts and make the listed replacements (each old string must occur exactly once)."""
a = open('result.md').read()
p7 = open('part7.md').read()
p89 = open('part89.md').read()


def rep(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:60])
    return s.replace(old, new)


# --- section 0, statement 4
a = rep(a, """   The proof gives V signing by signing (four cases, §3); in particular **no divisor with two primes ≥ 5, and no
   divisor 3·q·q′, carries a value unless both pairs of Λ's first layer of 3 have sum 0**. *Given:* Lemmas S, M.""",
        """   The proof gives V signing by signing (four cases, §2 and §3); in particular **the first layer itself adds values
   at the divisors 3, q and 3q only: a divisor with two primes ≥ 5, or 3·q·q′, or one divisible by 9 or by q²,
   carries a value only in the cases (i), (ii), where it is a value of D_1**. *Given:* Lemmas S, M.""")
# --- statement 5
a = rep(a, """5. **Corollary R2 (from above, for this first layer).** Every D = Λ(𝒫) ∪ D_1 has K_same(D) < 1.18051 (for 𝒫 = {5}:
   < 1.17924). *Given:*""",
        """5. **Corollary R2 (from above, for this first layer).** Every D = Λ(𝒫) ∪ D_1 has K_same(D) < 1.18051 (for 𝒫 = {5}:
   < 1.17924; with the first of the two quoted numbers alone: < 1.18503). *Given:*""")
# --- statement 6
a = rep(a, """   The divisors add: 3^i: 1/8, 1/32, …; q: 2·4^(−(q−1)); 3q: 2·4^(−q); q^j (j ≥ 2): (3/8)·π_q·(what the chain of q below
   adds); 3^i·∏ q^(j_q) with i ≥ 2 or two primes, all j_q ≥ 2: products; nothing else.
""", """   (Which divisor carries what: after the proof, §4.)
""")
# --- section 3, corollary
a = rep(a, """it is < 1.18051; for 𝒫 = {5}:
1.1792330 (`coro.py`, `coro.out`). ∎""", """it is < 1.18051; for 𝒫 = {5}:
1.1792330; with 1.248953 in place of 1.014671: 1.1850286 (`coro.py`, `coro.out`). ∎""")
# --- section 4, the sloppy comparison
a = rep(a, """**L_F > 1.17748567185286, U_F < 1.17748567187716** (width 2.5·10^(−11), all of it from a_13 = 2^(−34)·(1 + 2^(−12))^(−1)…,
i.e. from the chains of the primes ≥ 13, where sums like 3 + 13 = 5 + 11 can coincide). For 5 alone the limit is
7/6 + 5/512 + (5/12)/960 = 5423/4608 = 1.1768663; for 5 and 7: 1.1774831. The third text's formula for its family
gives 1.1774334; the difference to 𝔽 is the products (first: (5/12)·a_5 − (1/128)(3/64)(16/15)… see below) and the
chain of 7.
(Precisely: the record's family has no product terms and has 4097/8388608 at 7; 𝔽 has (5/8)/1024 + (5/12)·a_7 at 7,
21 and 49…, and (1/24)·a_5 = 1/23040 = 4.3·10^(−5) from the divisors 3^i·5^j, i, j ≥ 2.)""",
        """**L_F > 1.17748567185286, U_F < 1.17748567187716** (width 2.5·10^(−11), nearly all of it (5/12)·a_13 with
a_13 = 2^(−34)/(1 − 2^(−12)): the chains of the primes ≥ 13, where sums like 3 + 13 = 5 + 11 can coincide). For 5
alone the limit is 7/6 + 5/512 + (5/12)/960 = 5423/4608 = 1.1768663; for 5 and 7: 1.1774831. The third text's
formula for the record's family gives 1.1774334. With 5 and 7, 𝔽 exceeds it by
(1/24)·a_5 + (5/12)·a_7 + (5/12)·a_5·a_7 − 2^(−23) = 4.97·10^(−5): the products of the chain of 3 with the chain of 5
below the first layer (1/23040 = 4.3·10^(−5); the record's family has no such term), a chain of 7 below the first
layer (6.5·10^(−6); the record's 7 has one layer), minus the record's fours at 7 (2^(−23)). The other terms are the
same: 5/512 = 1/128 + 1/512 at 5 and 15, (3/8)·a_5 = 1/2560 for the chain of 5 (3/8192 at 25, …), and
(5/8)/1024 = 1/2048 + 1/8192 at 7 and 21.""")
# --- section 7 placeholders and wording
p7 = rep(p7, "@@X45@@", "Z_45 (480 s, 211,840 evaluations, 470 restarts): best J = 115651/98304 again, at the pairs 1, 26 and the fours 9, 18, 27, which IS Λ({5}) with fours in the R^5_c")
p7 = rep(p7, "@@X135@@", "Z_135 (480 s, 150,443 evaluations, 255 restarts): the same J at the pairs 74, 124 and the fours 27, 81, 108, again Λ({5}) with fours")
p7 = rep(p7, "@@F75@@", "480 s, 48,861 evaluations, 87 restarts: best J = 7403785/6291456 = 1.1767999 (start 1.1767985), the start with the last layer of 5 turned into fours (25: 771/2097152)")
p7 = rep(p7, "(`coro.py`, last line: @@HEUR@@)", "(`coro.py`, last line of `coro.out`: 1.17750137 with the primes to 23; 1.17688172 for {5})")
p7 = rep(p7, """(C2) *The number.* **K_even = 1.1774991552 to ten decimals**; safely stated: 1.17749915518 < K_even < 1.1775015.""",
         """(C2) *The number.* **K_even = 1.1774991552 to ten decimals**; in a weaker form that does not lean on my estimate
of the optimisation: 1.17749915518 < K_even < 1.1775015 (the lower end is Theorem H; the upper end would follow
from (C1) and the product conjecture for moduli prime to 3, see (5) below).""")
p7 = rep(p7, "ten pairs (2·4^(−10) = 1.9·10^(−6)) and three more pairs in the class a_7, after which",
         "ten pairs (2·4^(−10) = 1.9·10^(−6)), three of them (the pairs of 5 would do) in the class a_7, after which")
open('result.md', 'w').write(a + p7 + p89)
print(len(a + p7 + p89), 'characters')
