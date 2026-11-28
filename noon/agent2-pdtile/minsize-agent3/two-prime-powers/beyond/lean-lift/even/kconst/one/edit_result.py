"""One-off edits of result.md (kept for the record)."""
p = 'result.md'; s = open(p).read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:60], s.count(old))
    s = s.replace(old, new)
rep("# Conjecture E: proved except in one shape (type EE at the first level of 3, with a second live level of 3); K_even < 1.2680 in general; a bound for composite divisors",
    "# Conjecture E: proved except in one shape (type EE at the first level of 3 with at least four elements in one of its two classes, and a second live level of 3); K_even < 1.2680 in general; a bound for composite divisors")
rep("""> (1b) 1.267958 in the remaining shape (k₃ = 1, not silent; then all of D is ≡ 0 modulo 3^(i₁−1), and after
> division by 3^(i₁−1) both n_1, n_2 are even and at least 2), and 1.233630 if moreover 3 has no second live level.
> **So K_same(D) < 1.2490 < √(π/2) = 1.253314… for every decoration except those of shape (1b) with a second live
> level of 3**; in particular Conjecture E holds, with C = 1.2337, for every decoration on Z_L with 9 ∤ L, and with
> C = 1.1767 for squarefree L.""",
"""> (1b) 1.267958 in the remaining shape (k₃ = 1, not silent; then all of D is ≡ 0 modulo 3^(i₁−1), and after
> division by 3^(i₁−1) both n_1, n_2 are even and at least 2); 1.233630 if moreover 3 has no second live level; and
> 1.252332 if moreover n_1 = n_2 = 2 after the division (pairs at the first level of 3; §7b).
> **So K_same(D) < 1.2524 < √(π/2) = 1.253314… for every decoration except those of shape (1b) that have a second
> live level of 3 and n_1 ≥ 4 or n_2 ≥ 4**; in particular Conjecture E holds, with C = 1.2337, for every decoration
> on Z_L with 9 ∤ L, and with C = 1.1767 for squarefree L.""")
rep("""**Not proved: Conjecture E itself.** Left: shape (1b) with at least two live levels of 3, the chain of 3 in type
EE. There the bound is 1.267958, too large by 0.0147.""",
"""**Not proved: Conjecture E itself.** Left: shape (1b) with at least two live levels of 3 and at least four
elements in one of the two classes at the first level (the chain of 3 in type EE with fours on top). There the
bound is 1.267958, too large by 0.0147.""")
rep("""| (1b) and no second live level of 3 | the same, ranks of 3 at most 1 | < 0.233630 | 1.233630 |""",
"""| (1b) and no second live level of 3 | base weights, ranks of 3 at most 1 | < 0.233630 | 1.233630 |
| (1b) and n_1 = n_2 = 2 | as (1b), and 3: 1/8; 15 (ranks 1, 1): 3/256 (§7b) | < 0.252332 | 1.252332 |""")
rep("""## 8. Tests
""", """## 7b. Shape (1b) with n_1 = n_2 = 2

Let D have exactly two elements ≡ 1 and two ≡ 2 (mod 3) (shape (1b) after the division, pairs at the first level).
Then (i) d = 3 adds Σ_(w ≠ 0) P_2(w)² = 1/8, not 17/128; and (ii) **for d = 3·5^j with k cells,
P(v_d new at d, v_d ≡ r) ≤ 3/256**: 65/16384 for k = 1, and 2^(−(k−1))·(4 + 2(k − 1))/256 for k ≥ 2. With these two weights
the sum of shape (1b) is < 0.252332 (`caseA.py`, `caseA.out`), which is below √(π/2) − 1 by 0.00098.

*Proof of (ii).* In the proof of Lemma P′ (p = 5) the case a ≠ 0 in a cell needs at least two elements ≡ 1 or 2 (mod 3)
in each of its five columns, ten in all; there are four. So a = 0 in every cell. *All cells constant, k ≥ 2:* the
zero cell with b ≠ 0 costs at most 4^(−3), a cell c ≠ 0 with b ≠ 0 at most 4^(−4) (five columns), the other cells
c′ ≠ 0 at most 1/2 each: P ≤ 2^(−(k−1))/64 + (k − 1)·2^(−(k−2))/256 = 2^(−(k−1))·(4 + 2(k−1))/256 ≤ 3/256. *At least two
cells not constant:* 2^(−(k−1))·4^(−3)/2 ≤ 1/256, as in §7. *k = 1:* the event is: for some even b ≠ 0,
s_(0x) − b = s_(1x) = s_(2x) =: u_x for x = 1, …, 4, and s_(10) = s_(20) =: u_0, with (u_x) not constant in x ∈ Z_5 (v_d ≠ v_(d/3) needs
g not constant, and g_x = u_x − f_1). Let T be the set of columns x ∈ {1, …, 4} that hold an element ≡ 1 or 2 (mod 3).
If T is empty, u_x = 0 for x ≥ 1, so u_0 ≠ 0, and all four such elements are in column 0:
P ≤ Σ_(b ≠ 0) ∏_(x=1..4) P_(n_0x)(b) · Σ_(w ≠ 0) P_2(w)² ≤ (257/32768)·(1/8) (the first factor as in Lemma E5). If x₁ ∈ T, then
π_(x₁)(b) ≤ 1/8 for every even b ≠ 0: the sizes (n_1, n_2) in that column are (2, 0) or (0, 2) (then π = P_(n_0)(b)·P_2(0) ≤ 1/8),
(2, 2) (then π = P_(n_0)(b)/4 + (P_(n_0)(b+2) + P_(n_0)(b−2))/16, which is 1/16 if n_0 = 0 and at most 1/16 + (3/4)/16 = 7/64 if
n_0 ≥ 2), or (1, 1) with n_0 odd (then π = (P_(n_0)(b+1) + P_(n_0)(b−1))/4 ≤ (1/2)/4, the two values lying on one side of 0);
the other sizes have two parities in the column. So Σ_(b ≠ 0) ∏_(x=1..4) π_x(b) ≤ (1/8)·Σ_(b ≠ 0) ∏_(x ≠ x₁) π_x(b)
≤ (1/8)·max_x Σ_(b ≠ 0) π_x(b)³ (Hölder for three sequences) ≤ (1/8)·(65/2048): for a column outside T, Σ_(b ≠ 0) P_n(b)³ ≤ 65/2048
(its largest value, at n = 4; exact for even n ≤ 40, and at most (c*_16)² < 0.0305 for n ≥ 16; `caseA.out`), and for a
column in T, Σ_b π³ ≤ (1/8)²·Σ_b π ≤ 1/64. ∎

## 8. Tests
""")
rep("""- **The constants of Lemmas E5, E9 from class sizes**""",
"""- **§7b** (`caseA.py`, `caseA.out`): 5,917 planted decorations with exactly two elements ≡ 1 and two ≡ 2 (mod 3), on
  Z_15, 45, 75, 225, 375, 525, d = 15, 75, 375 with k = 1, 2, 3 cells: positive share in 889, never above the bounds of
  (ii) (largest 1/512 for k = 1, 2 and 1/1024 for k = 3); the share at d = 3 never above 1/8; the constant 65/2048.
- **The constants of Lemmas E5, E9 from class sizes**""")
rep("""**The shape left: (1b) with a second live level of 3.** After division by a power of 3: n_1, n_2 ≥ 2 even (so d = 3
adds up to 17/128), and a further live level of 3.""",
"""**The shape left: (1b) with a second live level of 3 and n_1 ≥ 4 or n_2 ≥ 4.** After division by a power of 3:
n_1, n_2 ≥ 2 even, not both 2 (so d = 3 adds up to 17/128; with n_1 = n_2 = 2 it adds 1/8 and §7b closes the case with
0.00098 to spare), and a further live level of 3.""")
rep("""**What I am least sure of.** (1) §6b and Lemmas E5, E9, P′ (written last and fast;""",
"""**What I am least sure of.** (0) §7b: written in the last quarter of an hour, tested but read once; its margin
is 0.00098. (1) §6b and Lemmas E5, E9, P′ (written late and fast;""")
rep("""about 09:25 UTC; §6b and Lemmas E5, E9, P′ were found in the last twenty minutes and are the least reread.""",
    """about 09:35 UTC; §6b, Lemmas E5, E9, P′ and §7b were found in the last half hour and are the least reread.""")
rep("""`extras.py` (`extras.out`); `counts.py` (`counts.out`).""", """`extras.py` (`extras.out`); `counts.py` (`counts.out`); `caseA.py` (`caseA.out`); `dec.out` (the tool on the
brief's examples); `edit_result.py` (a one-off script that made the last edits of this file).""")
rep("""single inline edit of my own `test_P.py` (adding a second record to its output) was run with the system
interpreter directly, not through the cap.""", """single inline edit of my own `test_P.py` (adding a second record to its output) was run with the system
interpreter directly, not through the cap; one edit of `caseA.py` was made with `sed`; and the interpreter was
once called directly for its version only.""")
open(p, 'w').write(s)
print("ok")
