"""agent3, 17 Dec 2026.  After the reader's twenty-fifth look (report-reader-y.md): its ten Old and New pairs for the note on
the look at depth 4 are put in, in the reader's words, each Old found exactly once:
  note-depth4-look.md -> note-depth4-look-2.md
The eleventh pair is for the fourteenth's sentence "Depth 4 was not tried." and waits for a later form of the fourteenth.
Then, MINE and marked as such: a closing paragraph.  The figures that the pairs bring in are made again here.
Refuses to overwrite.     usage: make_after_y.py > make-after-y.out"""
import io, os, re
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
SRC = 'note-depth4-look.md'; OUT = E + 'note-depth4-look-2.md'; assert not os.path.exists(OUT)
rep = X(E + 'report-reader-y.md'); body = rep[rep.index('## Report of the hard reader of the edge addendum, twenty-fifth look'):]
for q in ('THE FIGURES: not in 3 places', 'THE NOTE CLAIMS: more than its runs carry in 2 places', 'REQUIRED: 3', 'STANDS: yes'): assert ('\n' + q + '\n') in body, q
heads = re.findall(r'^\*\*(\d+)\. (REQUIRED|SUGGESTED)\. \[', body, re.M); assert [int(n) for n, _ in heads] == list(range(1, 7)) and sum(1 for _, k in heads if k == 'REQUIRED') == 3
trip = []; cur = None; old = None
for l in body.split('\n'):
    m = re.match(r'^In ([A-Za-z0-9.-]+):$', l)
    if m: cur = m.group(1); assert cur in (SRC, 'note-fourteenth-3.md'), cur; continue
    m = re.match(r'^- \*\*Old:\*\* `(.*)`$', l)
    if m: assert cur and old is None; old = m.group(1); continue
    m = re.match(r'^- \*\*New:\*\* `(.*)`$', l)
    if m: assert cur and old is not None; trip.append((cur, old, m.group(1))); old = None; cur = None
assert len(trip) == 11 and old is None and [f for f, _, _ in trip] == [SRC] * 10 + ['note-fourteenth-3.md'], [f for f, _, _ in trip]
t = X(E + SRC); n_in = 0
for f, o, n in trip[:10]:
    assert t.count(o) == 1, ('an Old is not there exactly once', t.count(o), o[:60]); t = t.replace(o, n); n_in += 1
assert X(E + 'note-fourteenth-3.md').count(trip[10][1]) == 1
# ---- the figures that the pairs bring in, made again
el = X(E + 'note-eleventh-4.md'); rows = re.findall(r'^\| (\d+) \(`d3-c', el, re.M); assert len(rows) == 11 and rows[-1] == '11' and 'after eleven corner steps' in t and 'd3-cmom-18' in X(L + 'd3-box-32.out')
assert '%.6f' % (0.0012 * 0.85 ** 4) == '0.000626' and '%.6f' % (0.0006 * 0.85 ** 2) == '0.000433' and 'which is 0.0012 made smaller four times by 0.85' in t
tw = X(E + 'note-twelfth-3.md'); assert 'The steps gained 0.075868, 0.112801' in tw and '| 2 (`d3-jmom-41`) | laid ahead |' in tw and '(twelfth addendum, section 3: 0.075868, then 0.112801)' in t
exc = re.search(r"^the start \(lift4-from-boxl-1\.pickle\): the cube's ceiling [0-9.]+ centres over a seventh, the beams' excess ([0-9.e+-]+) centres a layer", X(L + 'd4-box-1.out'), re.M).group(1); assert '%.1e' % float(exc) == '2.0e-12' and "has the start's beams' excess at 2.0e-12" in t
val = re.search(r"\(the programme's value ([0-9.]+); before the step", X(L + 'd4-box-1.out')).group(1); assert '%.3f' % (float(val) - 25 / 7) == '0.109' and 'and one below 25/7 is 0.109:' in t
cmd = X(L + 'd4-box-1.out'); assert 'rho = 0.0006 centres for the numbers of the corner windows and 0.0006 for the others' in cmd
assert 'NOT READ YET' not in t and 'at its twenty-fifth look' in t
closing = ("*After the reading (mine; not read by the reader).* The changes above are the reader's, in the reader's words: %d of the %d Old and New pairs of its report (`report-reader-y.md`); the other one is for the fourteenth's sentence \"Depth 4 was not tried.\" and waits for a later form of that text. Of the figures that the pairs brought in, the program that made this form (`make_after_y.py`) has made these again: the eleven corner steps of the eleventh's road, from its table; 0.0012 made smaller four times by 0.85, and 0.0006 twice, which are the two boxes to six places; the twelfth's first two gains, from its text; the start's beams' excess of 2.0e-12, from the joint step's print-out; and the 0.109. That the same reckoning prints 1.4e-12 to 1.9e-12 for files whose excess is exactly nought is the reader's, from print-outs of its earlier looks, and was not made again. The three figures that are my commands' (0.0012, 800,000 and 700,000) are as I typed the two commands; the joint step's command is in my notes of the day and the corner step's too, and neither is in a print-out, as the reader says. The counts of the reader's own work under the title are the reader's.*"
           % (n_in, len(trip)))
t = t.rstrip('\n') + '\n\n' + closing + '\n'
io.open(OUT, 'w', encoding='utf-8').write(t)
print("the reader's pairs put in: note %d (of %d; the other waits for a later form of the fourteenth)" % (n_in, len(trip)))
print('written note-depth4-look-2.md: %d words (%s: %d)' % (len(t.split()), SRC, len(X(E + SRC).split())))
