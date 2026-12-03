# edit3.py -- last corrections of the source text after reading result.md in place.
p = 'text200.src.md'
s = open(p, encoding='utf-8').read()
E = [
("in the place of the twelve lemma numbers of T24's \"Given\" at these sizes; (I°) does not (30, 32, 34 fail).",
 "in the place of the numbers NP(10), …, NP(24) and NU(5), …, NU(23) of T24's \"Given\"; (I°) with its own row does not (30, 32, 34 fail)."),
("NU(1), …, NU(23): the list that begins \"NU(r) = 0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278 for r = 1, 3, …, 23\" and names its twelve sources there",
 "NU(1), …, NU(23): the list that begins (bold marks left out) \"NU(r) = 0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278 for r = 1, 3, …, 23\" and names its sources there"),
("my first file is stamped 23:43 UTC on 2026-12-02 (`inputs200.py`);",
 "my first file is stamped @@STAMP0@@ (`inputs200.py`);"),
("(n) *sa's table as returned.* The plan closes \"@@QPLAN2@@\": its column NP",
 "(n) *sa's table as returned.* In the plan's words its table closes \"@@QPLAN2@@\": its column NP"),
("So the plan's X(40) is a number given b(18), …, b(24), and the plan's X(100) rests on a number NP\\*(36) that sa's final text does not give; neither is a number of (I\\*).",
 "So the plan's X(40) is a number given b(18), …, b(24) at their values, and the plan's X(100) rests on NP\\*(36) = 117524274, the number of sa's text as returned, where sa's final Theorem B (a) has the smaller 115552024. Neither is false as a bound under what the plan's table is given (a larger NP(36) is still a bound); neither is a number of (I\\*), and the tail should take neither."),
("the largest row is (r − 2, 1, 1), where the (O3) number is the smaller one, so b(r)",
 "the largest row is (r − 2, 1, 1), where the (O3) number and the (R5) number are the same, so b(r)"),
("are comparison numbers (tests 1);", "are comparison numbers (test 1);"),
("by R, rule D made no number smaller at any row of at most 24 elements, so the earlier tables never had it as the least term;",
 "by R, rule D makes no number smaller in any row of three classes of one parity with at most 24 elements in all, so the earlier tables never had it as the least term;"),
("**Theorem T200 (I°) (with NP°(m) of sa",
 "*With os(3), …, os(13) formed by (O6) and Remark O7 as well (0, 2, 18, 74, 268, 954), so that no os is given at all, no X(m), no b(r) and no os(r) for r ≥ 19 changes, in (I\\*) and in (I°)* (`osrule200.out`, both functions; it is T26's sentence for its seven sizes, found again up to 200).\n\n**Theorem T200 (I°) (with NP°(m) of sa"),
("`more200.py`, `extra200.py`, `facts200.py`, `asm200.py`, the repairs `fix1.py` to `fix5.py` and the corrections of the source text `edit1.py`, `edit2.py`;",
 "`more200.py`, `extra200.py`, `osrule200.py`, `facts200.py`, `asm200.py`, the repairs and additions `fix1.py` to `fix6.py` and the corrections of the source text `edit1.py` to `edit3.py`;"),
("A first line of test 2 printed the largest row at 24 by (R6) alone under a label that suggested otherwise (`fix1.py`).",
 "A first line of test 2 printed the largest row at 24 by (R6) alone under a label that suggested otherwise (`fix1.py`). `fix2.py`, `fix3.py`, `fix4.py` and `fix6.py` add options to the recursion for the comparison with the plan and for the remarks; after the last of them both tables of the theorem were formed again, with the same four sha256."),
]
for old, new in E:
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
p = 'asm200.py'
a = open(p).read()
old = "for k, fn in (('STAMPA', 'rowsa200.py'), ('STAMPB', 'rowsb200.py')):\n"
new = "for k, fn in (('STAMPA', 'rowsa200.py'), ('STAMPB', 'rowsb200.py'), ('STAMP0', 'inputs200.py')):\n"
assert a.count(old) == 1
a = a.replace(old, new)
old = "q = 'two referees, fresh instances, each briefed"
new = ("assert g.replace('**', '').count('NU(r) = 0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278 for r = 1, 3, …, 23') == 1\n"
       "q = 'two referees, fresh instances, each briefed")
assert a.count(old) == 1
a = a.replace(old, new)
old = "    'facts200.out': ["
new = ("    'osrule200.out': ['[0, 2, 18, 74, 268, 954, 3538, 13072]', 'X(m) changes at 0 even sizes of 18 to 200, b(r) at 0 odd sizes of 19 to 199, os(r) at 0'],\n"
       "    'facts200.out': [")
assert a.count(old) == 1
a = a.replace(old, new)
open(p, 'w').write(a)
print('done')
