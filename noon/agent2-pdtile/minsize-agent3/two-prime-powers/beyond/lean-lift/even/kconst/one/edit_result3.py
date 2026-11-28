"""One-off edits of result.md, third batch: section 7c (kept for the record)."""
import sys
p = 'result.md'; s = open(p).read(); T = sys.argv[1]
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:50], s.count(old)); s = s.replace(old, new)
rep("with at least four elements in one of its two classes, and a second live level of 3)", "with at least six elements in one of its two classes, and a second live level of 3)")
rep("> 1.252332 if moreover n_1 = n_2 = 2 after the division (pairs at the first level of 3; §7b).",
    "> 1.252332 if moreover n_1 ≤ 4 and n_2 ≤ 4 after the division (pairs or fours at the first level of 3; §7b, §7c).")
rep("> live level of 3 and n_1 ≥ 4 or n_2 ≥ 4**; in particular", "> live level of 3 and n_1 ≥ 6 or n_2 ≥ 6**; in particular")
rep("""Left: shape (1b) with at least two live levels of 3 and at least four
elements in one of the two classes at the first level (the chain of 3 in type EE with fours on top). There the
bound is 1.267958, too large by 0.0147.""", """Left: shape (1b) with at least two live levels of 3 and at least six
elements in one of the two classes at the first level. There the bound is 1.267958, too large by 0.0147. (Every
decoration named in the brief has pairs or fours there, so it is covered.)""")
rep("> when n_1 ≥ 4 or n_2 ≥ 4; for n_1 = n_2 = 2 §7b proves 3/256, which is enough there.) Equally good: any other gain of",
    "> when n_1 ≥ 6 or n_2 ≥ 6; for n_1, n_2 ≤ 4 see §7b and §7c.) Equally good: any other gain of")
