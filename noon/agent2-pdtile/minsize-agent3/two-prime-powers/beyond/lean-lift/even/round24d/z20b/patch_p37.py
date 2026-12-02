"""one-off edit of part37.md and mkresult.py after (B6) to (B9) were added to t_z23.py and a second run of famE was made"""
s = open('part37.md').read()
def rep(old, new):
    global s
    assert old in s, old[:60]
    s = s.replace(old, new)
rep("|Z(C)| ≤ 31792, and |Z(C)| ≤ 31778 if no class has exactly three elements. Families:",
    "|Z(C)| ≤ 31792, and |Z(C)| ≤ 31778 if no class has exactly three elements; (B6) for (16,2,2): η is one-to-one on Y_E(C); (B7) for every c ∈ Y_new(C) and every witness (j_1, e) of c: v_5(e) is the level k_D of the structure of D, c|D = ±π_D, and the three elements of each class of three are congruent modulo e; (B8) for (8,6,6): every c ∈ Y_E(C) has one sign on the class of eight and the other on both classes of six; (B9) Y_E(C) = ∅ if no level of 7 is live for C; (B4′) with fewer than ten elements of D in C: |Y_E(C)| at most 32, 48, 30, 48, 0, 8, 0, 2 by row. Families:")
rep("@@LINES:t_z23-fixed.out|t_z23-rand-1.out|t_z23-fam-1.out|t_z23-famE-1.out:^SUMMARY@@", "@@LINES:t_z23-fixed.out|t_z23-rand-1.out|t_z23-fam-1.out|t_z23-famE-1.out|t_z23-famE-2.out:^SUMMARY@@")
rep("By row, over the four families together (formed by `mkresult.py` from the lines \"3-split …\" of the four outputs):", "By row, over these five runs together (formed by `mkresult.py` from the lines \"3-split …\" of the five outputs):")
rep("Not asserted: \"one of at most ε(|U_st|) signings\" (Statement 5); \"(ii) with this k and this m\" for the pairs (it is asserted for sub-multisets by `t_a3.py`); the congruence modulo e of the classes of three (Statement 6); that η is one-to-one on Y_E(C) (Statement 7 (a): its number 32 is asserted, and `t_z1.py` asserts the fibres of all of Y(C)); the second line of Statement 7 (b) (0, 8, 0 for the rows (10,8,2), (10,6,4), (8,8,4) with at most nine elements of D) and Statement 7 (c), (d); the row sums of Statement 9 for the sizes (9,4,4,3) apart from (B2), (B4), (B5). The moduli of this test have the primes 3, 5, 7 only. I did not record whether a signing of Y_E(C) with a pair that is not of the kind E was met.",
    "Not asserted: \"one of at most ε(|U_st|) signings\" (Statement 5); \"(ii) with this k and this m\" for the pairs beyond (B7) (it is asserted for sub-multisets by `t_a3.py`); the row sums of Statement 9 for the sizes (9,4,4,3) apart from (B2), (B4′), (B5). The moduli of this test have the primes 3, 5, 7 only, so there the kind E is \"bad at 7\" and (B9) says little. The summaries give the number of signings of Y_E(C) that have a pair not of the kind E, and the number of multisets without a live level of 7.")
rep("but I did not write it out and nothing here uses it; a test of Statement 7 (c), (d); moduli with 11 or 13", "but I did not write it out and nothing here uses it; moduli with 11 or 13")
rep("The first run of `t_a3.py` had nearly all U of sixteen elements", "The clauses (B6) to (B9) and (B4′) were added to `t_z23.py` after its first full runs, and all five runs in the folder are from the final program. The first run of `t_a3.py` had nearly all U of sixteen elements")
open('part37.md', 'w').write(s)
m = open('mkresult.py').read()
old = "for f in ('t_z23-fixed.out', 't_z23-rand-1.out', 't_z23-fam-1.out', 't_z23-famE-1.out'):"
assert old in m
m = m.replace(old, "for f in ('t_z23-fixed.out', 't_z23-rand-1.out', 't_z23-fam-1.out', 't_z23-famE-1.out', 't_z23-famE-2.out'):").replace("of the four outputs of t_z23.py", "of the five outputs of t_z23.py")
open('mkresult.py', 'w').write(m)
