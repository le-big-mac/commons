"""One-off edits of result.md, second batch (kept for the record)."""
p = 'result.md'; s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:50], s.count(old)); s = s.replace(old, new)
rep("about 09:35 UTC; §6b, Lemmas E5, E9, P′ and §7b were found in the last half hour and are the least reread.",
    "09:29 UTC (both by the clock of the machine); §6b, Lemmas E5, E9, P′ and §7b were found after 09:05 and are the least reread.")
rep("Three places where 0.0147 can be found, none carried out:", "Four places where 0.0147 might be found, none carried out:")
rep("`edit_result.py` (a one-off script that made the last edits of this file).", "`edit_result.py`, `edit_result2.py` (one-off scripts that made the last edits of this file).")
open(p, 'w').write(s); print("ok")
