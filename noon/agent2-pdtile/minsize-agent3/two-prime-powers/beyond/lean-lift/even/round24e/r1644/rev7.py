"""one-off: the account of the second looks in the heads of Statements 13 to 16 and in part 0 holds to the facts that
the coordinator's message gives of them (no other verdict lines of the reports); mk_result.py's list of quotations follows"""
def sub(path, pairs):
    s = open(path, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:70], s.count(old))
    for old, new in pairs: s = s.replace(old, new)
    open(path, 'w', encoding='utf-8').write(s)
sub('result.src.1.md', [
 ('(Second looks: read as new by referee r1644a: "Lemma W7 holds with change 1."; by referee r1644b, whose argument it is, which is not an independent reading: "Lemma W7 (Statement 13): needs one line"; that line, the same step in both reports, is made below.)',
  '(Second looks: read as written by referee r1644a, for whom it is the other referee\'s argument, an independent reading: "One added statement has a gap that one line closes (Lemma W7\'s 128 for the first list)."; and by referee r1644b, whose argument it is, which is not an independent reading; of the line that was missing, referee r1644b: "No number changes, and Theorem R1644⁺ is not touched by it." The line is made below.)'),
 ('by referee r1644b, whose argument it is, which is not an independent reading: "Theorem R1644⁺ (Statement 14): is what I argued; the proof holds as written.")',
  'by referee r1644b, whose argument it is, which is not an independent reading: "The revised text stands: all six of my changes are made, Theorem R1644⁺ and Lemma S⁺ hold as written, and referee r1644a\'s points hold as written out.")'),
 ('(Second looks: read as new by referee r1644a: "Lemma S⁺ holds as written."; by referee r1644b, whose argument it is, which is not an independent reading: "Lemma S⁺ (Statement 15): holds as written.")',
  '(Second looks: read as written by referee r1644a, for whom it is the other referee\'s argument, an independent reading; and by referee r1644b, whose argument it is, which is not an independent reading: "… Theorem R1644⁺ and Lemma S⁺ hold as written …".)'),
 ('(Second looks: read as new by referee r1644b, an independent reading: "referee r1644a\'s points hold as written out"; by referee r1644a, whose points they are, which is not an independent reading: "Holds, each part is what I offered and is said as what it is. Two small changes (4 and 5 below) and one caution on the second footing."; the two changes and the caution are made below.)',
  '(Second looks: read as written by referee r1644b, an independent reading: "… referee r1644a\'s points hold as written out."; and by referee r1644a, whose points they are, which is not an independent reading. Referee r1644a\'s changes 4 and 5 of its second report and its caution on the second footing are made below.)'),
 ('Their second reports are `../report-referee-r1644a-2.md` and `../report-referee-r1644b-2.md`; each says in its section 5 what that look did not read. Their required changes',
  'Their second reports are `../report-referee-r1644a-2.md` and `../report-referee-r1644b-2.md`. Their required changes'),
])
sub('mk_result.py', [
 ("'No number of any statement differs from my recomputation, and no assertion of mine failed.', 'Lemma W7 holds with change 1.', 'Lemma S⁺ holds as written.',\n          'Holds, each part is what I offered and is said as what it is. Two small changes (4 and 5 below) and one caution on the second footing.', '… and, both of them,",
  "'No number of any statement differs from my recomputation, and no assertion of mine failed.', '… and, both of them,"),
 ("'Lemma W7 (Statement 13): needs one line', 'Theorem R1644⁺ (Statement 14): is what I argued; the proof holds as written.', 'Lemma S⁺ (Statement 15): holds as written.',\n          'For the five lists", "'For the five lists"),
])
print('ok')
