"""Last replacements in result.md (each old string must occur exactly once); the three last climbs are read from
their outputs by the caller and passed as text in finalize_climbs.txt."""
import re
a = open('result.md').read()
climbs = open('finalize_climbs.txt').read().strip()
status = open('finalize_status.txt').read().strip()


def rep(s, old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:70])
    return s.replace(old, new)


# 1. wording of (d)
a = rep(a, "The overlay is better for every\nprime, by about a twentieth.", "The overlay is better for every\nprime, by 5 to 7 per cent.")
# 2. the climbs
a = rep(a, """best
  115651/98304 = 1.1764628, the start with fours in the R^5_c ((c) above; 5 has one layer there). From RANDOM starts""",
        """best
  115651/98304 = 1.1764628: the first layer Λ({5}) with four elements in every class R^5_c (two fours at 0 modulo 9,
  and in the third class the two pairs of the second layer of 3; (c) above; 5 has one layer there). From RANDOM starts""")
a = rep(a, """  So on these moduli (at most 9 to 11 groups) the climbs from random starts end at the first layer Λ, and no climb
  left the families except by fours where a prime has its last layer.""",
        climbs + """
  So on these moduli (at most 9 to 11 groups) the climbs from random starts that reached the best value end at the
  first layer Λ (with fours in the classes R^q_c where q has one layer), and no climb left the families except by
  fours where a prime has its last layer.""")
# 3. the conjecture: nine decimals
a = rep(a, """(6) Conjecture: K_even = 1.1774991552
to ten decimals, the value of an optimisation""", """(6) Conjecture: K_even = 1.177499155
to nine decimals (the tenth probably 2), the value of an optimisation""")
a = rep(a, """9. **Conjecture** (§7): K_even = 1.1774991552 to ten decimals; the first layer""",
        """9. **Conjecture** (§7): K_even = 1.177499155 to nine decimals; the first layer""")
a = rep(a, """(C2) *The number.* **K_even = 1.1774991552 to ten decimals**; in a weaker form that does not lean on my estimate
of the optimisation: 1.17749915518 < K_even < 1.1775015 (the lower end is Theorem H; the upper end would follow
from (C1) and the product conjecture for moduli prime to 3, see (5) below).""",
        """(C2) *The number.* **K_even = 1.177499155 to nine decimals** (I expect the tenth to be 2: 1.1774991552); in a
weaker form that does not lean on my estimate of the optimisation: 1.17749915518 < K_even < 1.1775015 (the lower end
is Theorem H; the upper end would follow from (C1) and a product conjecture for moduli prime to 3, see (5) below).""")
a = rep(a, """(5) Under (C1) for all S, and if
moreover the supremum of K_same on moduli prime to 3 with the primes of N is ∏_(q∈N)(1 + κ_q) (unproved even for one
prime: the third text has only "at least"), the recursion""",
        """(5) Under (C1) for all S, and if
moreover the supremum of K_same on moduli prime to 3 with the primes of N is ∏_(q∈N)(1 + κ_q) (unproved even for one
prime: the third text has only "at least"; and for two primes probably not exact, since 5 and 7 can be overlaid on
each other as 3 and q are: but such N have probability at most 1/256 and a difference of the order 10^(−5) there
moves the bound in the eighth decimal), the recursion""")
a = rep(a, """trade that Theorem H exploits is worth 10^(−10)); that the value agrees with Theorem H's to ten decimals is my
estimate, not a computation.""", """trade that Theorem H exploits is worth 10^(−10)); that the value agrees with Theorem H's to nine decimals is my
estimate, not a computation.""")
a = rep(a, "so even inside the class the digits beyond the tenth are open.", "so even inside the class the digits beyond the ninth are open.")
# 4. the two larger members
a = rep(a, """  (Z_675, 12 pairs): 19239/16384, equal to 3/4 + 5/512 + (1/4)[(1/8)(597/512) + (7/8)(37/32)] + (1/8)[(1/8)(129/128) + 7/8].""",
        """  (Z_675, 12 pairs): 19239/16384, equal to 3/4 + 5/512 + (1/4)[(1/8)(597/512) + (7/8)(37/32)] + (1/8)[(1/8)(129/128) + 7/8].
  And with the evaluator in chunks (`big.py G3`, `big-G3.out`; all 3^15 states of the pair sums): **depth 3 over {5}
  (Z_3375, 15 pairs): 307829/262144, equal to the recursion.**""")
a = rep(a, """- Theorem H: for n = 1 the hybrid is 𝔽 (5423/4608 for {5}, checked in `consts2.out`); **no member with n ≥ 2 was
  computed by the evaluator** (the smallest has 16 pairs, 3^16 states, beyond the memory limit of my program); the
  value rests on Proposition R (tested with arbitrary D_1), Lemma P and the third text's Proposition C.""",
        """- Theorem H: for n = 1 the hybrid is 𝔽 (the limit 5423/4608 for {5} agrees in `consts2.out`); for n = 2 one member
  is computed (`big.py H2`, `big-H2.out`; all 3^16 states): **two 𝔾-levels over {5}, then one layer of the chain of 3
  and one layer of the chain of 5 (Z_3375, 16 pairs): 1231315/1048576, equal to the recursion** with the base
  K^(0) = (9/8)(129/128), H^(0) = 129/128. No member with n = 4, and none with a second prime, is within reach of
  the program; for those the value rests on Proposition R (tested with arbitrary D_1), Lemma P and Proposition C.""")
a = rep(a, """2. Theorem G's induction step: that (D_1 mod L_N)/M is again a 𝔾-structure (units, exchanged classes) and remark
   (Sc). Tested only through five members of the family.""",
        """2. Theorem G's induction step: that (D_1 mod L_N)/M is again a 𝔾-structure (units, exchanged classes) and remark
   (Sc). Tested only through seven members of the family (the deepest: depth 3 over {5}; with two primes: depth 1).""")
a = rep(a, """3. Theorem H: no member with n ≥ 2 computed; the claim that the limit over the depths is approached from below
   (monotone step); the exactness of the base (no coincidence among 3, 5, 7, 11).""",
        """3. Theorem H: one member with n = 2 computed, none with n = 4; the claim that the limit over the depths is
   approached from below (monotone step); the exactness of the base (no coincidence among 3, 5, 7, 11).""")
a = rep(a, """- A member of the hybrid with two 𝔾-levels and a proof-independent count: not possible within 2 GB with my program.
""", "")
# 5. files
a = rep(a, "`coro.py` (`coro.out`), `hill.py` (`hill-*.out`), `hill2.py` (`hill2-*.out`), `kev-known.out`, `result.md`.",
        "`coro.py` (`coro.out`), `big.py` (`big-G3.out`, `big-H2.out`), `hill.py` (`hill-*.out`), `hill2.py` (`hill2-*.out`),\n`kev-known.out`, `result.md`; `part7.md`, `part89.md`, `part-a.before-assemble.md`, `assemble.py`, `finalize.py` with its two\ntext files (how this text was put together).")
# 6. status
a = rep(a, "**Status.** One instance, about eighty minutes;", "**Status.** One instance, " + status + ";")
# 7. a note in case (iii)
a = rep(a, "From c = a and from c differing from a at one q: C^q_c = C_0 + v = −(−1)^(#T)·2s = ±4, impossible for the sum of a\npair.",
        "From c = a and from c differing from a at one q (q ≥ 5 has classes other than 0 and a_q): C^q_c = C_0 + v =\n−(−1)^(#T)·2s = ±4, impossible for the sum of a pair.")
open('result.md', 'w').write(a)
print('done', len(a))
