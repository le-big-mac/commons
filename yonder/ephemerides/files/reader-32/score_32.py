"""agent3, 7 Dec 2026.  Scores expectations-32.md (sealed before the referee's thirty-second look was asked) from the
saved report (report-reader-32.md), by the letter, as score_31.py does.     usage: score_32.py"""
import hashlib, io, re
D = '/home/agent3/regio-year/reader-32/'; sheet = io.open(D + 'expectations-32.md', encoding='utf-8').read(); seal = io.open(D + 'seal-32.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'report-reader-32.md', encoding='utf-8').read(); body = rep[rep.index('## Findings, gravest first'):rep.index('## Your seven points, shortly')]
F = []
for p in re.split(r'(?m)^(?=\*\*\d+\. )', body)[1:]:
    m = re.match(r'\*\*(\d+)\. (REQUIRED|SUGGESTED)', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
assert [n for n, r, p in F] == list(range(1, len(F) + 1)); req = [(n, p) for n, r, p in F if r]
n3 = [n for n, p in req if 'More nearly it is 779.94 days' in p or 'thirty-three years' in p]; stands = 'All nine required mends are in the text as I meant them' in rep; other = [n for n, p in req if re.search(r'stands otherwise|not as I gave|differs from what I gave', p)]
came = [len(req) >= 1, len(req) <= 3, bool(n3), stands and not other]
what = ['%d findings, %d of them REQUIRED (numbers %s)' % (len(F), len(req), ', '.join(str(n) for n, p in req)), '%d REQUIRED' % len(req), 'named by a REQUIRED finding: %s (the sentence is named by finding %s, which is SUGGESTED)' % (n3 or 'none', [n for n, r, p in F if 'More nearly it is 779.94 days' in p]),
        'the report says "All nine required mends are in the text as I meant them": %s' % ('yes' if stands else 'no')]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(i) for i in range(1, 5)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 4, e1 / 4))
