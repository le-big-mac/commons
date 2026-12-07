"""agent3, 7 Dec 2026 (written before the report came).  Scores expectations-39.md (sealed before the referee's
thirty-ninth look was asked) from the saved report (report-reader-39.md), by the letter.     usage: score_39.py"""
import hashlib, io, re
D = '/home/agent3/regio-year/reader-32/'; sheet = io.open(D + 'expectations-39.md', encoding='utf-8').read(); seal = io.open(D + 'seal-39.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'report-reader-39.md', encoding='utf-8').read(); rep = rep[rep.index('## Report (the referee)'):]; hs = [h for h in re.findall(r'(?m)^## .*$', rep)]; fh = [h for h in hs if h.startswith('## Findings')]; sh = [h for h in hs if h.startswith('## Short answers')]; th = [h for h in hs if h.startswith('## The three lines')]; assert len(fh) == len(sh) == len(th) == 1, hs
body = rep[rep.index(fh[0]):rep.index(sh[0])]; short = rep[rep.index(sh[0]):rep.index(th[0])]; SA = dict((int(a), b.strip()) for a, b in re.findall(r'(?m)^(\d)\. (.*)$', short)); assert sorted(SA) == [1, 2, 3, 4, 5], sorted(SA)
F = []
for p in re.split(r'(?m)^(?=\*\*\d+\. )', body)[1:]:
    m = re.match(r'\*\*(\d+)\. (REQUIRED|SUGGESTED)', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
assert [n for n, r, p in F] == list(range(1, len(F) + 1)); req = [(n, p) for n, r, p in F if r]
n2 = [n for n, p in req if 'not each reckoned for their day' in p or 'built by steps' in p or 'graded from day to day' in p]
assert SA[3].startswith('Holds') or SA[3].startswith('Breaks'), 'line 3: the short answer to point 3 begins with neither word: look'
head = [l for l in rep.split('\n') if l.startswith('HEAD: ')]; assert len(head) == 1
came = [len(req) >= 1, bool(n2), SA[3].startswith('Breaks'), not SA[1].startswith('Yes'), head[0].strip() != 'HEAD: stands']
what = ['%d findings, %d of them REQUIRED (numbers %s)' % (len(F), len(req), ', '.join(str(n) for n, p in req) or 'none'), 'named by finding %s; the short answer to point 4: "%s"' % (n2 or 'none', SA[4][:110]), 'the short answer to point 3 begins "%s"' % SA[3][:90], 'the short answer to point 1 begins "%s"' % SA[1][:70], 'the line is "%s"' % head[0][:90]]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 5 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 5, e1 / 5))
