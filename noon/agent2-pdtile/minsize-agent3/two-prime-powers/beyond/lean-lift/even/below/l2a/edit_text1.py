# edit_text1.py -- edits of result.src.md after the second form of the hand estimates (each replacement asserted once).
s = open('result.src.md', encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    if s.count(a) == 0 and b in s:
        return                      # already made (the script may be run again)
    assert s.count(a) == n, (s.count(a), a[:60])
    s = s.replace(a, b)
rep("(with 0.03281 in the place of 0.016281 this proof does not close, at two places that part 7 names)",
    "(with 0.03281 in the place of 0.016281 this proof does not close: part 7)")
rep("**(P3)** For m > 600 all other rows by hand: seventeen constants (part 3.5), the largest against 1/4 being 0.243702.",
    "**(P3)** For m > 600 all other rows by hand: eighteen constants (part 3.5), the largest against 1/4 being 0.236625.")
rep("I take five constants that hold for EVERY size, table and hypothesis alike (b ≤ (4/5)M, os ≤ (3/5)M, O ≤ Z/4, NP ≤ Z/40, NU ≤ (6/25)M; checked on the table in integers), which gives 0.78 in the place of 0.69.",
    "I take constants that hold for EVERY size, table and hypothesis alike (b ≤ (4/5)M, os ≤ (3/5)M, O ≤ Z/4, NP ≤ Z/40, NU ≤ (6/25)M; and W̄, V̄ themselves for the odd sizes from 101 on; all checked on the table in integers), which gives 0.78 in the place of 0.69, and 0.683125 where both odd classes have at least 101 elements.")
rep("   - *One fact more than (B1) to (B4):* c_a·c_b ≤ c_(a+b), which the hand estimates use four times; proved in a line (part 3.1).",
    "   - *One fact more than (B1) to (B4):* c_a·c_b ≤ c_(a+b), which the hand estimates H6b2, J3, J4 and J5 use; proved in a line (part 3.1).")
rep("the row (m − 202, 190, 12) is 0.393958 at 100001); the hand constant 0.516111 holds them.",
    "the row (m − 202, 190, 12) is 0.393958 at 100001); the hand constant 0.513526 holds them.")
rep("All seventeen constants are within their bounds (`p3-circ.out`): H1 to H6b ≤ 1/4;",
    "All eighteen constants are within their bounds (`p3-circ.out`; there each is rounded up at six places): H1 to H6b2 ≤ 1/4;")
rep("- **J1**, (m), (m − 1, 1): NU(m) ≤ ū(m) ≤ u₆₀₁ ≤ **0.191524**.", "- **J1**, (m), (m − 1, 1): NU(m) ≤ ū(m) ≤ u₆₀₁ ≤ **0.191525**.")
rep("≤ **0.332344**. *Uses (F2), (F4), (F5), (F6).*", "≤ **0.332345**. *Uses (F2), (F4), (F5), (F6).*")
rep("At most u₆₀₁ + 36/625 ≤ **0.249124** (number and (O6)).", "At most u₆₀₁ + 36/625 ≤ **0.249125** (number and (O6)).")
rep("≤ u₆₀₁ + (1 + ν)·602/1202 ≤ **0.700510**. (The planner's O1.)", "≤ u₆₀₁ + (1 + ν)·602/1202 ≤ **0.700511**. (The planner's O1.)")
rep("At most u₆₀₁ + (1 + ν)·(41/40)·√((2/π)·603/(4·598)) ≤ **0.608831**.", "At most u₆₀₁ + (1 + ν)·(41/40)·√((2/π)·603/(4·598)) ≤ **0.608832**.")
rep("≤ u₆₀₁ + ((1 + ν)·(41/40) − 1) ≤ **0.233212** ((F6)).", "≤ u₆₀₁ + ((1 + ν)·(41/40) − 1) ≤ **0.233213** ((F6)).")
rep("At most ν + 0.5425·√((2/π)·603/(201·401)) ≤ **0.053720**.", "At most ν + 0.5425·√((2/π)·603/(201·401)) ≤ **0.053721**.")
rep("PP(a, c) ≤ 0.5425·M(a)·M(c), a·c ≥ 201·(m − 201).", "PP(a, c) ≤ 0.5425·M(a)·M(c) (both classes above 200), a·c ≥ 201·(m − 201).")
rep("(with (F6) alone it comes to about 0.28)", "(with (F6) alone it comes to about 0.275)")
open('result.src.md', 'w', encoding='utf-8').write(s)
print('ok')

# ---- second batch ----
s = open('result.src.md', encoding='utf-8').read()
rep("where one constant is given it bounds both, because the number of (O6) is at most the row's number, R's Remark OS≤, and in the cases below both are bounded by the same expression).",
    "where one constant is given, the expression bounds the row's number, and the number of (O6) is not larger: it is the same number in J1, J2, J4 and in J5 with a, c even, and in J3 the sum over |s| ≥ 3 is a part of |E|).")
rep("| (P3) | `p3_consts.py circ` (with `hand_lib.py`) | `p3-circ.out` | (U1) to (U5) on the table; the seventeen constants; (5/4)·√(2/π) |",
    "| (P3) | `p3_consts.py circ` (with `hand_lib.py`) | `p3-circ.out` | (U1) to (U6) on the table; the eighteen constants, each rounded up at six places; (5/4)·√(2/π) |")
rep("*No numbered hypothesis. By program: parts (P1) and (P2) of the proof and the five comparisons (U1) to (U5) on the table (part 4).*",
    "*No numbered hypothesis. By program: parts (P1) and (P2) of the proof and the six comparisons (U1) to (U6) on the table (part 4).*")
rep("All in exact integers or fractions; floating point only in the printed decimals. Every program was run as `bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B …`; the second chain of runs is `runs2.sh`.",
    "All in exact integers or fractions; floating point only in the printed decimals (rounded to the nearest; the hand constants of `p3-circ.out` are rounded up). Every program was run as `bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B …`; the chains of runs are `runs2.sh`, `runs3.sh`, `runs4.sh`. The three runs of the proof take about 62, 10 and 1 seconds.")
rep("**What I changed:** the five uniform constants for every size in the place of W̄, V̄ for classes of table size (the constant 0.78 for 0.69 in I9); Remark O7 named as given; the split of I9 at 20z < m with the sub-case z ≥ 101 (the planner: \"needs a careful split in z\");",
    "**What I changed:** the uniform constants (U1) to (U6) for every size in the place of W̄, V̄ for classes of table size (the constants 0.78 and 0.683125 for 0.69 in I9); Remark O7 named as given; the split of I9 into four cases, at z ≤ 99 or z ≥ 101 and at 20z < m or 40z < m (the planner: \"needs a careful split in z\");")
rep("**What I searched:** in the plan, L1, N, T200 and R, with the line breaks taken out, the stems \"m/20\", \"4/5\", \"3/5\", \"0.78\", \"39/50\", \"52/103\", \"uniform\", \"not heavy\", \"c_(a+b)\". \"m/20\", \"4/5\", \"3/5\", \"39/50\" occur in none of the five;",
    "**What I searched:** in the plan, L1, N, T200 and R, with the line breaks taken out, the stems \"m/20\", \"4/5\", \"3/5\", \"0.78\", \"39/50\", \"52/103\", \"uniform\", \"not heavy\", \"c_(a+b)\" (and in the plan \"m/40\", \"40z\": none). \"m/20\", \"4/5\", \"3/5\", \"39/50\" occur in none of the five;")
rep("**The plan** (`below/plan-tail/plan-tail.md`): read whole; of its files I opened `step.py` (the first eighty lines), `consts.out`, `capall.out`, `heavy-hyp-L-wide.out`, `sparse-3.out` and the end of `step-a-L-wide.out`, the outputs after my own runs of (P1) and (P2).",
    "**The plan** (`below/plan-tail/plan-tail.md`): read whole; of its files I opened `step.py` (the first eighty lines) and `consts.out` before my own runs (a slip, part 9), and `capall.out`, `heavy-hyp-L-wide.out`, `sparse-3.out` and the last six lines of `step-a-L-wide.out` after my own runs of (P1) and (P2).")
rep("I took the numbers of the sizes 18 to 200 from the file and those below 18 from its `inputs200.out`; I did not open T24, sa or T26.",
    "I took the numbers of the sizes 18 to 200 from the file and those below 18 from its `inputs200.out` (and read its `inputs200.py` to see what that output is); I did not open T24, sa or T26.")
open('result.src.md', 'w', encoding='utf-8').write(s)
print('ok 2')

# ---- third batch ----
s = open('result.src.md', encoding='utf-8').read()
rep("So the row takes numbers of sizes below m, which are as in R by C(r), r < m, and its own NP(m) or NU(m), which are as in R by the paragraph above.",
    "So the row takes numbers of sizes below m, which are as in R by C(r), r < m, and its own NP(m) or NU(m), which are as in R by the paragraph above. (How far down: a row may take a number of any size from 1 to m − 1; a class of two elements takes b(2), a row (a, c, 1) takes NU(2). In a heavy row of a size m > 600 every size taken is at most 200, a table number, or at least m − 200, a hypothesis number. Nothing else is used: the table below 201, the hypothesis for the sizes from 201 to m − 1, and N's and L1's bounds for NP and NU of the sizes from 201 to m.)")
open('result.src.md', 'w', encoding='utf-8').write(s)
print('ok 3')

# ---- fourth batch ----
s = open('result.src.md', encoding='utf-8').read()
rep("In the bound for S′ I drop the two sums that contain t_X and the terms t_X inside u_X and P(y+z)·2^x inside δ (dropping a term of a minimum raises it).",
    "The bound for S′ is the least of five sums. I drop the two sums that contain t_X (t_X + t_Y + t_Z and t_X + u_Y + u_Z), the entry t_X in u_X and in min(t_X, t_Y, t_Z, δ), and the entry NP(y+z)·2^x in δ; dropping a sum or an entry of a minimum does not lower it.")
rep("by multiplying with constants that are not negative (asserted by the test \"F(m+2) ≤ F(m)\" below, and in each line by b ≥ Z, os ≤ b, Z(y+z) ≥ 2·M(y)·M(z) for the table numbers), adding,",
    "by multiplying with constants that are not negative (in F2, F4, F6b because b(r) ≥ Z(r) for the even table sizes, asserted as (U0) by `p3_consts.py`, and ζ_(y+z) ≥ ζ_y·ζ_z by (F6); in F3, F6b because os ≤ b, (U3); in G3 because Z(y+z) ≥ 2·M(y)·M(z) for odd y, z: the two terms s = ±1 of the sum of L1's Statement 3 (a)), adding,")
open('result.src.md', 'w', encoding='utf-8').write(s)
print('ok 4')

# ---- fifth batch ----
s = open('result.src.md', encoding='utf-8').read()
rep("Statement 1 (a), (b), (c), (d); Statement 2 (b), (c); Statement 3 (b), (c); Statement 4.*",
    "Statement 1 (a), (b), (c), (d); Statement 2 (b), (c); Statement 3 (a), (b), (c); Statement 4.*")
rep("| (P3) | `p3_consts.py circ` (with `hand_lib.py`) | `p3-circ.out` | (U1) to (U6) on the table;",
    "| (P3) | `p3_consts.py circ` (with `hand_lib.py`) | `p3-circ.out` | (U0) to (U6) on the table;")
open('result.src.md', 'w', encoding='utf-8').write(s)
print('ok 5')

# ---- sixth batch ----
s = open('result.src.md', encoding='utf-8').read()
rep("`sparse-3.out` and the last six lines of `step-a-L-wide.out` after my own runs of (P1) and (P2).",
    "`sparse-3.out`, `sparse-1.out`, `famlim.out` and `step-a-L-wide.out` (its last six lines, and by a command its largest numbers) after my own runs of (P1) and (P2).")
open('result.src.md', 'w', encoding='utf-8').write(s)
print('ok 6')
