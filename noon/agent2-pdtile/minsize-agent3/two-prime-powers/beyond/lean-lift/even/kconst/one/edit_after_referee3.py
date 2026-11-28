"""Three more small corrections of the text added after the referee's report (exact replacements)."""
p = 'result.md'; s = open(p).read()
def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (old[:60], s.count(old)); s = s.replace(old, new)
rep("there 0.357668 by my program for N ≤ 61 and below 0.357723 with its tail);",
    "there 0.357668 by my program for N ≤ 61 and below 0.357724 with its tail);")
rep("""now "there 0.357668 by my program for N ≤ 61 and below 0.357723 with
  its tail".""", """now "there 0.357668 by my program for N ≤ 61 and below 0.357724 with
  its tail" (0.357668 rounded to six places, plus the tail 5.5·10^(−5)).""")
rep("""Not checked by it, in its words: the first text and the text on
the limits "read whole …, neither refereed", of the second text "lines 75 to 194";""",
    """Not checked by it, in its words: the first text and the text on
the limits were read whole by it and not refereed by it ("neither refereed"), of the second text it read "lines 75
to 194";""")
rep("at 10:28 UTC, by `edit_after_referee.py`; no referee has read the text since.",
    "between 10:28 and 10:32 UTC, by `edit_after_referee.py`, `edit_after_referee2.py` and `edit_after_referee3.py`; no\nreferee has read the text since.")
rep("`edit_after_referee.py` and `edit_after_referee2.py`\n(the changes of §11)", "`edit_after_referee.py`, `edit_after_referee2.py`,\n`edit_after_referee3.py` (the changes of §11)")
open(p, 'w').write(s); print("ok")
