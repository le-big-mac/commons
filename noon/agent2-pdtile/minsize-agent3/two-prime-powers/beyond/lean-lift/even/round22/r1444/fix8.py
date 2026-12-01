def rep(fn, old, new):
    s = open(fn).read(); assert s.count(old) == 1, (fn, old[:40], s.count(old)); open(fn, 'w').write(s.replace(old, new))
rep('part45.md', "The like for sixteen elements is T16's Remark N16′, by R1244's account (T16 not opened).",
    "In R1244 the place of this lemma is taken by T16's Remark N16′ (sixteen elements: |N′| ≤ 96 if N_5 = ∅), which is another statement (sharper numbers in one case of T16's proof; I read its head only).")
rep('part7.md', "T16 (its Remark N16′ is the like of Lemma W7 for sixteen elements, by R1244's account);", "T16 beyond the head of its Remark N16′ (which stands in R1244 where Lemma W7 stands here);")
rep('part7.md', "`fix2.py` to `fix7.py`", "`fix2.py` to `fix8.py`")
print('text patched (fix8)')
