m = open('mk_result.py').read()
old = "Corollary 6, Proposition 7, Theorem 7 and Proposition 9 on decorations with levels above the first: not tested at all (Theorem 5 is, on squarefree moduli)."
assert old in m
m = m.replace(old, "Corollary 6, Proposition 7, Theorem 7 and Propositions 9, 10 on decorations with levels above the first: not tested at all (Theorem 5 is, on squarefree moduli; and on Z_105 and Z_165 the runs of `t_share.py` agree with what Corollaries 4 and 6 give for a shared single there, the family's value minus the weight f_p·f_q/2 of the lost pair, 336/512 and 5136/8192: it is attained and not exceeded). Nothing was counted on Z_2145 itself.")
open('mk_result.py', 'w').write(m)
b = open('part_b.txt').read()
old = "`part_a.txt`, `part_b.txt`, `fix_a.py` to `fix_d.py`, `mk_result.py`"
assert old in b
b = b.replace(old, "`part_a.txt`, `part_b.txt`, `fix_a.py` to `fix_e.py`, `mk_result.py`")
open('part_b.txt', 'w').write(b)
