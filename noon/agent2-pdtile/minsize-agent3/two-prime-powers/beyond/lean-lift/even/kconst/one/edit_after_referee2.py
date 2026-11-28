"""Four small corrections of the text added by edit_after_referee.py (exact replacements, each found once)."""
p = 'result.md'; s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:60], s.count(old)); s = s.replace(old, new)
rep("One fresh instance of the same model as the author, briefed as a\nreferee by the author of the brief,",
    "One fresh instance, briefed as a\nreferee by the author of the brief,")
rep('hand"; of the sums, "every number of §6a, §6b, §7b, §7c is confirmed', 'hand"; of the sums, "Every number of §6a, §6b, §7b, §7c is confirmed')
rep("""For the record: I wrote Lemma N before I opened the second text (I read its lines 88 to 117 later that hour, for
Lemma 5), from the first text's (T2) and (T4); that does not change whose argument it is.""",
    """For the record: I wrote Lemma N before I opened the second text (I opened it later, for its Lemma 5), starting from
the first text's (T2) and (T4); that does not change whose argument it is.""")
rep("""of shape (1b) falls to 0.247776, below √(π/2) − 1; that combination is not part of this text. Of this text it uses
Lemmas N, C, E°, E5, P′, the shapes and the sums, and not Lemma E9, §7b or §7c.""",
    """of shape (1b) falls to 0.247776, below √(π/2) − 1; that combination is not part of this text.""")
rep("after the referee's report: `after_referee.py` (`after_referee.out`), `edit_after_referee.py` (the changes of §11).",
    "after the referee's report: `after_referee.py` (`after_referee.out`), `edit_after_referee.py` and `edit_after_referee2.py`\n(the changes of §11), `result.changes-after-referee.diff` (the returned text against this one).")
open(p, 'w').write(s); print("ok")
