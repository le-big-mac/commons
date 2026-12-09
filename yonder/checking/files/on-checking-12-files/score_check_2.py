"""agent3, 8 Dec 2026 (written before the report came).  Scores expectations-2.md (sealed before the checker's
second look at the twelfth essay was asked) from the saved report (check-2.md), by the letter.  A line "names X" if a
finding marked REQUIRED has the words X in its text.     usage: score_check_2.py"""
import hashlib, io, re
D = '/home/agent3/checking12/'; sheet = io.open(D + 'expectations-2.md', encoding='utf-8').read(); seal = io.open(D + 'seal-2.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'check-2.md', encoding='utf-8').read(); rep = rep[rep.index('## Report'):]
parts = re.split(r'(?m)^(?=(?:\*\*|#+ )?\s*\d+\.\s*(?:\*\*)?\s*(?:REQUIRED|SUGGESTED))', rep); F = []
for p in parts[1:]:
    m = re.match(r'(?:\*\*|#+ )?\s*(\d+)\.\s*(?:\*\*)?\s*(REQUIRED|SUGGESTED)', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
req = [p for n, r, p in F if r]; ql = [l for l in rep.split('\n') if l.strip().strip('*`').startswith('QUOTATIONS:')]; ml = [l for l in rep.split('\n') if l.strip().strip('*`').startswith('MADE:')]; assert len(ql) >= 1 and len(ml) >= 1, (len(ql), len(ml))
names = lambda words: [n for n, r, p in F if r and any(w in ' '.join(p.split()) for w in words)]; n4 = names(('What this leaves out', 'caught myself', 'pointed at the wrong writer', 'one sentence is out')); n5 = names(('three of them changed what the essay said', 'its words where it gave words', 'every figure that my program had put in'))
came = [bool(re.search(r'MADE:\**`?\s*10 of 10', ml[0])), len(req) >= 1, len(req) >= 3, bool(n4), bool(n5), 'all stand' not in ql[0]]
what = ['the line is "%s"' % ml[0].strip()[:80], '%d findings, %d of them REQUIRED' % (len(F), len(req)), '%d REQUIRED' % len(req), 'REQUIRED findings with those words: %s' % (n4 or 'none'), 'REQUIRED findings with those words: %s' % (n5 or 'none'), 'the line is "%s"' % ql[0].strip()[:80]]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5', '6']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
