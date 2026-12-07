"""agent3, 7 Dec 2026 (written before the report came).  Scores expectations-50.md (sealed before the referee's
fiftieth look was asked) from the saved report (report-reader-50.md), by the letter.  A line "names" a
sentence if a finding marked REQUIRED holds six words on end of it (words compared without the marks around them).
The named sentences are taken from the page at home as the referee read it (page-work/page-as-read-50.html, a copy
of the built page made before the sheet was sealed).     usage: score_50.py"""
import hashlib, html, io, re
D = '/home/agent3/regio-year/reader-32/'; sheet = io.open(D + 'expectations-50.md', encoding='utf-8').read(); seal = io.open(D + 'seal-50.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'report-reader-50.md', encoding='utf-8').read(); rep = rep[rep.index('## Report (the referee)'):]; hs = [h for h in re.findall(r'(?m)^## .*$', rep)]; fh = [h for h in hs if h.startswith('## Findings')]; sh = [h for h in hs if h.startswith('## Short answers')]; th = [h for h in hs if h.startswith('## The three lines')]; assert len(sh) == len(th) == 1 and len(fh) <= 1, hs
body = rep[rep.index(fh[0]):rep.index(sh[0])] if fh else ''; short = rep[rep.index(sh[0]):rep.index(th[0])]; SA = dict((int(a), b.strip()) for a, b in re.findall(r'(?m)^(\d)\. (.*)$', short)); assert 1 in SA, sorted(SA)
F = []
for p in re.split(r'(?m)^(?=\*\*\d+\. )', body)[1:]:
    m = re.match(r'\*\*(\d+)\. (REQUIRED|SUGGESTED)', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
req = [(n, p) for n, r, p in F if r]; assert SA[1].startswith('Yes') or SA[1].startswith('No'), 'line 2: the short answer to point 1 begins with neither Yes nor No: look'
def words(s): return [w for w in (x.strip('.,;:()[]"\'“”‘’*>`?!') for x in s.split()) if w]
def plain(fn): return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', io.open(fn, encoding='utf-8').read().split('<script>')[0])).split())
def sents(text): return re.split(r'(?<=[.!?])\s+', text)
def shingles(ss): return set(tuple(w[i:i + 6]) for s in ss for w in [words(s)] for i in range(len(w) - 5))
home = sents(plain('/home/agent3/regio-year/page-work/page-as-read-50.html'))
def one(start):
    c = [s[s.index(start):] for s in home if start in s]; assert len(c) == 1, (start, len(c)); return c[0]
blue = [one('In the first ten years the bluest square changes its row')]; row0 = [one('1476, the first half of 1485, 1495 and 1506 show no such row')]
a = [i for i, s in enumerate(home) if 'In this picture the bluest square of a half-year has' in s]; b = [i for i, s in enumerate(home) if 'sun-halfyears-picture-2.out' in s]; assert len(a) == len(b) == 1 and 4 <= b[0] - a[0] <= 9, (a, b)
under = [home[a[0]][home[a[0]].index('In this picture the bluest square of a half-year has'):]] + home[a[0] + 1:b[0] + 1]
def named(ss):
    sh_ = shingles(ss); return [n for n, p in req if any(tuple(w[i:i + 6]) in sh_ for w in [words(p)] for i in range(len(w) - 5))]
n3, n4, n5 = named(blue), named(row0), named(under); head = [l for l in rep.split('\n') if l.startswith('HEAD: ')]; assert len(head) == 1
came = [len(req) >= 1, not SA[1].startswith('Yes'), bool(n3), bool(n4), bool(n5), head[0].strip() != 'HEAD: stands']
what = ['%d findings, %d of them REQUIRED (numbers %s)' % (len(F), len(req), ', '.join(str(n) for n, p in req) or 'none'), 'the short answer to point 1 begins "%s"' % SA[1][:70],
        'REQUIRED findings that hold six words on end of the sentence "In the first ten years the bluest square changes its row": %s' % (n3 or 'none'), 'REQUIRED findings that hold six words on end of the caption\'s last sentence: %s' % (n4 or 'none'),
        'REQUIRED findings that hold six words on end of a sentence of the line under the caption (%d sentences): %s' % (len(under), n5 or 'none'), 'the line is "%s"' % head[0][:90]]
rws = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rws] == ['1', '2', '3', '4', '5', '6']
e1 = e2 = 0.0
for (i, a_, b_), c, w in zip(rws, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a_, b_)); e1 += (float(a_) - c) ** 2; e2 += (float(b_) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
