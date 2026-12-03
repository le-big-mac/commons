# fix3_l1.py : third corrections of result.md after my reading of it (each replacement must match exactly once).
s = open("result.md").read()
reps = [
 ("(between …644 and …645; the plan's 0.190109116 is W rounded up, W < 0.190109116)",
  "(between …644 and …645; the plan's 0.190109116 is W rounded at the ninth place, and W is below it)"),
 ("  - (iv) U(r)/M(r) ≥ 0.1901091159 + 0.79341/(r+2); so U(r)/M(r) → W and r·(U(r)/M(r) − W) → A: no constant below 0.7934 can stand in place of 0.85 for all large r.",
  "  - (iv) U(r)/M(r) ≥ 0.1901091159 + 0.79341/(r+2); (v) U(r)/M(r) → W and r·(U(r)/M(r) − W) → A: no constant below 0.7934 can stand in place of 0.85 for all large r.\n  - *Statement 6 is given the integers w_k, k ≤ 100, and two sums over them, by program; see below.*"),
 ("Each bound falls with r. At r = 3801, where the tail is decided: U/M", "Each bound falls with r. At r = 3801 (the plan has its tightest row near 3800 elements): U/M"),
 ("(seen from r = 15 to 10001; not needed: the bounds fall); anything for r ≤ 23.", "(seen from r = 15 to 10001; not needed: the bounds fall); any closed bound for r ≤ 23."),
 ("(seven with the primes 13 and a nonempty set of 5, 7, 11, need 14;", "(seven with the prime 13 and a nonempty set of 5, 7, 11, need 14;"),
 ("(P3) r·(ρ_k(r) − 1) ≤ ψ(k) on 124796 pairs (odd r from 201 to 999 with k from 101 to 400; r = 1201, 1601, 2001, 2401 with k from 101 to 1299)",
  "(P3) r·(ρ_k(r) − 1) ≤ ψ(k) on 203498 pairs (odd r from 5 to 999 with k from 2 to 400; r = 1201, 1601, 2001, 2401 with k from 101 to 1299)"),
 ("*Not exercised:* Step 2 for k ≤ 100 (used in Statement 7 (c) only); the convexity of λ (used in Step 5) beyond its series.",
  "*Not exercised:* the convexity of λ (used in Step 5) beyond its series; the sum T itself (it is bounded on paper and by `w_l1.py` in fractions)."),
 ("Tested on 124796 pairs (never above 0.3423 of ψ), so there is room; but the test is of ψ, not of T.",
  "Tested on 203498 pairs (never above 0.3423 of ψ), so there is room; but the test is of ψ, not of T."),
 ("The plain listing agrees up to κ = 72; beyond it the formula's program is unchecked by a second way, and the weights there are 7·10^(−22) of W in all (W_400 − W_100) or less than 10^(−12) (beyond 60). The planner's constants hold with the listing alone (0.823464 against 0.85).",
  "The plain listing agrees up to κ = 72; beyond it the formula's program is unchecked by a second way. By that program the weights beyond 72 are 9.590·10^(−16) in all (W_400 − W_72) and their terms add 1.732·10^(−13) to C(201) (`misc2_l1.out`). The planner's constants hold with the listing alone (0.823464 against 0.85); the finer ones (0.822, the table, 6.59) take the formula's weights from 73 to 100."),
 ("(three programs agree up to 45, R's text up to 39, the planner's output at 25, 51, 101)",
  "(two programs of mine agree at every odd r up to 45, R's text up to 39, the planner's exact column at 25, 51, 101)"),
 ("**The numbers of this text against the outputs** (`numchk_l1.py`, `numchk_l1.out`): see part 8.", "**The numbers of this text against the outputs** (`numchk_l1.py`, `numchk_l1.out`): see parts 8 and 9."),
 ("`grep_l1.py` (the searches), `numchk_l1.py` (the look-up); `edit1_l1.py` to `edit4_l1.py`, `edit3b_l1.py` (changes of programs, kept).",
  "`grep_l1.py` (the searches), `misc_l1.py`, `misc2_l1.py` (single numbers of the text), `numchk_l1.py` (the look-up); `edit1_l1.py` to `edit5_l1.py`, `edit3b_l1.py` (changes of programs, kept); `fix1_l1.py` to `fix3_l1.py`, `fill_l1.py` (changes of this text after my reading of it, kept)."),
]
for a, b in reps:
    assert s.count(a) == 1, a
    s = s.replace(a, b)
open("result.md", "w").write(s)
print("replaced", len(reps))
