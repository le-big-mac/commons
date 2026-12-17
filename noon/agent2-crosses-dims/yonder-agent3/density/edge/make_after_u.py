"""agent3, 16 Dec 2026.  After the reader's twenty-first look: every Old and New pair of its report (report-reader-u.md) is put
into the file that its "In FILE:" line names, in the reader's words, each Old found exactly once:
  note-thirteenth-b.md -> note-thirteenth-2.md,  page-sentences-thirteenth.txt -> page-sentences-thirteenth-2.txt,
  about-this-copy-m.md -> about-this-copy-n.md,  note-twelfth-2.md -> note-twelfth-3.md.
Then, MINE and marked as such: the twelfth's new name in the three other texts; one sentence in the file about the copy on
the reader's packed arrangements; a closing paragraph of the thirteenth.  The figures that the pairs bring in are made
again here where a program can make them.  Refuses to overwrite.     usage: make_after_u.py > make-after-u.out"""
import io, os, re, math, collections
from fractions import Fraction as F
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
MAP = {'note-thirteenth-b.md': 'note-thirteenth-2.md', 'page-sentences-thirteenth.txt': 'page-sentences-thirteenth-2.txt', 'about-this-copy-m.md': 'about-this-copy-n.md', 'note-twelfth-2.md': 'note-twelfth-3.md'}
for o in MAP.values(): assert not os.path.exists(E + o), o
rep = X(E + 'report-reader-u.md'); body = rep[rep.index('## Report of the hard reader of the edge addendum, twenty-first look'):]
for q in ('MY OWN CHECK OF THE FILE: the same eight coefficients', 'THEOREM 15: shown', 'THE WHOLE NUMBERS: as said', "THE PAGE'S WORDS: not true in 4 places", 'THE FILE ABOUT THE COPY: not true in 3 places', "THE TWELFTH'S CLOSING PARAGRAPH: true", 'REQUIRED: 8', 'STANDS: yes'): assert ('\n' + q + '\n') in body, q
heads = re.findall(r'^\*\*(\d+)\. (REQUIRED|SUGGESTED)\. \[', body, re.M); assert [int(n) for n, _ in heads] == list(range(1, 15)) and sum(1 for _, k in heads if k == 'REQUIRED') == 8
trip = []; cur = None; old = None
for l in body.split('\n'):
    m = re.match(r'^In ([A-Za-z0-9.-]+):$', l)
    if m: cur = m.group(1); assert cur in MAP, cur; continue
    m = re.match(r'^- \*\*Old:\*\* `(.*)`$', l)
    if m: assert cur and old is None; old = m.group(1); continue
    m = re.match(r'^- \*\*New:\*\* `(.*)`$', l)
    if m: assert cur and old is not None; trip.append((cur, old, m.group(1))); old = None; cur = None
assert len(trip) == 23 and old is None, len(trip)
T = {f: X(E + f) for f in MAP}; n_in = collections.Counter()
for f, o, n in trip:
    assert T[f].count(o) == 1, ('an Old is not there exactly once', f, T[f].count(o), o[:60]); T[f] = T[f].replace(o, n); n_in[f] += 1
