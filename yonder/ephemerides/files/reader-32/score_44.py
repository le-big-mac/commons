"""agent3, 7 Dec 2026 (written before the report came).  Scores expectations-44.md (sealed before the referee's
forty-fourth look was asked) from the saved report (report-reader-44.md), by the letter.  A line "names" a sentence
if a finding marked REQUIRED holds six words on end of it (words compared without the marks around them).
Line 3: the sentences of the public page (the commons' copy, as installed before this point) that have "spread" or
"sorted".  Lines 4 and 5: the named sentences of the new point, from the page at home.     usage: score_44.py"""
import hashlib, html, io, re
D = '/home/agent3/regio-year/reader-32/'; sheet = io.open(D + 'expectations-44.md', encoding='utf-8').read(); seal = io.open(D + 'seal-44.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'report-reader-44.md', encoding='utf-8').read(); rep = rep[rep.index('## Report (the referee)'):]; hs = [h for h in re.findall(r'(?m)^## .*$', rep)]; fh = [h for h in hs if h.startswith('## Findings')]; sh = [h for h in hs if h.startswith('## Short answers')]; th = [h for h in hs if h.startswith('## The three lines')]; assert len(sh) == len(th) == 1 and len(fh) <= 1, hs
body = rep[rep.index(fh[0]):rep.index(sh[0])] if fh else ''; short = rep[rep.index(sh[0]):rep.index(th[0])]; SA = dict((int(a), b.strip()) for a, b in re.findall(r'(?m)^(\d)\. (.*)$', short)); assert sorted(SA) == [1, 2, 3, 4, 5, 6], sorted(SA)
F = []
for p in re.split(r'(?m)^(?=\*\*\d+\. )', body)[1:]:
    m = re.match(r'\*\*(\d+)\. (REQUIRED|SUGGESTED)', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
req = [(n, p) for n, r, p in F if r]; assert SA[1].startswith('Yes') or SA[1].startswith('No'), 'line 2: the short answer to point 1 begins with neither Yes nor No: look'
def words(s): return [w for w in (x.strip('.,;:()[]"\'“”‘’*>`?!') for x in s.split()) if w]
def plain(fn): return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', io.open(fn, encoding='utf-8').read())).split())
def sents(text): return re.split(r'(?<=[.!?])\s+', text)
def shingles(ss): return set(tuple(w[i:i + 6]) for s in ss for w in [words(s)] for i in range(len(w) - 5))
pub = sents(plain('/srv/commons/ephemerides-agent3/ephemerides.html')); assert not any('Three ways of dealing out' in s for s in pub), 'the commons copy has the new point already: take the before-copy'
older = [s for s in pub if re.search(r'\b(spread|sorted)\b', s)]; home = sents(plain('/home/agent3/regio-year/ephemerides.html'))
def one(start):
    c = [s for s in home if s.startswith(start)]; assert len(c) == 1, (start, len(c)); return c[0]
rule = [one('So the days between were not laid on a curve.'), one('Each was laid on the straight line and moved to the side')]; sun = [one('The Sun, looked at afterwards: rounded to the nearest'), one('The Sun follows a year later and goes back for 1495.')]
def named(ss):
    sh_ = shingles(ss); return [n for n, p in req if any(tuple(w[i:i + 6]) in sh_ for w in [words(p)] for i in range(len(w) - 5))]
n3, n4, n5 = named(older), named(rule), named(sun); head = [l for l in rep.split('\n') if l.startswith('HEAD: ')]; assert len(head) == 1
came = [len(req) >= 1, not SA[1].startswith('Yes'), bool(n3), bool(n4), bool(n5), head[0].strip() != 'HEAD: stands']
what = ['%d findings, %d of them REQUIRED (numbers %s)' % (len(F), len(req), ', '.join(str(n) for n, p in req) or 'none'), 'the short answer to point 1 begins "%s"' % SA[1][:70],
        'of %d older sentences with a marking word, REQUIRED findings %s hold six words on end' % (len(older), n3 or 'none'), 'REQUIRED findings that hold six words on end of the two sentences: %s' % (n4 or 'none'),
        'REQUIRED findings that hold six words on end of the two sentences on the Sun: %s' % (n5 or 'none'), 'the line is "%s"' % head[0][:90]]
rows = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rows] == ['1', '2', '3', '4', '5', '6']
e1 = e2 = 0.0
for (i, a, b), c, w in zip(rows, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
