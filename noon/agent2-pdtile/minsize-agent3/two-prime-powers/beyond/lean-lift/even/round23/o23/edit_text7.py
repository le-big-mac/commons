"""Role O23.  One-off edit: the short test of the column III (test_iii.py) is put into part 3 and into the sentence
that assemble.py writes on that column."""
s = open('assemble.py').read()
old = "so the bounds of that column are not tested.'"
assert s.count(old) == 1
s = s.replace(old, "so these runs do not test the bounds of that column; `test_iii.py` does (above, under \"The column III of the rows\").'")
open('assemble.py', 'w').write(s)
s = open('text/p3.md').read()
old = '**Candidates built by hand**'
assert s.count(old) == 1
s = s.replace(old, '**The column III of the rows** (`test_iii.py SEED SECONDS`, written after the runs above had shown that III(B) was empty in every multiset of theirs: moduli 9, 45, 63; the first split has the sizes of a row with all classes of at least two elements, and each class is split modulo 9 into three subclasses of one parity, or left in one class modulo 9, so that III(B) is not empty; it asserts the three columns and the row):\n\n@@FILE:test-iii-31.out@@\n\n' + old)
old = '| yes, in the rows that the generators reached (the line "multisets by 3-split" above says which, and how often) |'
assert s.count(old) == 1
s = s.replace(old, '| yes, in the rows that the generators reached (the line "multisets by 3-split" above says which, and how often); the column III with signings only in `test_iii.py` |')
open('text/p3.md', 'w').write(s)