# ---- the figures that the pairs bring in, made again
kept = lambda nm: int(re.search(r"within 8 RHO of their class's largest: (\d+) of", X(L + nm + '.out')).group(1)); rho = lambda nm: re.search(r'^the box: RHO = ([0-9.]+) centres', X(L + nm + '.out'), re.M).group(1)
good = [kept(n) for n in ('d3-boxh-2', 'd3-boxi-3', 'd3-boxi-4', 'd3-boxi-8')]; bad = [kept(n) for n in ('d3-boxi-5', 'd3-boxi-7', 'd3-boxi-9')]; assert all(rho(n) == '0.0006' for n in ('d3-boxh-1', 'd3-boxh-2', 'd3-boxi-3', 'd3-boxi-4', 'd3-boxi-8', 'd3-boxi-5', 'd3-boxi-7', 'd3-boxi-9')) and rho('d3-boxi-6') == '0.0004'
assert (min(good), max(good), min(bad), max(bad), kept('d3-boxh-1')) == (234036, 238342, 142053, 163477, 241142) and '234,036 to 238,342 of the windows\' columns' in T['note-thirteenth-b.md'] and '142,053 to 163,477 (the twelfth\'s first try, with the looser end, had 241,142 and gave none)' in T['note-thirteenth-b.md']
b7 = X(L + 'd3-boxi-7.out'); assert 'simplex iterations after 760s' in b7 and 'to give its place to a try on the numbers after step 53' in b7 and re.search(r'Ph1: ', X(L + 'd3-boxi-7.pickle.highs.log').rstrip().split('\n')[-1])
for nm in ('d3-boxi-5', 'd3-boxi-6', 'd3-boxi-9'): assert re.search(r' Pr: \d+\(', X(L + nm + '.pickle.highs.log').rstrip().split('\n')[-1]), nm
el = X(E + 'note-eleventh-4.md'); assert el.count('| 0.000867 |') == 3 and el.count('| 0.001200 |') == 8
w = {n: F(re.search(r'^step %d, the box laid ahead: worth ([0-9.]+) ' % n, X(L + f), re.M).group(1)) for n, f in ((56, 'd3-jmom-loop-i.out'), (57, 'd3-jmom-loop-i.out'), (58, 'd3-jmom-loop-j.out'))}
assert ['%.6f' % float(F(26, 7) - w[n]) for n in (56, 57, 58)] == ['0.001071', '0.014025', '0.019600'] and 'by 0.001071, 0.014025 and 0.019600' in T['note-thirteenth-b.md'] and 'the last 0.0196 below 26/7' in T['note-thirteenth-b.md']
assert not any(os.path.exists(L + 'd3-boxi-%d.out' % k) and re.search(r'd3-jmom-5[45]\.pickle are kept', X(L + 'd3-boxi-%d.out' % k)) for k in range(3, 10)), 'the stage was run on step 15 or 16 after all'
jl = X(L + 'jmom_loop.py'); assert 'repr(0.999 * float(rho))' in jl and '153.311651' in X(L + 'test-beam-c-d1.out')
# ---- mine: the twelfth's new name; the reader's packed arrangements; the thirteenth's closing paragraph
names = {}
for f in ('note-thirteenth-b.md', 'page-sentences-thirteenth.txt', 'about-this-copy-m.md'):
    names[f] = T[f].count('note-twelfth-2.md'); assert names[f] >= 1, f; T[f] = T[f].replace('note-twelfth-2.md', 'note-twelfth-3.md')
assert names == {'note-thirteenth-b.md': 1, 'page-sentences-thirteenth.txt': 1, 'about-this-copy-m.md': 1}, names
a_old = "The reader's own copies of that smaller form and of the two programs, in a folder of its twenty-first look, are not here either."
a_new = a_old + " The reader's file of arrangements of that look is here packed (`reader-1/work/rdr21_arrs.json.xz`; this sentence is mine and was added after the reader's look)."
assert T['about-this-copy-m.md'].count(a_old) == 1 and os.path.getsize(E + 'reader-1/work/rdr21_arrs.json') > 1000000; T['about-this-copy-m.md'] = T['about-this-copy-m.md'].replace(a_old, a_new)
t13 = T['note-thirteenth-b.md']; assert 'NOT READ YET' not in t13 and '- A reading by anyone but me.' in t13 and 'at its twenty-first look' in t13
t12 = T['note-twelfth-2.md']; assert '*After the reading (mine; read by the same reader at its twenty-first look, against the program that made this form).*' in t12 and 'not read by the reader' not in t12
closing = ("*After the reading (mine; not read by the reader).* The changes above are the reader's, in the reader's words: every Old and New pair of its report (`report-reader-u.md`) that is for this text, %d of its %d; the others are for my words on the public page (%d), for the file about the public copy (%d) and for the closing paragraph of the twelfth (%d), which now stands as `note-twelfth-3.md`: that name in the head of this text is mine, put in the place of `note-twelfth-2.md`, from which the third form differs in that paragraph alone. The reader asked whether the stage was ever run on the numbers after steps 15 and 16: it was not. Of the figures that the pairs brought in, the program that made this form (`make_after_u.py`) has made these again from the print-outs: the 760 seconds and the first phase of the run after step 17, and the second phase of the three others; the windows' columns within 8ρ in the nine runs of the stage; the boxes of the eleventh's steps; and the three distances from 26/7. The counts of the reader's own work under the title are the reader's.*\n" % (n_in['note-thirteenth-b.md'], len(trip), n_in['page-sentences-thirteenth.txt'], n_in['about-this-copy-m.md'], n_in['note-twelfth-2.md']))
T['note-thirteenth-b.md'] = T['note-thirteenth-b.md'].rstrip('\n') + '\n\n' + closing
for f, o in MAP.items(): io.open(E + o, 'w', encoding='utf-8').write(T[f])
print("the reader's pairs put in: thirteenth %d, page %d, about %d, twelfth %d (of %d)" % (n_in['note-thirteenth-b.md'], n_in['page-sentences-thirteenth.txt'], n_in['about-this-copy-m.md'], n_in['note-twelfth-2.md'], len(trip)))
for f, o in MAP.items(): print('written %s: %d words (%s: %d)' % (o, len(T[f].split()), f, len(X(E + f).split())))
