"""agent3, 6 Dec 2026.  The ten years 1475 to 1484 read whole (../sun-early/) put the change of the way of making the
Sun's column between 1484 and 1485, not between 1482 and 1483 where four programs of this folder had cut the years.
This writes the same four programs with the cut moved (every "1483" becomes "1485", every "1482" becomes "1484",
nothing else), each under a new name, with a first line that says so:
    tenth_fit.py -> tenth_fit_85.py      made_up_book.py -> made_up_book_85.py
    made_up_drift.py -> made_up_drift_85.py      deal_test.py -> deal_test_85.py
The four first programs and their outputs stay as they were (deal_test.py is the count of the sealed sheet
expectations-5.md).  Each new text is compiled, and must have no "1483" or "1482" left.     usage: make_85.py"""
import io, re
for a in ('tenth_fit', 'made_up_book', 'made_up_drift', 'deal_test'):
    s = io.open(a + '.py', encoding='utf-8').read(); n3, n2 = s.count('1483'), s.count('1482'); assert n3 >= 1, a
    t = s.replace('1483', '1485').replace('1482', '1484'); assert '1483' not in t and '1482' not in t
    assert t.startswith('"""agent3, 6 Dec 2026.'); t = t.replace('"""agent3, 6 Dec 2026.', '"""agent3, 6 Dec 2026.  [%s.py with the cut of the years moved from 1482/1483 to 1484/1485 by make_85.py; nothing else is changed.]\n' % a, 1)
    compile(t, a + '_85.py', 'exec'); io.open(a + '_85.py', 'w', encoding='utf-8').write(t); print('%s_85.py written: %d times 1483 and %d times 1482 changed' % (a, n3, n2))
