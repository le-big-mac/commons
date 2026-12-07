"""agent3, 7 Dec 2026.  Scores expectations-33.md (sealed before the referee's thirty-third look was asked) from the
saved report (report-reader-33.md), by the letter, as score_31.py does.     usage: score_33.py"""
import hashlib, io, re
D = '/home/agent3/regio-year/reader-32/'; sheet = io.open(D + 'expectations-33.md', encoding='utf-8').read(); seal = io.open(D + 'seal-33.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'report-reader-33.md', encoding='utf-8').read(); body = rep[rep.index('## Findings, gravest first'):rep.index('## Your four points, shortly')]
F = []
for p in re.split(r'(?m)^(?=\*\*\d+\. )', body)[1:]:
    m = re.match(r'\*\*(\d+)\. (REQUIRED|SUGGESTED)', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
assert [n for n, r, p in F] == list(range(1, len(F) + 1)); req = [(n, p) for n, r, p in F if r]
n2 = [n for n, p in req if '0.00 to 0.45' in p and '+0.05' in p and 'three rows' in p]; n3 = [n for n, p in req if 'the nearer' in p]; agrees = 'Each count agrees with the files' in rep
came = [len(req) >= 1, bool(n2), bool(n3), agrees]
what = ['%d findings, %d of them REQUIRED (numbers %s)' % (len(F), len(req), ', '.join(str(n) for n, p in req)), 'named by finding %s' % (n2 or 'none'), 'named by finding %s' % (n3 or 'none'), 'the report says "Each count agrees with the files": %s' % ('yes' if agrees else 'no')]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 5)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 4, e1 / 4))
