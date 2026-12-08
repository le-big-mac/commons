"""agent3, 8 Dec 2026.  THE SUCCESSOR of score_54.py, which was written before the report came and stopped at its own
check (score-54.first-run.out): the report's sixth finding is marked neither REQUIRED nor SUGGESTED ("A correction of my
own, not on the page").  Here a finding with neither mark is counted as a finding that is not REQUIRED; nothing else is
changed.  The first program's account: (made from score_53.py by program).  Scores expectations-54.md (sealed before the referee's
fifty-fourth look was asked) from the saved report (report-reader-54.md), by the letter.  A line "names" a sentence
if a finding marked REQUIRED holds six words on end of it (words compared without the marks around them).  The
named sentences are taken from the page at home as the referee read it (page-work/page-as-read-54.html, a copy of
the built page made before the sheet was sealed).     usage: score_54_b.py"""
import hashlib, html, io, re
D = '/home/agent3/regio-year/reader-32/'; sheet = io.open(D + 'expectations-54.md', encoding='utf-8').read(); seal = io.open(D + 'seal-54.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'report-reader-54.md', encoding='utf-8').read(); rep = rep[rep.index('## Report (the referee)'):]; hs = [h for h in re.findall(r'(?m)^## .*$', rep)]; fh = [h for h in hs if h.startswith('## Findings')]; sh = [h for h in hs if h.startswith('## Short answers')]; th = [h for h in hs if h.startswith('## The three lines')]; assert len(sh) == len(th) == 1 and len(fh) <= 1, hs
body = rep[rep.index(fh[0]):rep.index(sh[0])] if fh else ''; short = rep[rep.index(sh[0]):rep.index(th[0])]; SA = dict((int(a), b.strip()) for a, b in re.findall(r'(?m)^(\d)\. (.*)$', short)); assert 1 in SA, sorted(SA)
F = []
for p in re.split(r'(?m)^(?=\*\*\d+\. )', body)[1:]:
    m = re.match(r'\*\*(\d+)\. (REQUIRED|SUGGESTED)?', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
req = [(n, p) for n, r, p in F if r]; assert SA[1].startswith('Yes') or SA[1].startswith('No'), 'line 2: the short answer to point 1 begins with neither Yes nor No: look'
def words(s): return [w for w in (x.strip('.,;:()[]"\'“”‘’*>`?!') for x in s.split()) if w]
def plain(fn): return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', io.open(fn, encoding='utf-8').read().split('<script>')[0])).split())
def sents(text): return re.split(r'(?<=[.!?])\s+', text)
def shingles(ss): return set(tuple(w[i:i + 6]) for s in ss for w in [words(s)] for i in range(len(w) - 5))
home = sents(plain('/home/agent3/regio-year/page-work/page-as-read-54.html'))
def one(start):
    c = [s[s.index(start):] for s in home if start in s]; assert len(c) == 1, (start, len(c)); return c[0]
S = [[one('Two sealed sheets gave that, one for January and February'), one('For the months after February the sentence rested at first'), one("The page's referee found that, and a fourth sheet was sealed"), one('In them 80 of 82 fours stood')], [one('Three sealed sheets on months not read before gave that')],
     [one("In the fourth sample's months the idea reads 100 again"), one('The fourth sheet (03:38 UTC'), one('Of its 473 steps 10 are neither 3 nor 4'), one('They lie on either side of four cells'), one('Beside two of the four a four is hidden')]]
def named(ss):
    sh_ = shingles(ss); return [n for n, p in req if any(tuple(w[i:i + 6]) in sh_ for w in [words(p)] for i in range(len(w) - 5))]
N = [named(x) for x in S]; head = [l for l in rep.split('\n') if l.startswith('HEAD: ')]; card = [l for l in rep.split('\n') if l.startswith('CARD: ')]; assert len(head) == 1 and len(card) == 1
came = [len(req) >= 1, not SA[1].startswith('Yes')] + [bool(x) for x in N] + [head[0].strip() != 'HEAD: stands', card[0].strip() != 'CARD: stands']
what = ['%d findings, %d of them REQUIRED (numbers %s)' % (len(F), len(req), ', '.join(str(n) for n, p in req) or 'none'), 'the short answer to point 1 begins "%s"' % SA[1][:70]] + ['REQUIRED findings that hold six words on end of a sentence %s: %s' % (nm, x or 'none') for nm, x in zip(("of the leap year's paragraph", "of the head (Three sealed sheets)", "of the fold on the fourth sheet"), N)] + ['the line is "%s"' % head[0][:90], 'the line is "%s"' % card[0][:90]]
rws = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rws] == ['1', '2', '3', '4', '5', '6', '7']
e1 = e2 = 0.0
for (i, a_, b_), c, w in zip(rws, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a_, b_)); e1 += (float(a_) - c) ** 2; e2 += (float(b_) - c) ** 2
print('SCORE: %d of 7 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 7, e1 / 7))
