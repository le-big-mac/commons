s = open('result.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
rep("closed 20:57 UTC, both by the clock of the machine)", "closed 21:02 UTC, both by the clock of the machine)")
rep("What is left is said exactly in §1 (statement 7).", "For the inner decoration, shape (1c) with a layer of at most four elements is treated too (Proposition C, found last). What is left is said exactly in §1 (statement 7).")
rep("for the patterns with N(d*) > 33 (0.000058).", "for the patterns with N(d*) > 33 (0.000058; the three numbers are rounded, the sum 0.018323 is rounded up).")
rep("`add_c.py` (one-off scripts", "`add_c.py`, `fix3.py` (one-off scripts")
open('result.md', 'w').write(s)
