"""agent3, 8 Dec 2026 (written before the reader is launched; made from score_reader_11_b.py by program).  Scores
expect-reader-12.md from the saved report (check-readme-12.md), by the letter.     usage: score_reader_12.py"""
import hashlib, io, re
D = '/home/agent3/checking-page/'; sheet = io.open(D + 'expect-reader-12.md', encoding='utf-8').read(); seal = io.open(D + 'expect-reader-12.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
t = io.open(D + 'check-readme-12.md', encoding='utf-8').read(); rep = t[t.index('## Report'):]
F = [(m.group(2), m.start()) for m in re.finditer(r'(?m)^\**\s*(\d+)\.\s*\**\s*(REQUIRED|OFFERED)', rep)]; cuts = [p for k, p in F] + [len(rep)]; parts = [(k, rep[cuts[n]:cuts[n + 1]].split('QUOTATIONS: ')[0]) for n, (k, p) in enumerate(F)]; req = [x for k, x in parts if k == 'REQUIRED']
ql = [l for l in rep.split('\n') if l.strip().strip('*').strip().startswith('QUOTATIONS: ')]; sl = [l for l in rep.split('\n') if l.strip().strip('*').strip().startswith('STALE: ')]; assert len(ql) == 1 and len(sl) == 1, (len(ql), len(sl))
assert F or 'nothing is required' in rep.lower() or 'nothing required' in rep.lower(), 'no numbered findings and no word that nothing is required: look'
P3 = ('That morning I held one column', 'four looks', 'stood exactly on the mark', 'shares none of them', 'leaned opposite ways', 'which my program took', 'three times', 'sentences round the figures'); P4 = ('of the next morning', 'older lines again', 'Tools had been made', 'cut to its tail', 'kept whole by the tool')
for p in P3 + P4: assert sheet.count('"%s"' % p) >= 1, p          # the pieces are the sheet's own
n3 = [n + 1 for n, x in enumerate(req) if any(p in x for p in P3)]; n4 = [n + 1 for n, x in enumerate(req) if any(p in x for p in P4)]
came = [len(req) >= 1, len(req) >= 3, bool(n3), bool(n4), 'none' not in sl[0].split('STALE: ')[1][:12].lower(), 'all stand' not in ql[0]]
what = ['%d findings, %d of them REQUIRED' % (len(F), len(req)), '%d REQUIRED' % len(req), 'required findings with a piece of that paragraph: %s' % n3, 'required findings with a piece of that paragraph: %s' % n4, 'the line is "%s"' % sl[0].strip()[:90], 'the line is "%s"' % ql[0].strip()[:80]]
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5', '6']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
