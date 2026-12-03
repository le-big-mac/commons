"""One-off edits after my own reading of result.md: two quotations without their trailing bold marks,
and wordings of text_e.src.md."""
p = "quote_e.py"; s = open(p, encoding="utf-8").read()
for old, new in [
    ('"read by no person.**")', '"read by no person.")'),
    ('cut("l2a_who", "L2a", "Written by one fresh instance on 3 December 2026; read by nobody.**")',
     'cut("l2a_who", "L2a", "Written by one fresh instance on 3 December 2026; read by nobody.")'),
]:
    assert s.count(old) == 1, (old, s.count(old)); s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
p = "text_e.src.md"; s = open(p, encoding="utf-8").read()
for old, new in [
    ('each has three first reports, a part each, none with a gap, and no second look yet.',
     'each has three first reports, a part each, none with a gap; by the brief both authors are revising.'),
    ('**(b) m ≤ 17.** The numbers are given, not proved, in any text named to me.',
     '**(b) m ≤ 17.** The numbers are given; no text named to me proves them.'),
    ('That those texts take no β(m) < 1/√m and no table number is their dates\' and T26\'s tracing\'s word, not mine.',
     'Whether those texts take a table number or a value of β I did not look up: for the eight lemma texts T26\'s tracing says that they do not, and for the limit texts T200 says that nobody traced it.'),
    ('Of R: part 1, the Facts, Statement 3 with its "Given", the head and four clauses of Statement 4.',
     'Of R: part 1, the Facts, Statement 3 with its "Given", the head of Statement 4 and its clauses (Cover), (Rows), (os), (Halves), (At twenty-four).'),
    ('Of T200: lines 1 to 116 (parts 0 to 3), Remark V and the list of what is missing in part 7;',
     'Of T200: lines 1 to 116 (parts 0 to 3), the first half of Remark V and the list of what is missing in part 7;'),
    ('| text a\'s line under its "Given"; formed again by each of its three referees\' own programs, by their reports |',
     '| text a\'s line under its "Given"; formed again by its referees\' own programs, by their reports ((P1), (P2) by l2aa and l2ac; (U0) to (U6) by l2ab and l2ac) |'),
]:
    assert s.count(old) == 1, (old[:50], s.count(old)); s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("RESULT patch3 done")
