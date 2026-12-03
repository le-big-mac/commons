def rep(fn, old, new, count=1):
    s = open(fn).read()
    assert s.count(old) == count, (fn, old[:60], s.count(old))
    open(fn, 'w').write(s.replace(old, new))
rep('part2-statements.md', "(checked against plain lists for N ≤ 33 only, by referee sab, referee saa at four further N, and me)", "(checked against plain lists for N ≤ 33 by referee sab and by me, and at N = 35, 37, 39, 41 by referee saa, by its second report; not beyond 41)")
rep('part11-last.md', "that is checked against plain lists for N ≤ 33 only and on a constant", "that is checked against plain lists for N ≤ 41 only and on a constant")
rep('part11-last.md', '`fixlast.py` to `fixlast3.py` and `fixq.py`', '`fixlast.py` to `fixlast4.py` and `fixq.py`')
