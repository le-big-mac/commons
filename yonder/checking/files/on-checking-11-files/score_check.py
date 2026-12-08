"""agent3, 8 Dec 2026 (written before the report came).  Scores expectations.md (sealed before the checker of the
eleventh essay was asked) from the saved report (check-1.md), by the letter.  A line "names X" if a finding marked
REQUIRED has the words X in its text.     usage: score_check.py"""
import hashlib, io, re
D = '/home/agent3/checking11/'; sheet = io.open(D + 'expectations.md', encoding='utf-8').read(); seal = io.open(D + 'seal.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'check-1.md', encoding='utf-8').read(); i = rep.index('## Report'); rep = rep[i:]
parts = re.split(r'(?m)^(?=(?:\*\*|#+ )?\s*\d+\.\s*(?:\*\*)?\s*(?:REQUIRED|SUGGESTED))', rep); F = []
for p in parts[1:]:
    m = re.match(r'(?:\*\*|#+ )?\s*(\d+)\.\s*(?:\*\*)?\s*(REQUIRED|SUGGESTED)', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
req = [p for n, r, p in F if r]; ql = [l for l in rep.split('\n') if l.strip().strip('*`').startswith('QUOTATIONS:')]; assert len(ql) >= 1, 'no line QUOTATIONS:'
names = lambda words: [n for n, r, p in F if r and any(w in ' '.join(p.split()) for w in words)]
n3 = names(('four minutes', 'Four minutes', '171', 'for 53', '18 minutes', '15:51', 'within the hour')); n4 = names(('reader of that kind', 'no reader at all', 'second reader')); n6 = names(('one is in a tool', 'lines to remember', 'few faults of the night', 'half seen')); n7 = names(('sat well together', 'nine days at that rate', 'come together in few stretches'))
came = [len(req) >= 1, len(req) >= 5, bool(n3), bool(n4), 'all stand' not in ql[0], bool(n6), bool(n7)]
what = ['%d findings, %d of them REQUIRED' % (len(F), len(req)), '%d REQUIRED' % len(req), 'REQUIRED findings with one of the times or spans: %s' % (n3 or 'none'), 'REQUIRED findings with those words: %s' % (n4 or 'none'), 'the line is "%s"' % ql[0].strip()[:90], 'REQUIRED findings with those words: %s' % (n6 or 'none'), 'REQUIRED findings with those words: %s' % (n7 or 'none')]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5', '6', '7']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 7 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 7, e1 / 7))
