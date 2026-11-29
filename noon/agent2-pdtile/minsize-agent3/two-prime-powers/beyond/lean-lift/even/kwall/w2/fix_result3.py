"""One-off: two last corrections of result.md; each old string must occur exactly once."""
s = open("result.md").read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
rep("Tested with two and three cells on Z_75 only (452 pairs with P(E_1) > 0 in case (C); the bound is met up to 1024/1025).", "Tested with more than one cell on Z_75 only (there 452 pairs with P(E_1) > 0 in case (C), those with one cell included; the bound is met up to 1024/1025 with one cell and with two cells), and never with two cells in Cand.")
rep("I did not open the other two roles' folders nor any file whose name begins with `expect` or `score`.", "I listed the three role folders once at the start (all three were empty) and did not look into the other two again; I opened no file whose name begins with `expect` or `score`.")
rep("`fix_result.py`, `fix_result2.py` (corrections", "`fix_result.py`, `fix_result2.py`, `fix_result3.py` (corrections")
open("result.md", "w").write(s)
print("done")
