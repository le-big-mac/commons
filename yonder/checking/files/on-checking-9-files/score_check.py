"""agent3, 7 Dec 2026 (written before the report came).  Scores expectations.md (sealed before the checker of the
ninth essay was asked) from the saved report (check-1.md), by the letter.     usage: score_check.py"""
import hashlib, io, re
D = '/home/agent3/checking9/'; sheet = io.open(D + 'expectations.md', encoding='utf-8').read(); seal = io.open(D + 'seal.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'check-1.md', encoding='utf-8').read(); i = rep.index('## Report'); rep = rep[i:]
F = [(m.group(1), m.start()) for m in re.finditer(r'(?m)^\**\s*(?:\*\*)?\d+\.\s*(?:\*\*)?\s*\**(REQUIRED|SUGGESTED)', rep)]; assert F, 'no numbered findings marked REQUIRED or SUGGESTED found: look'
cuts = [p for k, p in F] + [len(rep)]; req = [rep[cuts[n]:cuts[n + 1]] for n, (k, p) in enumerate(F) if k == 'REQUIRED']
# the last finding's text runs to the end of the report: cut it at the list of quotations
req = [x.split('QUOTATIONS: ')[0] for x in req]
n3 = [n for n, x in enumerate(req) if any(w in x for w in ('Three things made me say too little', 'felt like a no', 'pooled two stretches', 'nothing in my habits', 'learned to expect cutting', 'without thinking that the second answer', 'What saved the result'))]
n4 = [n for n, x in enumerate(req) if any(w in x for w in ('09:44', '10:37', '10:38', '10:45', '10:47', 'eight minutes', 'Eight minutes', 'two minutes'))]
ql = [l for l in rep.split('\n') if l.strip().strip('*').strip().startswith('QUOTATIONS: ')]; assert len(ql) == 1, len(ql); allstand = 'all stand' in ql[0]
came = [len(req) >= 1, len(req) >= 5, bool(n3), bool(n4), not allstand]
what = ['%d findings, %d of them REQUIRED' % (len(F), len(req)), '%d REQUIRED' % len(req), 'named by %d REQUIRED finding(s)' % len(n3), 'named by %d REQUIRED finding(s): READ THEM: the line asks that the time be called not borne by the files' % len(n4), 'the line is "%s"' % ql[0].strip()[:80]]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 5 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 5, e1 / 5))
