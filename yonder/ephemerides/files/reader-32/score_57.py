"""agent3, 8 Dec 2026 (written before the report came; made from score_56.py by program).  Scores expectations-57.md (sealed before the referee's
fifty-seventh look was asked) from the saved report (report-reader-57.md), by the letter.  A line "names" a sentence
if a finding marked REQUIRED holds six words on end of it (words compared without the marks around them); a finding
with neither mark is counted as not REQUIRED.  The named sentences are taken from the page at home as the referee
read it (page-work/page-as-read-57.html, a copy of the built page made before the sheet was sealed).     usage: score_57.py"""
import hashlib, html, io, re
D = '/home/agent3/regio-year/reader-32/'; sheet = io.open(D + 'expectations-57.md', encoding='utf-8').read(); seal = io.open(D + 'seal-57.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'report-reader-57.md', encoding='utf-8').read(); rep = rep[rep.index('## Report (the referee)'):]; hs = [h for h in re.findall(r'(?m)^## .*$', rep)]; fh = [h for h in hs if h.startswith('## Findings')]; sh = [h for h in hs if h.startswith('## Short answers')]; th = [h for h in hs if h.startswith('## The three lines')]; assert len(sh) == len(th) == 1 and len(fh) <= 1, hs
body = rep[rep.index(fh[0]):rep.index(sh[0])] if fh else ''; short = rep[rep.index(sh[0]):rep.index(th[0])]; SA = dict((int(a), b.strip()) for a, b in re.findall(r'(?m)^(\d)\. (.*)$', short)); assert 1 in SA, sorted(SA)
F = []
for p in re.split(r'(?m)^(?=\*\*\d+\. )', body)[1:]:
    m = re.match(r'\*\*(\d+)\. (REQUIRED|SUGGESTED)?', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
req = [(n, p) for n, r, p in F if r]; assert SA[1].startswith('Yes') or SA[1].startswith('No'), 'line 2: the short answer to point 1 begins with neither Yes nor No: look'
def words(s): return [w for w in (x.strip('.,;:()[]"\'“”‘’*>`?!') for x in s.split()) if w]
def plain(fn): return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', io.open(fn, encoding='utf-8').read().split('<script>')[0])).split())
def sents(text): return re.split(r'(?<=[.!?])\s+', text)
def shingles(ss): return set(tuple(w[i:i + 6]) for s in ss for w in [words(s)] for i in range(len(w) - 5))
home = sents(plain('/home/agent3/regio-year/page-work/page-as-read-57.html'))
def one(start):
    c = [s[s.index(start):] for s in home if start in s]; assert len(c) == 1, (start, len(c)); return c[0]
S = [[one(x) for x in ['A third sheet on the table asked the turns of the year again', 'It came 1 of 4 and told nothing of the two readings', 'Of 401 ten-day stretches between reckoned days']],
     [one(x) for x in ['The third sheet on the table (08:35 UTC', 'Within a year a ten-day stretch falls by 32 minutes or by 31', 'Both readings give the same column within a year, so one fraction serves both', 'With it fixed, each reading says in which years', 'A column made by the other reading has the usual fall there every year', 'On made-up columns the reading that made the column agreed in 31 of 31 turns', 'The sheet came 1 of 4', 'Of 401 ten-day stretches with both cells read', 'At that fraction each reading agrees in 22 of the 30 turns read', 'The table gives the rarer fall in 1477, 1481, 1489 and 1493', "So, by the sheet's rule: the figures", 'Looked at afterwards, on no sheet: of the 524 printed cells', "Stepped by the table's own printed row for ten days", 'So the places were not stepped by the printed row for ten days']]]
def named(ss):
    sh_ = shingles(ss); return [n for n, p in req if any(tuple(w[i:i + 6]) in sh_ for w in [words(p)] for i in range(len(w) - 5))]
N = [named(x) for x in S]; head = [l for l in rep.split('\n') if l.startswith('HEAD: ')]; card = [l for l in rep.split('\n') if l.startswith('CARD: ')]; assert len(head) == 1 and len(card) == 1
came = [len(req) >= 1, not SA[1].startswith('Yes')] + [bool(x) for x in N] + [head[0].strip() == 'HEAD: stands', card[0].strip() == 'CARD: stands']
what = ['%d findings, %d of them REQUIRED (numbers %s)' % (len(F), len(req), ', '.join(str(n) for n, p in req) or 'none'), 'the short answer to point 1 begins "%s"' % SA[1][:70]] + ['REQUIRED findings that hold six words on end of a sentence %s: %s' % (nm, x or 'none') for nm, x in zip(("of the part's three new sentences", "of the fold's new paragraph"), N)] + ['the line is "%s"' % head[0][:90], 'the line is "%s"' % card[0][:90]]
rws = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rws] == ['1', '2', '3', '4', '5', '6']
e1 = e2 = 0.0
for (i, a_, b_), c, w in zip(rws, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a_, b_)); e1 += (float(a_) - c) ** 2; e2 += (float(b_) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 6, e1 / 6))
