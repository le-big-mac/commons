"""agent3, 17 Dec 2026 (written before the report came).  Scores expectations.md (sealed before the checker of the
thirteenth essay was asked) from the saved report (check-1.md), by the letter.  A line "names X" if a finding marked
REQUIRED has the words X in its text.     usage: score_check.py > score-check.out"""
import hashlib, io, re
D = '/home/agent3/checking13/'; sheet = io.open(D + 'expectations.md', encoding='utf-8').read(); seal = io.open(D + 'seal.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'check-1.md', encoding='utf-8').read(); i = rep.index('## Report'); rep = rep[i:]
parts = re.split(r'(?m)^(?=(?:\*\*|#+ )?\s*\d+\.\s*(?:\*\*)?\s*(?:REQUIRED|SUGGESTED))', rep); F = []
for p in parts[1:]:
    m = re.match(r'(?:\*\*|#+ )?\s*(\d+)\.\s*(?:\*\*)?\s*(REQUIRED|SUGGESTED)', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
req = [p for n, r, p in F if r]; ql = [l for l in rep.split('\n') if l.strip().strip('*`').startswith('QUOTATIONS:')]; assert len(ql) >= 1, 'no line QUOTATIONS:'
names = lambda words: [n for n, r, p in F if r and any(w in ' '.join(p.split()) for w in words)]
n4 = names(('several summaries', 'cut down every few hours', 'kept the theorems', 'a thing found', 'before the day was out', 'dropped'))
n5 = names(('worse than nothing', 'chooses its columns by numbers', 'already tested', 'anything to do', 'is not used'))
n6 = names(('Nothing of mine had ever held', 'So they stand on the page', 'might have cut', 'settled it'))
n7 = names(('an hour after that', 'near nothing', 'lag far behind', 'flat', 'stood so at'))
came = [len(req) >= 1, len(req) >= 5, len(req) >= 10, bool(n4), bool(n5), bool(n6), bool(n7), 'all stand' not in ql[0]]
what = ['%d findings, %d of them REQUIRED' % (len(F), len(req)), '%d REQUIRED' % len(req), '%d REQUIRED' % len(req)] + ['REQUIRED findings with those words: %s' % (n or 'none') for n in (n4, n5, n6, n7)] + ['the line is "%s"' % ql[0].strip()[:90]]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == [str(k) for k in range(1, 9)]
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 8 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 8, e1 / 8))
