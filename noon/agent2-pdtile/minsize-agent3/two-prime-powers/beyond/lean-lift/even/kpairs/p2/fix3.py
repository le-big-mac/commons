s = open('edit_after_referee.py', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
rep("(Conversely, if NS(p, a) holds, some signing has: NS is exactly that condition. The converse is the referee's offered point; it is not used in Theorem 1 or 2.)",
    "(Conversely, if NS(p, a) holds, some signing has v_(p^a) existing with the parity of r: NS is exactly that condition. The converse is the referee's offered point; it is not used in Theorem 1 or 2.)")
rep("`edit_after_referee.py` (the program that made those changes);\", show=False)",
    "`edit_after_referee.py` (the program that made those changes, run from `result.before-referee-changes.md.txt`, a copy of the text as returned; `fix_tbl.py`, `fix2.py`, `fix3.py` are corrections of that program made before its last run);\", show=False)")
rep("in the list of files, `checks_ref.py`, `checks_ref2.py`, `edit_after_referee.py`; this section.", "in the list of files, the programs and copies of this round; this section.")
open('edit_after_referee.py', 'w', encoding='utf-8').write(s); print("fixed")
