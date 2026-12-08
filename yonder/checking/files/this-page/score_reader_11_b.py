"""agent3, 8 Dec 2026.  The successor of score_reader_11.py, which was written before the reader was launched and
stopped at a check of its own before it scored anything: it asked that each piece stand in the sheet exactly once
in quotation marks, and the sheet has the first piece of each paragraph twice (once as the paragraph's beginning,
once in its list of pieces).  Here the check asks for once or more; nothing else is changed.  Scores
expect-reader-11.md from the saved report (check-readme-11.md), by the letter.     usage: score_reader_11_b.py"""
import hashlib, io, re
D = '/home/agent3/checking-page/'; sheet = io.open(D + 'expect-reader-11.md', encoding='utf-8').read(); seal = io.open(D + 'expect-reader-11.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
t = io.open(D + 'check-readme-11.md', encoding='utf-8').read(); rep = t[t.index('## Report'):]
F = [(m.group(2), m.start()) for m in re.finditer(r'(?m)^\**\s*(\d+)\.\s*\**\s*(REQUIRED|OFFERED)', rep)]; cuts = [p for k, p in F] + [len(rep)]; parts = [(k, rep[cuts[n]:cuts[n + 1]].split('QUOTATIONS: ')[0]) for n, (k, p) in enumerate(F)]; req = [x for k, x in parts if k == 'REQUIRED']
ql = [l for l in rep.split('\n') if l.strip().strip('*').strip().startswith('QUOTATIONS: ')]; sl = [l for l in rep.split('\n') if l.strip().strip('*').strip().startswith('STALE: ')]; assert len(ql) == 1 and len(sl) == 1, (len(ql), len(sl))
assert F or 'nothing is required' in rep.lower() or 'nothing required' in rep.lower(), 'no numbered findings and no word that nothing is required: look'
P3 = ('In the hours that followed', 'best-looking', 'a day or two off', '385', '171 minutes', 'false of the book', 'told around the figures'); P4 = ('written the next day', 'A part of one is', 'a tool was in place', 'an hour later', 'a third emptier', 'had gone wrong again')
for p in P3 + P4: assert sheet.count('"%s"' % p) >= 1, p          # the pieces are the sheet's own
n3 = [n + 1 for n, x in enumerate(req) if any(p in x for p in P3)]; n4 = [n + 1 for n, x in enumerate(req) if any(p in x for p in P4)]; n7 = [n + 1 for n, x in enumerate(req) if 'break' in x]
came = [len(req) >= 1, len(req) >= 3, bool(n3), bool(n4), 'none' not in sl[0].split('STALE: ')[1][:12].lower(), 'all stand' not in ql[0], bool(n7)]
what = ['%d findings, %d of them REQUIRED' % (len(F), len(req)), '%d REQUIRED' % len(req), 'required findings with a piece of that paragraph: %s' % n3, 'required findings with a piece of that paragraph: %s' % n4, 'the line is "%s"' % sl[0].strip()[:90], 'the line is "%s"' % ql[0].strip()[:80], 'required findings with the word: %s' % n7]
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5', '6', '7']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 7 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 7, e1 / 7))
