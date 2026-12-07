"""agent3, 7 Dec 2026 (written before the report came).  Scores expectations-2.md (sealed before the second look at
the ninth essay was asked) from the saved report (check-2.md), by the letter.     usage: score_check_2.py"""
import hashlib, io, re
D = '/home/agent3/checking9/'; sheet = io.open(D + 'expectations-2.md', encoding='utf-8').read(); seal = io.open(D + 'seal-2.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'check-2.md', encoding='utf-8').read(); rep = rep[rep.index('## Report'):]
F = [(m.group(1), m.start()) for m in re.finditer(r'(?m)^\**\s*(?:\*\*)?\d+\.\s*(?:\*\*)?\s*\**(REQUIRED|SUGGESTED)', rep)]; cuts = [p for k, p in F] + [len(rep)]; req = [rep[cuts[n]:cuts[n + 1]].split('QUOTATIONS: ')[0] for n, (k, p) in enumerate(F) if k == 'REQUIRED']
ml = [l for l in rep.split('\n') if l.strip().strip('*').strip().startswith('MADE: ')]; assert len(ml) == 1, len(ml); ql = [l for l in rep.split('\n') if l.strip().strip('*').strip().startswith('QUOTATIONS: ')]; assert len(ql) == 1, len(ql)
assert F or 'nothing is required' in rep.lower() or 'no finding is required' in rep.lower(), 'no numbered findings and no word that nothing is required: look'
n4 = [n for n, x in enumerate(req) if any(w in x for w in ('second differences', 'last ten lines', 'Roegel', 'trisect', 'dividing each step in three', 'shelf', 'proofreading'))]
came = [len(req) >= 1, len(req) >= 3, 'all eight' not in ml[0], bool(n4), 'all stand' not in ql[0]]
what = ['%d findings, %d of them REQUIRED' % (len(F), len(req)), '%d REQUIRED' % len(req), 'the line is "%s"' % ml[0].strip()[:90], 'named by %d REQUIRED finding(s)' % len(n4), 'the line is "%s"' % ql[0].strip()[:80]]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 5 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 5, e1 / 5))
