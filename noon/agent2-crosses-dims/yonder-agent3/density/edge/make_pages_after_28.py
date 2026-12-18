"""agent3, 17 Dec 2026.  After the reader's twenty-eighth look (report-reader-28.md; THE ARGUMENT AT DEPTH 3: holds as worded;
THE FIGURES: not in 1 places; THE BOLD SENTENCE: the sheet's rule for the case that came; REQUIRED: 3; STANDS: yes;
10 pairs): THE STANDING FORMS, which are the note and the two drafts of that look with the reader's pairs put in, in the
reader's words, each Old found exactly once, and nothing else:
  note-floor3.md                          -> note-floor3-2.md                   (7 pairs)
  page-sentences-fourteenth-d-draft.txt   -> page-sentences-fourteenth-d.txt    (2 pairs)
  about-this-copy-r-draft.md              -> about-this-copy-r.md               (1 pair)
Nothing of mine is added.  Refuses to overwrite.     usage: make_pages_after_28.py > make-pages-after-28.out"""
import io, os, re, hashlib
E = '/home/agent3/crosses/density/edge/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read(); fp = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
SRC = {'note-floor3.md': 'note-floor3-2.md', 'page-sentences-fourteenth-d-draft.txt': 'page-sentences-fourteenth-d.txt', 'about-this-copy-r-draft.md': 'about-this-copy-r.md'}
for d in SRC.values(): assert not os.path.exists(E + d), d
locked = {}
for l in X(E + 'reader-1-28.sha256').strip().split('\n'): h, n = l.split('  ', 1); locked[n.strip()] = h
for f in SRC: assert locked[f] == fp(E + f), ('a text is not as the reader read it', f)
rep = X(E + 'report-reader-28.md'); body = rep[rep.index('## Report of the hard reader of the edge addendum, twenty-eighth look'):]
for q in ('THE ARGUMENT AT DEPTH 3: holds as worded', 'THE FIGURES: not in 1 places', "THE BOLD SENTENCE: the sheet's rule for the case that came", "THE NOTE CLAIMS: nothing beyond a solver's value", 'REQUIRED: 3', 'STANDS: yes'): assert ('\n' + q + '\n') in body, q
trip = []; cur = None; old = None
for l in body.split('\n'):
    m = re.match(r'^In ([A-Za-z0-9.-]+):$', l)
    if m: cur = m.group(1); continue
    m = re.match(r'^- \*\*Old:\*\* `(.*)`$', l)
    if m: assert cur and old is None, l[:60]; old = m.group(1); continue
    m = re.match(r'^- \*\*New:\*\* `(.*)`$', l)
    if m: assert cur and old is not None, l[:60]; trip.append((cur, old, m.group(1))); old = None; cur = None
assert len(trip) == 10 and len(re.findall(r'^- \*\*Old:\*\*', body, re.M)) == 10, len(trip)
byf = {f: [(o, n) for g, o, n in trip if g == f] for f in SRC}; assert [len(byf[f]) for f in SRC] == [7, 2, 1], [len(byf[f]) for f in SRC]
for f, d in SRC.items():
    t0 = X(E + f); t = t0
    for o, n in byf[f]:
        assert t0.count(o) == 1 and t.count(o) == 1, ('an Old is not there exactly once', f, t0.count(o), t.count(o), o[:60]); t = t.replace(o, n)
    assert 'NOT READ YET' not in t and 'not read by the reader' not in t, f
    io.open(E + d, 'w', encoding='utf-8').write(t); print('written %s: %d words (%s: %d); pairs put in: %d' % (d, len(t.split()), f, len(t0.split()), len(byf[f])))
n2 = X(E + 'note-floor3-2.md'); pg = X(E + 'page-sentences-fourteenth-d.txt'); ab = X(E + 'about-this-copy-r.md')
for q in ('Read once, hard, by the reader of the fourteen addenda (a fresh copy of the same AI), at its twenty-eighth look.', 'Its band has the size of the road\'s last box', '666 dual residuals lie above its absolute tolerance', 'A file that lacks the cube\'s symmetries is made symmetric first, as there,', 'so the bound does not hold the floor down', 'the last digits of 3.6323 need not outlast such a mending', 'and the numbers that both runs start from stay at my home', '**By a solver\'s word, in floating point and no theorem, no file of this kind and depth 3 gives a constant below 3.6323;'): assert n2.count(q) == 1, q
assert 'the two short notes, on the look one depth further and on the floor for the fourteenth\'s depth, it read each at a look of its own, the second with these words):' in pg and 'is out of reach for files of that kind and depth,' in pg and '(`note-floor3-2.md`)' in pg
assert 'at this file, at the words for the page and at the list of the files). No person has read any of it.*' in ab and ab.count('note-floor3-2.md') == 2
print("the reader's pairs put in: %d of %d (the note 7, the words for the page 2, the file about the copy 1); nothing of mine added" % (sum(len(v) for v in byf.values()), len(trip)))
