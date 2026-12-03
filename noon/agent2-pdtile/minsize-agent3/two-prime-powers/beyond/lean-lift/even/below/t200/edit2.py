# edit2.py -- the source text after the comparison with the rule functions of R's author (test 6).
p = 'text200.src.md'
s = open(p, encoding='utf-8').read()
E = [
("each twice, by two functions written apart (asserted equal); the comparison X(m)²·m < 4^m is made in integers.",
 "each twice, by two functions written apart (asserted equal); after my runs every one of these rows was found equal to what the rule functions of R's author give for the same numbers (test 6); the comparison X(m)²·m < 4^m is made in integers."),
("*What this does not test:* a reading of a rule that both functions share; both are mine. Tests 1, 2 and 5 stand against that: T26's rows up to 38, T24's table, and the plan's largest rows up to 200.",
 "*What this does not test:* a reading of a rule that both functions share; both are mine. Tests 1, 2, 5 and 6 stand against that: T26's rows up to 38, T24's table, the plan's largest rows up to 200, and the functions of R's author for every row."),
("*What no test reaches:* the statements taken; and for sizes above 38 no program but mine has formed single rows (the plan's table has the largest row of each size only).",
 "6. **Every row against the rule functions of R's author** (`cmpr200.py`, `cmpr200-star.out`, `cmpr200-circ.out`; after all tables were formed). R's folder has its rules as two modules of functions that take the numbers as arguments (`rules_r.py`, `rules4_r.py`; T26's test 7 used them up to 38). I imported them from R's folder (nothing is written there) and handed them the numbers b, NP, NU, os of my finished tables: in both statements the three terms E, \"II other\", III (with (R6″) and rule D) are equal in 117801 of 117801 rows of the even sizes 18 to 200, and the row's number and the number of (O6) without Remark O7 in 116035 of 116035 rows of the odd sizes 19 to 199. My functions A and B are stamped @@STAMPA@@ and @@STAMPB@@ and were not changed afterwards; I opened R's modules after the tables, the comparison with the plan and the first assembly of this text. *What it does and does not test:* that my reading of Statements 2 and 4 into formulas is R's author's reading, for every row of every size; not the statements; not Remark O7 in the rule for os (R's function has none; it changes no X(m), part 6); not the cover (R's functions decide the case by their own tests, and agree).\n\n*What no test reaches:* the statements taken. Three programs have now formed the rows or the largest rows above 38 (mine twice, R's functions row by row, the plan's for the largest rows), all from R's statements."),
("Not read: the proofs of Statements 2 and 4, its tests, its programs.",
 "Not read: the proofs of Statements 2 and 4, its tests, its programs but the two modules of rule functions `rules_r.py` and `rules4_r.py`, which I read and imported after my own runs (test 6)."),
("2. **Rows above 38 elements.** No other program has formed single rows there. Both of my functions are my reading of R; a rule misread in both would pass test 4. The plan's program agrees with mine on the largest row and on X at every size up to 200 when given the same inputs, which covers every misreading that changes a largest row, and no other. A referee should form some sizes above 38 again, first the rows that carry the table: (m − 20, 10, 10), (m − 12, 6, 6), (18,18,10) of 46, (14,14,12) of 40 in (I°), (m − 4, 2, 2) from 170 in (I°).",
 "2. **Rows above 38 elements.** Both of my functions are my reading of R; they agree with the functions of R's author in every row (test 6) and with the plan's program on every largest row when given the same inputs (test 5). All of these read the same statements of R: a clause of Statement 4 or 2 that is wrong for large classes would pass every test here. A referee should hold the rows that carry the table against R's proofs: (m − 20, 10, 10), (m − 12, 6, 6), (18,18,10) of 46, (14,14,12) of 40 in (I°), (m − 4, 2, 2) from 170 in (I°)."),
("no row above 38 compared with another program's row; ",
 "no row above 38 formed by a program that was written without R's statements; "),
("`cmp200.py`, `cmprows200.py`, `more200.py`,",
 "`cmp200.py`, `cmprows200.py`, `cmpr200.py`, `more200.py`,"),
("and the repairs `fix1.py` to `fix5.py`;",
 "the repairs `fix1.py` to `fix5.py` and the corrections of the source text `edit1.py`, `edit2.py`;"),
("the programs are mine and written without opening T26's.",
 "the programs are mine and written without opening T26's, the plan's or R's (R's two modules of rule functions were opened after my tables were formed, for test 6)."),
]
for old, new in E:
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
p = 'asm200.py'
a = open(p).read()
old = "R['DATE'] = "
new = ("import os, datetime\nfor k, fn in (('STAMPA', 'rowsa200.py'), ('STAMPB', 'rowsb200.py')):\n"
       "    R[k] = datetime.datetime.fromtimestamp(os.path.getmtime(fn), datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')\n"
       "R['DATE'] = ")
assert a.count(old) == 1
a = a.replace(old, new)
old = "    'facts200.out': ["
new = ("    'cmpr200-star.out': ['117801 of 117801', '116035 of 116035'],\n    'cmpr200-circ.out': ['117801 of 117801', '116035 of 116035'],\n"
       "    'facts200.out': [")
assert a.count(old) == 1
a = a.replace(old, new)
open(p, 'w').write(a)
print('done')
