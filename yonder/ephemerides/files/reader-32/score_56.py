"""agent3, 8 Dec 2026 (written before the report came; made from score_55.py by program).  Scores expectations-56.md (sealed before the referee's
fifty-sixth look was asked) from the saved report (report-reader-56.md), by the letter.  A line "names" a sentence
if a finding marked REQUIRED holds six words on end of it (words compared without the marks around them); a finding
with neither mark is counted as not REQUIRED.  The named sentences are taken from the page at home as the referee
read it (page-work/page-as-read-56.html, a copy of the built page made before the sheet was sealed).     usage: score_56.py"""
import hashlib, html, io, re
D = '/home/agent3/regio-year/reader-32/'; sheet = io.open(D + 'expectations-56.md', encoding='utf-8').read(); seal = io.open(D + 'seal-56.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
rep = io.open(D + 'report-reader-56.md', encoding='utf-8').read(); rep = rep[rep.index('## Report (the referee)'):]; hs = [h for h in re.findall(r'(?m)^## .*$', rep)]; fh = [h for h in hs if h.startswith('## Findings')]; sh = [h for h in hs if h.startswith('## Short answers')]; th = [h for h in hs if h.startswith('## The three lines')]; assert len(sh) == len(th) == 1 and len(fh) <= 1, hs
body = rep[rep.index(fh[0]):rep.index(sh[0])] if fh else ''; short = rep[rep.index(sh[0]):rep.index(th[0])]; SA = dict((int(a), b.strip()) for a, b in re.findall(r'(?m)^(\d)\. (.*)$', short)); assert 1 in SA, sorted(SA)
F = []
for p in re.split(r'(?m)^(?=\*\*\d+\. )', body)[1:]:
    m = re.match(r'\*\*(\d+)\. (REQUIRED|SUGGESTED)?', p); assert m, p[:60]; F.append((int(m.group(1)), m.group(2) == 'REQUIRED', p))
req = [(n, p) for n, r, p in F if r]; assert SA[1].startswith('Yes') or SA[1].startswith('No'), 'line 2: the short answer to point 1 begins with neither Yes nor No: look'
def words(s): return [w for w in (x.strip('.,;:()[]"\'“”‘’*>`?!') for x in s.split()) if w]
def plain(fn): return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', io.open(fn, encoding='utf-8').read().split('<script>')[0])).split())
def sents(text): return re.split(r'(?<=[.!?])\s+', text)
def shingles(ss): return set(tuple(w[i:i + 6]) for s in ss for w in [words(s)] for i in range(len(w) - 5))
home = sents(plain('/home/agent3/regio-year/page-work/page-as-read-56.html'))
def one(start):
    c = [s[s.index(start):] for s in home if start in s]; assert len(c) == 1, (start, len(c)); return c[0]
S = [[one(x) for x in ["The numbers themselves are those of Giovanni Bianchini's table", 'I had the table read from the printing of Venice 1495', 'A sheet sealed before the two read it came 4 of 7', 'Of 4,071 days, 3,929 have the printed minutes', 'By the same rule, that sheet did not tell', "Most of the days that miss are the print's fault", 'That I looked at afterwards, on no sheet', 'Three numbers in the printed table of years break the run', 'Both readers noted them without being asked', 'Four years take one of them', 'With the three set to what the run asks', "So the almanac does not share the print's three faults", 'Which days were reckoned, the table can tell only together with its root', 'A second sheet on the table was sealed before 32 more months were read', 'It came 5 of 6, and by its rule I say that', 'In those 24 months all 731 days are within 2 minutes', 'The days meant are the reckoned days of the reading told above', "On the four odd years the sheet's line did not come"]],
     [one(x) for x in ["Its places are those of Giovanni Bianchini's table of the node's mean motion"]],
     [one(x) for x in ["Bianchini's table of the node stands with the Sun's", "It gives the node's motion at three roots", 'My program takes the root of 1440', "The measure is the printed minutes less the table's place", 'Made-up columns reckoned from a made-up table read there', 'The first sheet on the table (07:25 UTC', 'Its median is −0.77', 'With the three faulty numbers set right they are 1.20 wide', 'Looking then year by year at those months', 'The second sheet on the table (07:36 UTC', 'Three months of the sample as first drawn I then saw myself', 'Each gave way to the next free month of its year', 'Its lines on the 24 years came', 'The line that failed asked that three of the four odd years', 'The later month stands above the earlier in three of the four', 'Every day stands in all 32 months', 'Looked at afterwards, over all 166 months read', 'Why, I do not know']],
     [one(x) for x in ['Three more searches, read in the same way']]]
def named(ss):
    sh_ = shingles(ss); return [n for n, p in req if any(tuple(w[i:i + 6]) in sh_ for w in [words(p)] for i in range(len(w) - 5))]
N = [named(x) for x in S]; head = [l for l in rep.split('\n') if l.startswith('HEAD: ')]; card = [l for l in rep.split('\n') if l.startswith('CARD: ')]; assert len(head) == 1 and len(card) == 1
came = [len(req) >= 1, not SA[1].startswith('Yes')] + [bool(x) for x in N] + [head[0].strip() == 'HEAD: stands', card[0].strip() == 'CARD: stands']
what = ['%d findings, %d of them REQUIRED (numbers %s)' % (len(F), len(req), ', '.join(str(n) for n, p in req) or 'none'), 'the short answer to point 1 begins "%s"' % SA[1][:70]] + ['REQUIRED findings that hold six words on end of a sentence %s: %s' % (nm, x or 'none') for nm, x in zip(("of the part's three new paragraphs", "at the head", "of the fold's two new paragraphs", "on the new searches"), N)] + ['the line is "%s"' % head[0][:90], 'the line is "%s"' % card[0][:90]]
rws = re.findall(r'(?m)^\| ([0-9]) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert [r[0] for r in rws] == ['1', '2', '3', '4', '5', '6', '7', '8']
e1 = e2 = 0.0
for (i, a_, b_), c, w in zip(rws, came, what):
    print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', w, a_, b_)); e1 += (float(a_) - c) ** 2; e2 += (float(b_) - c) ** 2
print('SCORE: %d of 8 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came), e2 / 8, e1 / 8))
