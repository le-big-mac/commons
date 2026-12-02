"""one-off edit of part37.md: the lines of t_a3d.py and of a second run of the family rand of t_z1.py"""
s = open('part37.md').read()
def rep(old, new):
    global s
    assert old in s, old[:70]
    s = s.replace(old, new)
rep("@@LINES:t_z1-fixed.out|t_z1-bx-1.out|t_z1-rand-1.out|t_z1-e664-1.out:^SUMMARY@@", "@@LINES:t_z1-fixed.out|t_z1-bx-1.out|t_z1-rand-1.out|t_z1-rand-2.out|t_z1-e664-1.out:^SUMMARY@@")
rep("Not asserted: that η|V is bad at m for the classes V (only their sizes and sums); the seven classes modulo 7^j in (c).",
    "A second, denser test of the same assertions on small sub-multisets (`t_a3d.py`): U = D (ten elements in one class modulo 5), or D with one pair of another class, on Z_175, Z_875 or Z_1225; the residues of D modulo 25 follow a random composition of ten over five classes or a list ((6,1,1,1,1), (2,2,2,2,2), (5,5,0,0,0), (3,3,2,1,1), (5,1,1,1,2), …), with a second digit where the modulus has 125, and the residues modulo 7 or 49 come from a small palette, or the largest class of D modulo 25 gets different residues modulo 7 and the other elements one residue (the structure (c) for the sizes (6,1,1,1,1), near misses of it for other lists):\n\n@@LINES:t_a3d-1.out:^seed@@\n\nNot asserted: that η|V is bad at m for the classes V (only their sizes and sums); the seven classes modulo 7^j in (c).")
open('part37.md', 'w').write(s)
s = open('part37.md').read()
rep("`t_a3.py`, `t_z23.py`, `t_b16.py`, `t0.py`;", "`t_a3.py`, `t_a3d.py`, `t_z23.py`, `t_b16.py`, `t0.py`;")
open('part37.md', 'w').write(s)
s = open('part37.md').read()
rep("(by R16a itself R14a's proof of its Lemma I up to the least divisor)", "(in R16a's words \"R14a's proof of its Lemma I, up to the use of Lemma U16\")")
rep("(iii), (iv) are built on `record20`, section 36's record taken as a class (the coordinator's; in Z20's `builds.py`);", "(iii), (iv) are built on `record20`, section 36's record of twenty taken as a class, as it stands in Z20's `builds.py` (by the comment there from the planner's `pieces24.out`);")
open('part37.md', 'w').write(s)
s = open('part37.md').read()
rep("48 for (v) and 31778 for (i) and (ii); the counts gave these.", "48 for (v) and 31778 for (i) and (ii); the counts gave these (no file of mine records the expectation before the run).")
open('part37.md', 'w').write(s)
