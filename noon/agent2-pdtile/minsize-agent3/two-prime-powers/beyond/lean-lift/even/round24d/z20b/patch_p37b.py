"""one-off edit of part37.md after the family e664 of t_z1.py and the style c3 of t_a3.py were added"""
s = open('part37.md').read()
def rep(old, new):
    global s
    assert old in s, old[:70]
    s = s.replace(old, new)
rep("Three families: `fixed` (", "Families: `fixed` (")
rep("the second pair aligned with the first, swapped, equal or random at each prime). The lines of the fixed family and the three summaries:",
    "the second pair aligned with the first, swapped, equal or random at each prime); `e664` (the class of sixteen is the planted control of Z20's `test_b16.py`, sixteen elements on Z_15 with |Z| = 1872 + 10 (by Z20 the 10 is the number of T16's Remark E664′), lifted to the class 0 modulo 3 of Z_45 or of Z_315: there Y(C_16) is not empty and |Z(C_16)| > 1872, the case in which Statement 3 allows more than 32256; the two pairs at random). The lines of the fixed family and the summaries:")
rep("@@LINES:t_z1-fixed.out|t_z1-bx-1.out|t_z1-rand-1.out:^SUMMARY@@", "@@LINES:t_z1-fixed.out|t_z1-bx-1.out|t_z1-rand-1.out|t_z1-e664-1.out:^SUMMARY@@")
rep("D in the structures (a), (b), (c), near them, or at random. For EVERY signing", "D in the structures (a), (b), (c), near them, at random, or with a third level of 5 (the six of (6,1,1,1,1) holding a full group one level higher). For EVERY signing")
rep("@@LINES:t_a3-1.out|t_a3-2.out|t_a3-3.out|t_a3-control.out:^seed@@", "@@LINES:t_a3-1.out|t_a3-2.out|t_a3-3.out|t_a3-4.out|t_a3-control.out:^seed@@")
rep("so (ii) cannot hold there; the test has such multisets only by chance).", "so (ii) cannot hold there; the test has a style for it).")
rep("its generator was changed (`patch_a3.py`) and the three runs in the folder are from the changed program.", "its generator was changed (`patch_a3.py`, and `patch_a3b.py` for the third level of 5), and the runs in the folder are from the final program. The family `e664` was added to `t_z1.py` late (`patch_z1.py`), and its runs in the folder are from the final program as well.")
rep("(corrected; the outputs in the folder are from the final program; `t_z1.py` and `t_a3.py` ran before a table of forms was added to `lib3.py`'s `bad_vec`, which they do not call)", "(corrected; the outputs in the folder are from the final programs)")
open('part37.md', 'w').write(s)
