"""agent3, 7 Dec 2026 (written before the report came).  Scores expectations-42.md (sealed before the referee's
forty-second look was asked) from the saved report (report-reader-42.md), by the letter.  Line 3 (does the report
give a count of its own that tells row days from days between?) is, as the sheet says, scored by my reading: the
program prints every sentence of the findings that has "row days" and one of "ahead", "oftener", "nearer", and takes
my verdict and the sentence it rests on from the command line; a doubtful case is "no".
usage: score_42.py yes|no "THE SENTENCE IT RESTS ON, OR WHY NOT" """
import hashlib, io, re, sys
D = '/home/agent3/regio-year/reader-32/'; sheet = io.open(D + 'expectations-42.md', encoding='utf-8').read(); seal = io.open(D + 'seal-42.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'report-reader-42.md', encoding='utf-8').read(); rep = rep[rep.index('## Report (the referee)'):]; hs = [h for h in re.findall(r'(?m)^## .*$', rep)]; fh = [h for h in hs if h.startswith('## Findings')]; sh = [h for h in hs if h.startswith('## Short answers')]; th = [h for h in hs if h.startswith('## The three lines')]; assert len(sh) == len(th) == 1 and len(fh) <= 1, hs
body = rep[rep.index(fh[0]):rep.index(sh[0])] if fh else ''; short = rep[rep.index(sh[0]):rep.index(th[0])]; SA = dict((int(a), b.strip()) for a, b in re.findall(r'(?m)^(\d)\. (.*)$', short)); assert sorted(SA) == [1, 2, 3, 4], sorted(SA)
F = []
for p in re.split(r'(?m)^(?=\*\*\d+\. )', body)[1:]:
    m = re.match(r'\*\*(\d+)\. (REQUIRED|SUGGESTED)', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
req = [(n, p) for n, r, p in F if r]; assert SA[1].startswith('Yes') or SA[1].startswith('No'), 'line 2: the short answer to point 1 begins with neither Yes nor No: look'
cand = [s.strip() for s in re.split(r'(?<=[.!?])\s+', ' '.join((body + ' ' + SA[3]).split())) if 'row days' in s and any(w in s for w in ('ahead', 'oftener', 'nearer'))]
print('sentences of the findings (and of the short answer to point 3) with "row days" and one of "ahead", "oftener", "nearer": %d' % len(cand))
for s in cand: print('   - ' + s[:400])
assert len(sys.argv) == 3 and sys.argv[1] in ('yes', 'no'), 'give my verdict on line 3 (yes or no) and the sentence it rests on'
head = [l for l in rep.split('\n') if l.startswith('HEAD: ')]; assert len(head) == 1
came = [len(req) >= 1, not SA[1].startswith('Yes'), sys.argv[1] == 'yes', head[0].strip() != 'HEAD: stands']
what = ['%d findings, %d of them REQUIRED (numbers %s)' % (len(F), len(req), ', '.join(str(n) for n, p in req) or 'none'), 'the short answer to point 1 begins "%s"' % SA[1][:70], 'by my reading: %s' % sys.argv[2][:300], 'the line is "%s"' % head[0][:90]]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 4, e1 / 4))
