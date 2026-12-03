def rep(fn, old, new, count=1):
    s = open(fn).read()
    assert s.count(old) == count, (fn, old[:60], s.count(old))
    open(fn, 'w').write(s.replace(old, new))
rep('part5-8.md', 'which still gives (S1) at every even m from 28 to 200 and fails at 26 only (referee sac', 'which still gives (S1) at every even m from 28 to 200 and does not give it at 26 (referee sac')
rep('part0-head.md', "Remark A8 was in no referee's part (referee sac read its numbers in my output and did not form them again).", "Remark A8 was in no referee's part (by their reports referee sac read its numbers in my output and did not form them again, and referee saa checked its ten elements of Z_25 by hand).")
rep('part11-last.md', '`fixlast.py` and `fixlast2.py` (the edits to the parts)', '`fixlast.py` to `fixlast3.py` and `fixq.py` (the edits to the parts and to the list of quotations)')
