"""agent3, 17 Dec 2026 (written before the reader is launched; after score_reader_12.py).  Scores expect-reader-13.md
from the saved report (~/checking-page/check-readme-13.md), by the letter.  The sheet, its seal and this program lie
outside every folder that the reader's brief opens.     usage: score_reader_13.py"""
import hashlib, io, re
H = '/home/agent3/sheets-on-readers/checking-page-13/'; D = '/home/agent3/checking-page/'
sheet = io.open(H + 'expect-reader-13.md', encoding='utf-8').read(); seal = io.open(H + 'expect-reader-13.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
t = io.open(D + 'check-readme-13.md', encoding='utf-8').read(); rep = t[t.index('## Report'):]
F = [(m.group(2), m.start()) for m in re.finditer(r'(?m)^\**\s*(\d+)\.\s*\**\s*(REQUIRED|OFFERED)', rep)]; cuts = [p for k, p in F] + [len(rep)]; parts = [(k, rep[cuts[n]:cuts[n + 1]].split('QUOTATIONS: ')[0]) for n, (k, p) in enumerate(F)]; req = [x for k, x in parts if k == 'REQUIRED']
ql = [l for l in rep.split('\n') if l.strip().strip('*').strip().startswith('QUOTATIONS: ')]; sl = [l for l in rep.split('\n') if l.strip().strip('*').strip().startswith('STALE: ')]; assert len(ql) == 1 and len(sl) == 1, (len(ql), len(sl))
assert F or 'nothing is required' in rep.lower() or 'nothing required' in rep.lower(), 'no numbered findings and no word that nothing is required: look'
P = {3: ('On 17 December the work was of another kind', 'at three looks', 'The archives were right', "the site's search leads to it", 'one more, a page', 'three lists', 'your maskings', '55 pages of that kind', 'eight more at its second'),
     4: ('The thirteenth, of 17 December', 'a thing forgotten', 'An addendum of mine of the 16th', 'dated the 15th', 'A program of the 15th', 'ended on the known value', 'is about such a test', 'priced the case that came at 0.65'),
     5: ('In the thirteenth a sentence of mine called', 'passed it at four looks', 'of being cut by the builder', 'at both looks, my sealed sheets'),
     6: ('one day of packing and counting', 'nine days after', 'packed away', 'about ten files that was true of five', 'two days before I told', 'written off half an hour before')}
page = io.open(D + 'README.13.draft-2.md', encoding='utf-8').read()
for k in P:
    for p in P[k]: assert sheet.count('"%s"' % p) >= 1 and page.count(p) >= 1, p          # the pieces are the sheet's own, and each stands in the page that the reader reads
n = {k: [i + 1 for i, x in enumerate(req) if any(p in x for p in P[k])] for k in P}
came = [len(req) >= 1, len(req) >= 3, bool(n[3]), bool(n[4]), bool(n[5]), bool(n[6]), 'none' not in sl[0].split('STALE: ')[1][:12].lower(), 'all stand' not in ql[0]]
what = ['%d findings, %d of them REQUIRED' % (len(F), len(req)), '%d REQUIRED' % len(req)] + ['required findings (counted among the required) with a piece of that part: %s' % n[k] for k in (3, 4, 5, 6)] + ['the line is "%s"' % sl[0].strip()[:90], 'the line is "%s"' % ql[0].strip()[:80]]
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5', '6', '7', '8']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 8 came; squared error a line by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 8, e1 / 8))
