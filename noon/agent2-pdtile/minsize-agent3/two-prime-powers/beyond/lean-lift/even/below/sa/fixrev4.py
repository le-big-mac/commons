def rep(fn, old, new, count=1):
    s = open(fn).read()
    assert s.count(old) == count, (fn, old[:60], s.count(old))
    open(fn, 'w').write(s.replace(old, new))
f = 'part5-8.md'
rep(f, "Each item below but the second was followed by a referee who found no gap: 1, 4 and 5 by referee sab, 3 by referee saa, 7 by referee sac with a program of its own; item 2 was followed in its structure by referee sab and stands, in its words, \"as given, not as tested\".",
       "Items 1, 4 and 5 were followed by referee sab, item 3 by referee saa, item 7 by referee sac with a program of its own, and by their reports none found a gap; item 2 was followed in its structure by referee sab and stands, in its words, \"as given, not as tested\"; items 6 and 8 are as they were.")
rep(f, ' (for every fully live d). Lemma B there: "P(bad at d) ≤ 2^(−(N−2))·c_⌈m/N⌉", N = k + p − 1. Its Theorem 4', ' (for every fully live d; cut from the text by program, as is Lemma B\'s formula above). Its Theorem 4')
rep(f, 'nor the folder `lead-test`.', 'nor the folder `lead-test`. In the revision I read the three reports whole, and Steps 1 to 3 of the proof of Lemma C2 in `kconst/two/result.md`.')
rep(f, '`fixrev.py` and `fixrev2.py` (the edits to the parts of this text)', '`fixrev.py` to `fixrev4.py` (the edits to the parts of this text)')
rep(f, 'for every even m from 26 to 200, by the run in `first/`).', 'for every even m from 26 to 200, by the run in `first/` and, with the tail from 38, by `sanum2.py`).')
