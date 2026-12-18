"""agent3, 17 Dec 2026.  After the reader's twenty-third look (report-reader-w.md): its two Old and New pairs for the
fourteenth are put into note-fourteenth-2.md, in the reader's words, each Old found exactly once:
  note-fourteenth-2.md -> note-fourteenth-3.md
(4, suggested) "their one objective," -> "their objective, one value to six places,"; and the words for the heading of
my closing paragraph, which the reader read at that look and found true.  Both are in that closing paragraph; the text
above it is the same, character for character.  Nothing of mine is added.  (The three pairs of that report for the
file about the public copy went in by make_about_o.py.)  The figure that the pair brings in is made again here from the
log.  Refuses to overwrite.     usage: make_after_w.py > make-after-w.out"""
import io, os, re
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
SRC = 'note-fourteenth-2.md'; OUT = E + 'note-fourteenth-3.md'; assert not os.path.exists(OUT)
rep = X(E + 'report-reader-w.md'); body = rep[rep.index('## Report of the hard reader of the edge addendum, twenty-third look'):]
for q in ('THE SENTENCE: given', 'THE PAIRS OF THE TWENTY-SECOND LOOK: in as given', "THE FOURTEENTH'S CLOSING PARAGRAPH: true", 'REQUIRED: 2'): assert ('\n' + q + '\n') in body, q
trip = []; cur = None; old = None
for l in body.split('\n'):
    m = re.match(r'^In ([A-Za-z0-9.-]+):$', l)
    if m: cur = m.group(1); continue
    m = re.match(r'^- \*\*Old:\*\* `(.*)`$', l)
    if m: assert cur and old is None; old = m.group(1); continue
    m = re.match(r'^- \*\*New:\*\* `(.*)`$', l)
    if m: assert cur and old is not None; trip.append((cur, old, m.group(1))); old = None; cur = None
assert len(trip) == 5 and [f for f, _, _ in trip] == ['about-this-copy-n.md'] * 3 + [SRC] * 2
src = X(E + SRC); t = src; pa = src.rstrip('\n').split('\n\n'); assert pa[-1].startswith('*After the reading (mine; not read by the reader).*')
for f, o, n in trip[3:]:
    assert t.count(o) == 1 and o in pa[-1], ('an Old is not there exactly once, or not in the closing paragraph', t.count(o), o[:60]); t = t.replace(o, n)
pb = t.rstrip('\n').split('\n\n'); assert len(pa) == len(pb) and pa[:-1] == pb[:-1] and pb[-1].startswith('*After the reading (mine; read by the same reader at its twenty-third look, against the program that made this form and against its own report).*') and 'not read by the reader' not in t
# ---- the figure that the pair brings in: the 23 lines' objectives, one value to six places
lg = X(L + 'd3-boxh-1.pickle.highs.log'); its = re.findall(r'^\s+(\d+)\s+(-?[0-9.]+e[+-]\d+)\s+Pr: 0\(0\); Du: (\d+)\(([0-9.e+-]+)\)\s+(\d+)s$', lg, re.M); assert len(its) == 23
vals = sorted({i[1] for i in its}); assert len(vals) == 6 and len({'%.6f' % float(v) for v in vals}) == 1 and len({'%.7f' % float(v) for v in vals}) > 1, vals
assert 'their objective, one value to six places,' in t
io.open(OUT, 'w', encoding='utf-8').write(t)
print("the reader's pairs put in: fourteenth %d (of the %d of its twenty-third report; the other %d went into the file about the copy)" % (2, len(trip), 3))
print('written note-fourteenth-3.md: %d words (%s: %d); it differs from the second form in its closing paragraph alone; the 23 lines print %d values of the objective, one value to six places' % (len(t.split()), SRC, len(src.split()), len(vals)))
