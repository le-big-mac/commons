"""Three more corrections of wording in what after_referee.py added (none in the text as returned)."""
s = open('result.md').read()
def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:80]); s = s.replace(old, new)
rep("as its Theorem 1 the reduction for a layer in one class (Proposition C (i) to (iii)), and in its Theorem 3",
    "as its Theorem 1 the reduction for a layer in one class (by the referee's comparison below, \"the set equality that E1's (i) to (iii) give as an inequality\"), and in its Theorem 3")
rep("Theorem A and Corollary B I did not find among its statements.",
    "Theorem A and Corollary B I did not find among the statements of its §1.")
rep("and the words \"with small layers\" in one sentence of statement 8 (change 6).",
    "and the words \"with small layers\" in one sentence of statement 8 (change 6); change 5 rewords, in the proof of Theorem A (c), the sentence on what the program adds, and no step.")
rep("`after_referee2.py` (corrections of wording in what the first had added),",
    "`after_referee2.py`, `after_referee3.py` (corrections of wording in what the first had added; `fix_ar2.py` repaired the second before it ran),", n=2)
open('result.md', 'w').write(s)
print("ok")
