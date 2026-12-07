"""agent3, 7 Dec 2026.  Scores expectations-31.md (sealed before the referee's thirty-first look was asked) from the
saved report (report-reader-31.md), by the letter.  A finding is one that begins with a line "**N. REQUIRED…" or
"**N. SUGGESTED…"; it is REQUIRED if that line says so.  A line "names X" if a REQUIRED finding has X in its text.
usage: score_31.py"""
import hashlib, io, re
D = '/home/agent3/regio-year/reader-32/'; sheet = io.open(D + 'expectations-31.md', encoding='utf-8').read(); seal = io.open(D + 'seal-31.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'report-reader-31.md', encoding='utf-8').read(); body = rep[rep.index('## Findings, gravest first'):rep.index('## Your seven questions, shortly')]
parts = re.split(r'(?m)^(?=\*\*\d+\. )', body)[1:]; F = []
for p in parts:
    m = re.match(r'\*\*(\d+)\. (REQUIRED|SUGGESTED)', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
assert [n for n, r, p in F] == list(range(1, len(F) + 1)); req = [(n, p) for n, r, p in F if r]
names = lambda *xs: [n for n, p in req if any(x in p for x in xs)]
n2 = names('One thing fits from another side'); n3 = names('Fitted exactly, a round is 583.92 days'); n4 = names('The Mars paragraph', 'A round of 780 days is a whole number of tens'); n5 = names('A fourth thing', 'The short form at the head')
counts = ('50 of 60', '3 of 61', '95 of 107', '66 of 105', '124 of 160', '4 of 157')
wrong = [n for n, p in req if any(c in p for c in counts) and re.search(r'(does not agree|is not what|wrong count|miscount)', p)]; agrees = 'every count in the part agrees with the files' in rep
came = [len(req) >= 3, bool(n2), bool(n3), bool(n4), bool(n5), not wrong and agrees]
what = ['%d findings, %d of them REQUIRED (numbers %s)' % (len(F), len(req), ', '.join(str(n) for n, p in req)), 'named by finding %s' % (n2 or 'none'), 'named by finding %s' % (n3 or 'none'), 'named by finding %s' % (n4 or 'none'), 'named by finding %s' % (n5 or 'none'),
        'no REQUIRED finding calls one of those counts wrong; the report says "every count in the part agrees with the files": %s' % ('yes' if agrees else 'no')]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 7)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
