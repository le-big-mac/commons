p = '/home/agent3/lean/lift-check/even/fifteen/t14/revise.py'; s = open(p).read()
def sub(old, new):
    global s
    assert s.count(old) == 1, old[:60]; s = s.replace(old, new)
sub("- Remark 66 (the third referee's part E): taken whole; the table keeps 120 and 604 with 112 and 596 beside them. Remark 66′, on the row (6,6) of T12's Theorem A: taken as a remark about that text.",
    "- Remark 66 (the third referee's part E): taken whole; the table keeps 120 and 604 with 112 and 596 beside them. Remark 66′, on the row (6,6) of T12's Theorem A: taken as a remark about that text.\n- Under Lemma R14: the first referee's example on Z_75 (from the table of its verdicts) that the hypothesis 3 ∤ d cannot be dropped in (i); recounted by me (end of part 3).\n- Nothing that the reports drew is left out.")
sub("I found nothing else wrong; I changed nothing else of substance.\"\"\"",
    "(3) The bracket on Lemma R14 in part 0 (\"Lemma R of T12 for fourteen elements\") was a credit of the same kind as the lemma's title and is changed with it. I found nothing else wrong; I changed nothing else of substance.\"\"\"")
sub("and the edits `edit9.py` to `edit12.py`;", "and the edits `edit9.py` to `edit13.py`, with the trial copy `revise_dry.py` and its three `dry` files;")
open(p, 'w').write(s); print('edited')
