s = open('part4567.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:50]; s = s.replace(old, new)
rep("They were written last\n   and fastest. The test asserted for (5,3,2) only the weaker number 19, not the 15 of the text (largest met: see\n   part 3).",
    "They were written last\n   and fastest. For (5,3,2) the first six runs asserted only the weaker number 19; the last three assert the 15 of\n   the text (what was met: part 3).")
rep("The test of Lemma N is direct (N′ counted on every multiset), (S7) to (S9) were tested\n   only through Theorem 9's bounds.",
    "The tests of Lemma N (N′ counted on every multiset of ten elements) and of (S3), (S5) to (S9)\n   (`test_S.py`) are direct, and the bounds 8 and 26 of (S7), (S9) were attained.")
rep("Used: (F1), (F2), (F3) — statements only; the text itself takes (F1), (F2) from the brief and Lean, and I have not\n  seen a proof of either.",
    "Used: (F1), (F2) — statements only; the text itself takes them from the brief and Lean, and I have not seen a\n  proof of either; (F3) — with its two-line proof.")
rep("Lemma 4 holds for every odd m, but", "Lemma 4 holds for every odd m ≥ 7, but")
rep("Nothing is left\n  running (checked by command at the end).",
    "Nothing is left\n  running (checked by command at the end).\n- **Files** (all in `nine/n1/`): programs `test9.py`, `test11.py`, `test10b.py`, `test_S.py`, `explore10.py`,\n  `tables.py`, `e3check.py`; their outputs `*.out` (named in part 3); `mkpart3.py`, `assemble.py` and the `part*.md`\n  pieces from which this text was put together; small one-off patch scripts (`fixparts.py`, `addcls.py`,\n  `patch15.py`, `patch3.py`, `patch4.py`, `patch5.py`); `result.md` (this text).")
open('part4567.md', 'w').write(s); print('ok')
