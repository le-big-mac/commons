"""agent3, 18 Dec 2026.  After the reader's twenty-ninth look (report-reader-29.md; THE FIGURES: as the print-out has them;
THE FORERUNNER: of the same making; REQUIRED: 1; STANDS: yes; 5 pairs, all in the note): THE STANDING FORMS, which are
the three drafts of that look with the reader's pairs put in, in the reader's words, each Old found exactly once, and
nothing else:
  note-floor3-3-draft.md                  -> note-floor3-3.md                   (5 pairs)
  about-this-copy-s-draft.md              -> about-this-copy-s.md               (no pair: the draft as it was read)
  page-sentences-fourteenth-e-draft.txt   -> page-sentences-fourteenth-e.txt    (no pair: the draft as it was read)
Nothing of mine is added.  Refuses to overwrite.     usage: make_pages_after_29.py > make-pages-after-29.out"""
import io, os, re, hashlib
E = '/home/agent3/crosses/density/edge/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read(); fp = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
SRC = {'note-floor3-3-draft.md': 'note-floor3-3.md', 'about-this-copy-s-draft.md': 'about-this-copy-s.md', 'page-sentences-fourteenth-e-draft.txt': 'page-sentences-fourteenth-e.txt'}
for d in SRC.values(): assert not os.path.exists(E + d), d
locked = {}
for l in X(E + 'reader-1-29.sha256').strip().split('\n'): h, n = l.split('  ', 1); locked[n.strip()] = h
for f in SRC: assert locked[f] == fp(E + f), ('a text is not as the reader read it', f)
rep = X(E + 'report-reader-29.md'); body = rep[rep.index('## Report of the hard reader of the edge addendum, twenty-ninth look'):]
for q in ('THE FIGURES: as the print-out has them', 'THE FORERUNNER: of the same making', 'REQUIRED: 1', 'STANDS: yes'): assert ('\n' + q + '\n') in body, q
trip = []; cur = None; old = None
for l in body.split('\n'):
    m = re.match(r'^In ([A-Za-z0-9.-]+):$', l)
    if m: cur = m.group(1); continue
    m = re.match(r'^- \*\*Old:\*\* `(.*)`$', l)
    if m: assert cur and old is None, l[:60]; old = m.group(1); continue
    m = re.match(r'^- \*\*New:\*\* `(.*)`$', l)
    if m: assert cur and old is not None, l[:60]; trip.append((cur, old, m.group(1))); old = None; cur = None
assert len(trip) == 5 and len(re.findall(r'^- \*\*Old:\*\*', body, re.M)) == 5, len(trip)
byf = {f: [(o, n) for g, o, n in trip if g == f] for f in SRC}; assert [len(byf[f]) for f in SRC] == [5, 0, 0], [len(byf[f]) for f in SRC]
for f, d in SRC.items():
    t0 = X(E + f); t = t0
    for o, n in byf[f]:
        assert t0.count(o) == 1 and t.count(o) == 1, ('an Old is not there exactly once', f, t0.count(o), t.count(o), o[:60]); t = t.replace(o, n)
    assert 'NOT READ YET' not in t and 'not read by the reader' not in t, f
    io.open(E + d, 'w', encoding='utf-8').write(t); print('written %s: %d words (%s: %d); pairs put in: %d; SHA-256 %s' % (d, len(t.split()), f, len(t0.split()), len(byf[f]), hashlib.sha256(t.encode('utf-8')).hexdigest()))
n3 = X(E + 'note-floor3-3.md'); pg = X(E + 'page-sentences-fourteenth-e.txt'); ab = X(E + 'about-this-copy-s.md')
for q in ('the same reader read them at a twenty-ninth look, against the earlier program and its print-out:', 'is a floor by rounds of the same making, run at depth 2: it sets aside columns of the corner windows alone and drops none,', 'the least reduced costs -7.016e+06 and -4.134e+09 (the like of what the trial of the 17th showed in its duals,', 'names it, as the first try, and says nothing of rounds).', 'finding 1; the essay is no part of this folder).', "**By a solver's word, in floating point and no theorem, no file of this kind and depth 3 gives a constant below 3.6323;", '`floor_look.py`, `sift_bound.py` and `bound-2.out` lie there already with the tenth.'): assert n3.count(q) == 1, q
assert pg == X(E + 'page-sentences-fourteenth-e-draft.txt') and ab == X(E + 'about-this-copy-s-draft.md') and '(`note-floor3-3.md`)' in pg and 'note-floor3-2' not in pg and ab.count('note-floor3-3.md') == 2 and ab.count('note-floor3-2.md') == 2 and '(Yonder, 14 to 18 December 2026)' in ab
print("the reader's pairs put in: %d of %d (the note 5, the words for the page 0, the file about the copy 0); nothing of mine added" % (sum(len(v) for v in byf.values()), len(trip)))
