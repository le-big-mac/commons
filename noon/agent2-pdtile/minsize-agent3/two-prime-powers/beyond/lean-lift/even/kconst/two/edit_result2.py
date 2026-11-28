p = 'result.md'
s = open(p, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)
rep("and on moduli not divisible by 9 for the types OO and mixed at 3 (≤ 1.1962); the product statement; K_even ≥ 1.176974;",
    "and on moduli not divisible by 9 for the types OO and mixed at 3 (≤ 1.1962); for all moduli K_even < 1.4710; the product statement; K_even ≥ 1.176974;")
rep("**Not proved:** Conjecture E for moduli divisible by 9;",
    "> **Theorem F (all odd moduli).** K_same(D) < 1.47092 for every decoration D, so **1.17697 < K_even < 1.4710** (the texts: 1.5916), and with Theorem L limsup β(m)·√m ≤ √(2/π)·1.47092 < 1.17363 along even m (first text: 1.2699). (The first text's sum, with the terms of the patterns with two primes or more and all ranks 1 halved by Lemma C2.)\n\n**Not proved:** Conjecture E for moduli divisible by 9;")
rep("- *Mine:* Lemma C2 with its counting lemma; Theorems A, B, C, E (E on top of the first text's bounds);",
    "- *Mine:* Lemma C2 with its counting lemma; Theorems A, B, C, E, F (E and F on top of the first text's bounds);")
rep("In Proposition D and Theorem E: the same,", "In Proposition D and Theorems E, F: the same,")
rep("and, in Theorem E, the proof of the second text's Lemma 2 (descent)", "and, in Theorems E and F, the proof of the second text's Lemma 2 (descent)")
rep("**1.196105 without the pattern 3, 1.328917 with it** (`const2.py`). ∎",
    "**1.196105 without the pattern 3, 1.328917 with it** (`const2.py`). ∎\n\n"
    "*Proof of Theorem F.* For any odd L take d(v) minimal as in the proof of Theorem E: it is fully live, the d that occur have different patterns, and the first text's terms bound their shares (prime powers: e(p, j) or 17/128; two primes or more: 2^(−(N(d\\*)−2))). **For a pattern with two primes or more and all ranks 1 (then N(d\\*) = P, its largest prime) the share is at most 2^(−(P−1)), half of the first text's term.** Let g = d/rad(d) and k the number of cells of d (occupied classes modulo g, the heavy 0 counted). If k ≥ 2: (\\*) gives 2^(−(N−2)) with N = k + P − 1 ≥ P + 1. If k = 1: D = g·D′ with D′ on Z_(L/g); g divides d/p for every prime p of d, so for ζ of order d or d/p the power ζ^g has order rad(d) or rad(d)/p, and the values of D at d and at d/p are the values of D′ at rad(d) and at rad(d)/p. By minimality the value of D′ at rad(d) is not its value at rad(d)/p for any p: the event of Lemma C2 for D′ at rad(d) with its two largest primes q < P, of share ≤ 2^(−(q+P−4)) ≤ 2^(−(P−1)). (Case 3 of Theorem E is the instance 3·p.) There are 2^(π′(P)) − 1 such patterns with largest prime P; their terms 2^(−(P−2)) add up to 0.241236 (P ≤ 61), and K_same(D) ≤ 1 + 0.591477 − 0.120618 + 5.5·10^(−5) = **1.470914** (`const2.py`; the patterns with N > 61 are left in the first text's tail). ∎")
rep("**(c) What is proved for every decoration:** Lemma C2 (and the one-prime lemma). It is weaker than a transfer (no parity, two primes only) and suffices exactly when no prime occurs to a higher power.",
    "**(c) What is proved for every decoration:** Lemma C2 (and the one-prime lemma). It is weaker than a transfer (no parity, two primes only). Alone it suffices when no prime occurs to a higher power (Theorem B); put into the first text's sum over patterns it gives Theorems E and F.")
rep("**(d) Why it stops at squarefree moduli.**", "**(d) Why it stops there.**")
rep("- `test_types.py`: (b) of §8.",
    "- `test_f.py` (`test_f_1.out`): the halved term of Theorem F for the pattern 15 at d = 45 on Z_45 (2,000 shaped decorations, 705 with one cell, 1,295 with more; the event possible in 856; with the first level of 3 not live the largest share is 1/16 = the bound, 13 times; with it live, 298 decorations, the event did not occur) and for the pattern 21 at d = 63 (400; possible in 161; 1/64 = the bound, 4 times). No failure.\n- `test_types.py`: (b) of §8.")
rep("- Theorem E rests on more of the texts than the rest:", "- Theorems E and F rest on more of the texts than the rest:")
rep("Its own test (`test_e.py`) covers only the pattern 3·p at d = 3p², on shaped decorations; the sum over patterns is the first text's, restricted.",
    "Their own tests (`test_e.py`, `test_f.py`) cover only the patterns 3·p at d = 3p² and at d = 9p, on shaped decorations; the sums over patterns are the first text's, restricted or with terms halved, and my list of the patterns is checked against the first text's table only up to N = 21 and through its two sums.")
rep("`test_single.py`, `test_e.py`, `test_types.py`, `const.py`, `const2.py`, `edit_result.py` (the last text replacements made in this file)",
    "`test_single.py`, `test_e.py`, `test_f.py`, `test_types.py`, `const.py`, `const2.py`, `edit_result.py` and `edit_result2.py` (the last text replacements made in this file)")
rep("a bound below 1.5916 for all moduli (not obtained: Lemma C2 would have to be put in the first text's patterns, where exponents and ranks differ).",
    "a bound for all moduli better than Theorem F's 1.4710 (Lemma C2 enters the first text's patterns only where all ranks are 1; for higher ranks exponents and ranks differ and I have no form of the lemma).")
open(p, 'w', encoding='utf-8').write(s)
print("edited")
