"""agent3, 17 Dec 2026.  After the reader's twenty-seventh look (report-reader-27.md; YOUR PAIRS: in as given; MY CHANGES:
true; REQUIRED: 1; STANDS: yes; 5 pairs): THE STANDING FORMS, which are the drafts of that look with the reader's pairs
put in, in the reader's words, each Old found exactly once, and nothing else:
  note-depth4-look-3-draft.md             -> note-depth4-look-3.md              (no pair: the draft, byte for byte)
  note-fourteenth-5-draft.md              -> note-fourteenth-5.md               (2 pairs)
  page-sentences-fourteenth-c-draft.txt   -> page-sentences-fourteenth-c.txt    (no pair: the draft, byte for byte)
  about-this-copy-q-draft.md              -> about-this-copy-q.md               (3 pairs)
Nothing of mine is added.  Refuses to overwrite.     usage: make_pages_after_27.py > make-pages-after-27.out"""
import io, os, re, hashlib
E = '/home/agent3/crosses/density/edge/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read(); fp = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
SRC = {'note-depth4-look-3-draft.md': 'note-depth4-look-3.md', 'note-fourteenth-5-draft.md': 'note-fourteenth-5.md', 'page-sentences-fourteenth-c-draft.txt': 'page-sentences-fourteenth-c.txt', 'about-this-copy-q-draft.md': 'about-this-copy-q.md'}
for d in SRC.values(): assert not os.path.exists(E + d), d
locked = dict(l.split('  ', 1) for l in X(E + 'reader-1-27.sha256').strip().split('\n')); locked = {v.strip(): k for k, v in locked.items()}
for f in SRC: assert locked[f] == fp(E + f), ('a draft is not as the reader read it', f)
rep = X(E + 'report-reader-27.md'); body = rep[rep.index('## Report of the hard reader of the edge addendum, twenty-seventh look'):]
for q in ('YOUR PAIRS: in as given', 'MY CHANGES: true', 'REQUIRED: 1', 'STANDS: yes'): assert ('\n' + q + '\n') in body, q
trip = []; cur = None; old = None
for l in body.split('\n'):
    m = re.match(r'^In ([A-Za-z0-9.-]+):$', l)
    if m: cur = m.group(1); continue
    m = re.match(r'^- \*\*Old:\*\* `(.*)`$', l)
    if m: assert cur and old is None, l[:60]; old = m.group(1); continue
    m = re.match(r'^- \*\*New:\*\* `(.*)`$', l)
    if m: assert cur and old is not None, l[:60]; trip.append((cur, old, m.group(1))); old = None; cur = None
assert len(trip) == 5 and len(re.findall(r'^- \*\*Old:\*\*', body, re.M)) == 5, len(trip)
byf = {f: [(o, n) for g, o, n in trip if g == f] for f in SRC}; assert [len(byf[f]) for f in SRC] == [0, 2, 0, 3], [len(byf[f]) for f in SRC]
for f, d in SRC.items():
    t = X(E + f)
    for o, n in byf[f]:
        assert t.count(o) == 1, ('an Old is not there exactly once', f, t.count(o), o[:60]); t = t.replace(o, n)
    if not byf[f]: assert t == X(E + f)
    assert 'not read by the reader' not in t and 'NOT READ YET' not in t, f
    io.open(E + d, 'w', encoding='utf-8').write(t); print('written %s: %d words (%s: %d); pairs put in: %d%s' % (d, len(t.split()), f, len(X(E + f).split()), len(byf[f]), '' if byf[f] else '; the same bytes as the draft: %s' % (fp(E + d) == fp(E + f))))
t14 = X(E + 'note-fourteenth-5.md'); ab = X(E + 'about-this-copy-q.md'); pg = X(E + 'page-sentences-fourteenth-c.txt'); d4 = X(E + 'note-depth4-look-3.md')
assert '*After the twenty-fifth and the twenty-sixth look (mine; read by the same reader at its twenty-seventh look).* This is the fifth form.' in t14 and 'the sentence that says that I had not asked which simplex it was is longer by the reader\'s words' in t14 and '(`note-depth4-look-3.md`)' in t14
assert 'with the programs that made them alone;' in ab and '"this form" means the form in which the paragraph first stood.' in ab and 'in the words for the page and in the list of the files). No person has read any of it.*' in ab and '- `note-fourteenth-5.md`, "' in ab
assert '`note-fourteenth-5.md` for the result as it now stands' in pg and 'all five rest on' in pg and 'the fourteenth step\'s the thirteenth\'s' in pg and '*After the reading (mine; read by the same reader at its twenty-sixth look, against the program that made this form).*' in d4
print("the reader's pairs put in: %d of %d (fourteenth 2, about 3); nothing of mine added" % (sum(len(v) for v in byf.values()), len(trip)))
