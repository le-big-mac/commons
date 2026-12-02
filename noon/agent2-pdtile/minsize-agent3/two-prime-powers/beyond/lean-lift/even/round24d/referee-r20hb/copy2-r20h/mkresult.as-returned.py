"""R20h: result.md from result.src.md: the tables of tab20h.py and the test summaries of summ.py are put in the
places of their marks; every mark must occur once and none may be left.
usage: mkresult.py"""
import re
s = open('result.src.md').read()
MARKS = {'TABQ': 'tab-q.md', 'TABLISTS': 'tab-lists.md', 'TABNEEDS': 'tab-needs.md', 'TABROWS': 'tab-rows.md', 'TESTCLAUSES': 'tests-clauses.md',
         'TESTFAM': 'tests-fam.md', 'TESTCOVER': 'tests-cover.md', 'TESTREC': 'tests-rec.md', 'TESTMISC': 'tests-misc.md'}
for k, f in MARKS.items():
    mark = '@@' + k + '@@'
    assert s.count(mark) == 1, k
    s = s.replace(mark, open(f).read().rstrip('\n'))
assert '@@' not in s
assert 'MISSING' not in s and 'NOT FINISHED' not in s
open('result.md', 'w').write(s)
print('result.md: %d characters, %d lines' % (len(s), s.count('\n') + 1))
