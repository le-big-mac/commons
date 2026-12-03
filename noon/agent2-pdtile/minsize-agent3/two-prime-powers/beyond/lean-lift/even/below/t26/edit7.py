# edit7.py : the comparison with R's rule functions goes into the text and into the assembler (run once)
p = 'text26.src.md'
s = open(p, encoding='utf-8').read()
reps = [
 ('and every one of the @@NROWS@@ rows of the sizes 25 to 38 is formed by two functions written apart, which agree. @@NRES@@ lines "RESULT" in the outputs of `table26.py`, `more26.py` and `ucalc26.py`, none of them "FAILS".',
  'every one of the @@NROWS@@ rows of the sizes 25 to 38 is formed by two functions written apart, which agree; and, row by row, my numbers are what R\'s own rule functions give when they are handed my numbers (948 rows of the odd sizes 5 to 37, 724 rows of the even sizes 26 to 38, no difference). @@NRES@@ lines "RESULT" in the outputs of `table26.py`, `more26.py`, `ucalc26.py` and `cmpr26.py`, none of them "FAILS".'),
 ('*Not exercised from outside:* the single rows of kinds (O3) with three classes of at least three and (O4): no text that I was given prints them row by row; they enter these comparisons only by not being the largest. I checked two by hand ((9,9,7) and (11,8,6) of 25, part 8).',
  '*Not exercised by this test:* the single rows of kinds (O3) with three classes of at least three and (O4): no text that I was given prints them row by row; they enter these comparisons only by not being the largest. Test 7 and two rows by hand ((9,9,7) and (11,8,6) of 25, part 8) stand for them.'),
 ('\n*Tables as files:*',
  '7. **Row by row against R\'s own rule functions** (`cmpr26.py`, `cmpr26.out`; added after the table was formed). R\'s folder has its rules as two modules of functions that take the numbers as arguments (`rules_r.py`, `rules4_r.py`). I imported them from R\'s folder (nothing is written there) and handed them my numbers b, NP, NU, os: for the odd sizes 5 to 37 the row\'s number and the number of (O6) without Remark O7 are equal in 948 of 948 rows; for the even sizes 26 to 38 the three terms E, II, III (with (R6″) and rule D) are equal in 724 of 724 rows. My functions A and B were written before I opened R\'s modules (their files are stamped @@T_A@@ and @@T_B@@ and were not changed afterwards; I opened R\'s modules after the first table was formed). *What it does and does not test:* that my reading of Statements 2 and 4 into formulas is R\'s author\'s reading, for every row; not the statements, and not Remark O7 in the rule for os (R\'s function has none; test 2 has R\'s numbers with it for 3 to 23, and the referee\'s at 25).\n\n*Tables as files:*'),
 ('of its folder two outputs (`oddrows_r.out`, a search in `need_r.out`), no program.',
  'of its folder two outputs (`oddrows_r.out`, a search in `need_r.out`) and, after my table was formed, its two modules `rules_r.py` and `rules4_r.py`, whole, which test 7 runs; no other program.'),
 ('1. **A reading of a rule shared by my two functions.** Tests 1 to 3 pin the even rules at twenty-four in every column and the odd rules in the rows that are largest. Not pinned from outside: single rows of (O3) with three classes of at least three, of (O4), and of (O6) in those rows. By hand',
  '1. **A reading of a rule shared by my two functions.** Tests 1 to 3 pin the even rules at twenty-four in every column and the odd rules in the rows that are largest; test 7 shows that every row is what R\'s author\'s own functions give. What is left is a reading that R\'s author and I share against R\'s statements (the single rows of (O3) with three classes of at least three and of (O4) are printed in no text that I was given), and Remark O7 in the rule for os, which only tests 2 and 3 pin. By hand'),
 ('- *Process:* I listed',
  '- *Process:* test 7 imports two modules from R\'s folder; I read both whole before running them; they define functions and four lists of numbers and write nothing. I listed'),
 ('`more26.py` (the plan, evenness, other standings), `given26.py`,',
  '`more26.py` (the plan, evenness, other standings), `cmpr26.py` (against R\'s rule functions), `given26.py`,'),
 ('outputs `table26.out`, `more26.out`, `ucalc26.out`, `given26.out`,', 'outputs `table26.out`, `more26.out`, `ucalc26.out`, `cmpr26.out`, `given26.out`,'),
 ('(`edit1.py` to `edit6.py`)', '(`edit1.py` to `edit7.py`)'),
]
for a, b in reps:
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s)

p = 'assemble26.py'
s = open(p, encoding='utf-8').read()
old = "for f in ('table26.out', 'more26.out', 'ucalc26.out'):\n    for line in"
new = "for f in ('table26.out', 'more26.out', 'ucalc26.out', 'cmpr26.out'):\n    for line in"
assert s.count(old) == 1
s = s.replace(old, new)
old = "for f in ('table26.out', 'more26.out', 'ucalc26.out', 'given26.out'):\n    corpus += "
new = "for f in ('table26.out', 'more26.out', 'ucalc26.out', 'given26.out', 'cmpr26.out'):\n    corpus += "
assert s.count(old) == 1
s = s.replace(old, new)
old = "G['T_NOW'] = "
new = ("for k, f in (('T_A', 'rowsa26.py'), ('T_B', 'rowsb26.py')):\n"
       "    G[k] = datetime.datetime.fromtimestamp(os.path.getmtime(os.path.join(HERE, f)), datetime.timezone.utc).strftime('%H:%M UTC')\n"
       "assert 'mine larger: 0' in text(os.path.join(HERE, 'cmpr26.out')) and 'different: 0' in text(os.path.join(HERE, 'cmpr26.out'))\n"
       "G['T_NOW'] = ")
assert s.count(old) == 1
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('edited')