rep("| (1b) and n_1 = n_2 = 2 | as (1b), and 3: 1/8; 15 (ranks 1, 1): 3/256 (§7b) | < 0.252332 | 1.252332 |",
    """| (1b) and n_1 = n_2 = 2 | as (1b), and 3: 1/8; 15 (ranks 1, 1): 3/256 (§7b) | < 0.252332 | 1.252332 |
| (1b) and (n_1, n_2) = (4, 4) | as (1b), and 3^j, j ≥ 2: times 9/16 (§7c) | < 0.244316 | 1.244316 |
| (1b) and (n_1, n_2) = (4, 2), (2, 4) | as (1b), and 3: 1/8; 3^j, j ≥ 2: times 3/4 (§7c) | < 0.246636 | 1.246636 |""")
rep("""## 8. Tests
""", """## 7c. Shape (1b) with n_1, n_2 ∈ {2, 4}: the side classes (Lemma S)

**Lemma S.** Let both classes 1, 2 modulo 3 be occupied, with n_1, n_2 ∈ {2, 4} elements (D_1, D_2), and let d = 3^i be
a live level of 3 of rank j ≥ 2. Then P(v_d new at d, v_d ≡ r) ≤ 4·c_(n_1)·c_(n_2)·w_j, with w_2 = 17/512 and
w_j = 2^(−(2j−2))/4 for j ≥ 3 (the weights of shape (1b); c_2 = 1/2, c_4 = 3/8).

*Proof.* (a) The cells of d inside D_1 and D_2 must be flat. A cell that is flat with a common value u ≠ 0 is full with
three classes of the parity of u, so it has three elements (1, 1, 1) or at least five; with n_i ≤ 4 a cell (1, 1, 1)
leaves one element of D_i, which is alone in its cell or makes the sizes (2, 1, 1), and neither is flat. So on the
event every cell inside D_1, D_2 is flat with value 0: all its classes have sums 0. For D_i this has probability
1/2 (n_i = 2, one place), 3/8 (four at one place) or 1/4 (two pairs), at most c_(n_i), and it concerns the signs of D_i
only. (b) These cells have an even number of elements and the value 0, so in (5.1) F_o counts cells inside D_0 only
(D_0: the elements ≡ 0 mod 3; r ≡ |D_0|), and the common value other than 0 that a new value needs (Lemma N) is in a
cell of D_0. The proof of Lemma E° uses only the independence of the cells, (5.1) and that common value; applied
to the k_0 cells of D_0 (the zero cell among them) it bounds their part by 2^(−(k_0−1))/4, and by 17/128 if k_0 = 1.
(c) k_0 ≥ 2j − 3: a live level l with 2 ≤ l ≤ i − 1 has a full class modulo 3^(l−1); if it lay inside D_1, D_1 would
meet three classes modulo 3^l, hence at least three cells of d, each with at least two elements on the event:
n_1 ≥ 6. So the full class lies in the class of 0 modulo 3, and the number of occupied classes of D_0 with 0 grows by
at least 2 at each of these j − 2 levels, starting from 1. (d) For j = 2: c_(n_1)c_(n_2)·max(17/128, 1/8). For j ≥ 3:
k_0 ≥ 3 and c_(n_1)c_(n_2)·2^(−(2j−4))/4. ∎

For (n_1, n_2) = (4, 4) the factor is 9/16 and the sum of shape (1b) falls to < 0.244316; for (4, 2) and (2, 4) it is
3/4, and d = 3 adds Σ_(w ≠ 0) P_4(w)P_2(w) = 1/8: < 0.246636 (`test_S.py`, first lines of `test_S.out`). With §7b for (2, 2)
this settles shape (1b) whenever n_1, n_2 ≤ 4. For n_i ≥ 6 step (a) fails: D_i can hold full cells with values other
than 0 and live levels of its own.

## 8. Tests
""")
rep("- **The constants of Lemmas E5, E9 from class sizes**", """- **Lemma S** (`test_S.py`, `test_S.out`): 3,137 decorations with n_1, n_2 ∈ {2, 4} and a second live level of 3
  (a family on Z_9 listed in the program; chains on Z_27, 81, 243; shaped and planted ones on eight moduli), 4,787
  pairs of a decoration and a live level of rank at least 2, positive share in 724, never above the bound, equal to
  it 34 times (17/512 for (2, 2) and 51/2048 for (2, 4), (4, 2) at rank 2; for (4, 4) the largest value met is 9/512
  against 153/8192; no positive case of rank 3 with (4, 4), which needs more than 15 elements).
- **The constants of Lemmas E5, E9 from class sizes**""")
rep("""**The shape left: (1b) with a second live level of 3 and n_1 ≥ 4 or n_2 ≥ 4.** After division by a power of 3:
n_1, n_2 ≥ 2 even, not both 2 (so d = 3 adds up to 17/128; with n_1 = n_2 = 2 it adds 1/8 and §7b closes the case with
0.00098 to spare), and a further live level of 3.""", """**The shape left: (1b) with a second live level of 3 and n_1 ≥ 6 or n_2 ≥ 6.** After division by a power of 3:
n_1, n_2 ≥ 2 even, one of them at least 6, and a further live level of 3 (n_1, n_2 ≤ 4 is settled in §7b, §7c; the
numbers that follow are the weights of shape (1b) as a whole, and "attained" refers to decorations with n_1, n_2 ≤ 4).""")
rep("""4. With n_1 ≥ 4 the class D_1 (elements ≡ 1 mod 3) must vanish at every d with 9 | d, and a single cell of four
   elements at one place vanishes with probability c_4 = 3/8, not 1/2. A factor 3/4 on all patterns with rank of 3
   at least 2 (they weigh about 0.09 in shape (1b)) would be enough. But D_1 does not give such a factor pattern by
   pattern: with three pairs at 1, 4, 7 modulo 9 in D_1, at the pattern 27 its three cells are pairs and vanish with
   probability 1/2 each, as the weight assumes, while at the pattern 9 it is one full cell and vanishes with
   probability 5/32 instead of 1/2. So this needs a bound for several patterns together, which I do not have.
   (I did not compute this example; the two probabilities are Σ_u P_2(u)³ = 5/32 and P_2(0) = 1/2.)""",
"""4. The side classes for n_1 ≥ 6. For n_1, n_2 ≤ 4 they give the factor 4c_(n_1)c_(n_2) at the powers of 3 (§7c). With
   n_1 ≥ 6 the class D_1 always vanishes with probability at most c_6 = 5/16, but it can hold full cells, so the
   factor is not there pattern by pattern: with three pairs at 1, 4, 7 modulo 9 in D_1, at the pattern 27 its three
   cells are pairs and vanish with probability 1/2 each, as the weight assumes, while at the pattern 9 it is one
   full cell and vanishes with probability 5/32 instead of 1/2 (not computed by program; the two numbers are
   Σ_u P_2(u)³ and P_2(0)). So this needs a bound for several patterns together, which I do not have. The term of
   d = 3 itself is below 17/128 when n_1 ≥ 6; I did not use that.""")
rep("**What I am least sure of.** (0) §7b: written in the last quarter of an hour, tested but read once; its margin\nis 0.00098.",
    "**What I am least sure of.** (0) §7b and §7c: written last, tested but read once; the margin of §7b is 0.00098.")
rep("`edit_result.py`, `edit_result2.py` (one-off scripts", "`test_S.py` (`test_S.out`); `edit_result.py`, `edit_result2.py`, `edit_result3.py` (one-off scripts")
rep("09:29 UTC (both by the clock of the machine); §6b, Lemmas E5, E9, P′ and §7b were found after 09:05 and are the least reread.",
    T + " UTC (both by the clock of the machine); §6b, Lemmas E5, E9, P′, §7b and §7c were found after 09:05 and are the least reread.")
open(p, 'w').write(s); print("ok")
