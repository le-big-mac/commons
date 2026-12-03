# fix4_l1.py : adds Statement 6 (vi) (the share by the weights) with its proof and the test far_l1.py to result.md,
# and renews the counts of the look-up in part 9 (each replacement must match exactly once).
import re, subprocess
s = open("result.md").read()
reps = [
 ("- (v) U(r)/M(r) → W and r·(U(r)/M(r) − W) → A as r → ∞ along the odd numbers.\n",
  "- (v) U(r)/M(r) → W and r·(U(r)/M(r) − W) → A as r → ∞ along the odd numbers.\n"
  "- (vi) (The share by the weights; given the integers w_k for k ≤ 400.) For every odd r ≥ 801: **u_400(r) ≤ U(r)/M(r) ≤ u_400(r) + 5.7·10^(−40)·√(r+2), where u_400(r) := Σ_(k ≤ 400) w_k·2^(1−k)·R(r, 2k−2)**.\n"),
 ("The bounds of (i) to (iii) fall with r: each is a constant plus positive multiples of 1/r and 1/r². ∎",
  "(vi): for r ≥ 801 and k ≤ 400, need(e) ≤ 2k − 3 ≤ 797 ≤ r and r ≥ 2k − 1, so every pattern with κ⁺ ≤ 400 is in the sum of Step 0 with the factor R(r, 2k−2): the lower bound. By Step 0 the upper bound is that sum plus Σ_(k > 400) w_k·2^(1−k)·ρ_k(r) ≤ 7.7·2^(−400/3)·(1/2)/c_r < 5.7·10^(−40)·√(π(r+2)/8) (Statement 5 (c), Statement 1 (c), Statement 2 (b)), and π/8 < 1. The bounds of (i) to (iii) fall with r: each is a constant plus positive multiples of 1/r and 1/r². ∎"),
 ("*Not exercised:* any odd r above 10001 but the five single sizes; beyond 20001 the bounds rest on the proof alone.\n",
  "*Not exercised:* any odd r above 10001 but the five single sizes (and the sizes of the next item).\n\n"
  "**Far sizes, by the weights** (`far_l1.py`, `far_l1.out`; exact fractions). By Statement 6 (vi) the sum u_400(r) gives U(r)/M(r) to within 5.7·10^(−40)·√(r+2) at every odd r ≥ 801. At 801, 2001, 10001 and 20001 the exact U(r)/M(r) of the integer runs lies in that window. At r = 801, 2001, 10001, 20001, 50001, 100001, 1000001, 10000001, 1000000001 the upper end of the window is below W + C(r)/r (formed for r0 = r), below ū(r), below 0.190110 + 0.822/r and below ū₂(r), and u_400(r) is above the lower bound (iv); r·(u_400(r) − W_400) = 0.799759591 at 801, 0.793917096 at 10001, 0.793465458 at 100001, 0.793415331 at 1000000001 (A = 0.793415325…); U(100001)/M(100001) = 0.190117050571904280828838026444…. The sum T of Step 3 by plain summation in floating point (k from 101 to 2999): 3.783452·10^(−6), against the text's bound 3.792628·10^(−6); the far sum itself with the formula's weights, Σ_(100 < k ≤ 400) w_k·2^(1−k)·ψ(k), is 3.624·10^(−18): the allowance 4·10^(−6) is nearly all slack. *Not exercised:* w_k for k > 400 (bounded, never computed); beyond these sizes the bounds rest on the proof alone.\n"),
 ("*Given: the definition of U(r) in R's Statement 3 (nothing of its proof); Statements 1, 2, 5; by program (`w_l1.py`, `chk_l1.py`): the integers w_k for k ≤ 100 and the sums C(r0) and B below, formed in exact fractions with every square root rounded up.*",
  "*Given: the definition of U(r) in R's Statement 3 (nothing of its proof); Statements 1, 2, 5; by program (`w_l1.py`, `chk_l1.py`): the integers w_k for k ≤ 100 (for (vi): k ≤ 400) and the sums C(r0) and B below, formed in exact fractions with every square root rounded up.*"),
 ("ū(r) ≥ U(r)/M(r) at each of the 4901 odd r from 201 to 10001 and at the five sizes beyond (least room 6.5·10^(−6), at 10001);",
  "ū(r) ≥ U(r)/M(r) at each of the 4901 odd r from 201 to 10001 (least room 6.5·10^(−6), at 10001), at the five sizes beyond, and, by the weights, at five more sizes up to 1000000001;"),
 ("`grep_l1.py` (the searches), `misc_l1.py`, `misc2_l1.py` (single numbers of the text),", "`far_l1.py` (far sizes by the weights; T by plain summation), `grep_l1.py` (the searches), `misc_l1.py`, `misc2_l1.py` (single numbers of the text),"),
 ("`fix1_l1.py` to `fix3_l1.py`, `fill_l1.py` (changes of this text after my reading of it, kept).", "`fix1_l1.py` to `fix4_l1.py`, `fill_l1.py` (changes of this text after my reading of it, kept)."),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps))
