def rep(fn, old, new):
    s = open(fn).read(); assert s.count(old) == 1, (fn, old[:40], s.count(old)); open(fn, 'w').write(s.replace(old, new))
rep('part3a.md', "(`t_z14.py 1 100`, `t_z14b.py`; Z_0(X) from its definition over all 2^14 signings)", "(`t_z14.py`, `t_z14b.py`, `t_z14c.py`; Z_0(X) from its definition over all 2^14 signings)")
rep('part3a.md', "`t_z14.py`: 9268 multisets", "`t_z14.py 1 100` (output `t_z14-1.out`): 9268 multisets")
rep('part3c.md', "| `t_z14.py`, `t_z14b.py` (fourteen elements alone); `p22.py` (the class C in the row) |", "| `t_z14.py`, `t_z14b.py`, `t_z14c.py` (fourteen elements alone); `p22.py` (the class C in the row) |")
rep('part3c.md', "NOT met: largest \\|N′\\| outside the five structures @@NOUT@@, largest W there @@WOUT@@", "288 for \\|N′\\| MET (the bound of Lemma N18 (d), at 256 signings of 5); 412, 384, 2472, 2304 and 1728 NOT met: the largest W outside the five structures is @@WOUT@@")
rep('part7.md', "Three small patch scripts (`fix_w18.py`, `fix2.py`, `fix3.py`: edits of my own test programs before their first full runs) were run through the wrapper.",
    "The small patch scripts (`fix_w18.py`, `fix2.py` to `fix7.py`, `fixtext.py`: edits of my own test programs and of the parts of this text) were run through the wrapper. The first run of `t_w18.py` did not build the structures of Lemma W7 (its coupling of the structures of 5 and of 7 was wrong for that); the second run has a family for them (part 3 (3)).")
print('text patched (fix7)')
