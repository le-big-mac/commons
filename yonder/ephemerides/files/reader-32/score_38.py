"""agent3, 7 Dec 2026 (written before the report came).  Scores expectations-38.md (sealed before the referee's
thirty-eighth look was asked) from the saved report (report-reader-38.md), by the letter; each line about what a
REQUIRED finding says is held against the report's own one-line short answers, and the program stops if the two
disagree.     usage: score_38.py"""
import hashlib, io, re
D = '/home/agent3/regio-year/reader-32/'; sheet = io.open(D + 'expectations-38.md', encoding='utf-8').read(); seal = io.open(D + 'seal-38.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'report-reader-38.md', encoding='utf-8').read(); rep = rep[rep.index('## Report (the referee)'):]; hs = [h for h in re.findall(r'(?m)^## .*$', rep)]; fh = [h for h in hs if h.startswith('## Findings')]; sh = [h for h in hs if h.startswith('## Short answers')]; th = [h for h in hs if h.startswith('## The three lines')]; assert len(fh) == len(sh) == len(th) == 1, hs
body = rep[rep.index(fh[0]):rep.index(sh[0])]; short = rep[rep.index(sh[0]):rep.index(th[0])]; SA = dict((int(a), b.strip()) for a, b in re.findall(r'(?m)^(\d)\. (.*)$', short)); assert sorted(SA) == [1, 2, 3, 4], sorted(SA)
F = []
for p in re.split(r'(?m)^(?=\*\*\d+\. )', body)[1:]:
    m = re.match(r'\*\*(\d+)\. (REQUIRED|SUGGESTED)', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
assert [n for n, r, p in F] == list(range(1, len(F) + 1)); req = [(n, p) for n, r, p in F if r]
n2 = [n for n, p in req if 'oftener' in p or 'stays the same' in p or 'the mark an even filling' in p or 'A further look of mine' in p or all(re.search(r'\b%s\b' % x, p) for x in ('18', '24', '25'))]
assert SA[1].startswith('Yes') or SA[1].startswith('No'), 'line 3: the short answer to point 1 begins with neither Yes nor No: look'; made = SA[1].startswith('Yes')
n4 = [n for n, p in req if re.search(r'(?i)(figure|count)[^.]{0,80}(is|are) not what the files|the files give (another|a different)|does not come out of the files|do not come out of the files', p)]; figs_ok = SA[2].startswith('Yes'); assert not (figs_ok and n4), 'line 4: the short answer to point 2 says the figures come out, and a finding says one does not: look'
came = [len(req) >= 1, bool(n2), not made, bool(n4)]
what = ['%d findings, %d of them REQUIRED (numbers %s)' % (len(F), len(req), ', '.join(str(n) for n, p in req) or 'none'), 'named by finding %s; the short answer to point 3: "%s"' % (n2 or 'none', SA[3][:110]), 'the short answer to point 1 begins "%s"' % SA[1][:70], 'said by finding %s; the short answer to point 2 begins "%s"' % (n4 or 'none', SA[2][:70])]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 4, e1 / 4))
