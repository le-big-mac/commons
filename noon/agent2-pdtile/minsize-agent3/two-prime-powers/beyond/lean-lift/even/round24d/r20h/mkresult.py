"""R20h: result.md from result.src.md: the tables of tab20h.py and tabjoin.py, the test summaries of summ.py and
summ2.py and, since the reports, the files of the added parts are put in the places of their marks; every mark must
occur once at its turn and none may be left.  (Changed after the reports: the marks PART0, ADD*, TABXPRIME, TABJOIN,
TESTS2; the copy as returned is mkresult.as-returned.py.)
usage: mkresult.py"""
s = open('result.src.md').read()
MARKS = [('PART0', 'part0.md'), ('ADDSTATEMENTS', 'add-statements.md'), ('ADDPROOFS', 'add-proofs.md'), ('ADDTESTS', 'add-tests.md'), ('LEADSQUOTE', 'leads-quote.md'), ('LEADS', 'leads-lines.md'), ('ADDPART8', 'add-part8.md'),
         ('TABQ', 'tab-q.md'), ('TABLISTS', 'tab-lists.md'), ('TABNEEDS', 'tab-needs.md'), ('TABROWS', 'tab-rows.md'), ('TABXPRIME', 'tab-xprime.md'), ('TABJOIN', 'tab-join.md'),
         ('TESTCLAUSES', 'tests-clauses.md'), ('TESTFAM', 'tests-fam.md'), ('TESTCOVER', 'tests-cover.md'), ('TESTREC', 'tests-rec.md'), ('TESTMISC', 'tests-misc.md'), ('TESTS2', 'tests2.md')]
for k, f in MARKS:
    mark = '@@' + k + '@@'
    assert s.count(mark) == 1, k
    s = s.replace(mark, open(f).read().rstrip('\n'))
assert '@@' not in s
assert 'MISSING' not in s and 'NOT FINISHED' not in s
open('result.md', 'w').write(s)
print('result.md: %d characters, %d lines' % (len(s), s.count('\n') + 1))
