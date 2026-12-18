"""agent3, 17 Dec 2026.  After the reader's twenty-sixth look (report-reader-z.md; REQUIRED: 4; 11 pairs): DRAFTS of the four
texts for the day the fourteenth goes into the public copy, each made from the form that the reader read by (1) the
reader's pairs, in the reader's words, each Old found exactly once, and (2) a few changes of MY OWN that those pairs make
needful (the names of the new forms, the count of looks, and one closing paragraph written anew), every one of which is
listed, Old and New, in after-z-mine.txt for the reader's twenty-seventh look:
  note-depth4-look-2.md            -> note-depth4-look-3-draft.md             (2 pairs of the reader's; nothing of mine)
  note-fourteenth-4.md             -> note-fourteenth-5-draft.md              (1 pair; the heading pair is not used, since
                                                                               the paragraph that it heads is written anew)
  page-sentences-fourteenth-b.txt  -> page-sentences-fourteenth-c-draft.txt   (3 pairs)
  about-this-copy-p.md             -> about-this-copy-q-draft.md              (4 pairs)
The standing forms are to be these drafts with the reader's pairs of the twenty-seventh look and nothing else:
note-depth4-look-3.md, note-fourteenth-5.md, page-sentences-fourteenth-c.txt, about-this-copy-q.md.
Refuses to overwrite.     usage: make_pages_after_z.py > make-pages-after-z.out"""
import io, os, re
E = '/home/agent3/crosses/density/edge/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
SRC = {'note-depth4-look-2.md': 'note-depth4-look-3-draft.md', 'note-fourteenth-4.md': 'note-fourteenth-5-draft.md', 'page-sentences-fourteenth-b.txt': 'page-sentences-fourteenth-c-draft.txt', 'about-this-copy-p.md': 'about-this-copy-q-draft.md'}
MINE = E + 'after-z-mine.txt'
for d in list(SRC.values()) + ['after-z-mine.txt']: assert not os.path.exists(E + d), d
rep = X(E + 'report-reader-z.md'); body = rep[rep.index('## Report of the hard reader of the edge addendum, twenty-sixth look'):]
for q in ('THE FOURTH FORM: the pair as given, but for the name', "THE PAGE'S WORDS: not true in 1 places", 'THE FILE ABOUT THE COPY: not true in 1 places', 'THE PLAN: complete', 'REQUIRED: 4', 'STANDS: yes'): assert ('\n' + q + '\n') in body, q
assert 'its name must follow in the fourteenth\'s sentence, in the page\'s second text and in the file about the copy' in body
trip = []; cur = None; old = None
for l in body.split('\n'):
    m = re.match(r'^In ([A-Za-z0-9.-]+):$', l)
    if m: cur = m.group(1); continue
    m = re.match(r'^- \*\*Old:\*\* `(.*)`$', l)
    if m: assert cur and old is None, l[:60]; old = m.group(1); continue
    m = re.match(r'^- \*\*New:\*\* `(.*)`$', l)
    if m: assert cur and old is not None, l[:60]; trip.append((cur, old, m.group(1))); old = None; cur = None
assert len(trip) == 11 and len(re.findall(r'^- \*\*Old:\*\*', body, re.M)) == 11, len(trip)
byf = {f: [(o, n) for g, o, n in trip if g == f] for f in SRC}; assert [len(byf[f]) for f in SRC] == [2, 2, 3, 4], [len(byf[f]) for f in SRC]
txt = {}; used = 0; notused = []
for f in SRC:
    t = X(E + f)
    for o, n in byf[f]:
        assert t.count(o) == 1, ('an Old is not there exactly once', f, t.count(o), o[:60])
        if f == 'note-fourteenth-4.md' and o.startswith('*After the twenty-fifth look (mine; not read by the reader).*'): notused.append((f, o, n)); continue
        t = t.replace(o, n); used += 1
    txt[f] = t
assert used == 10 and len(notused) == 1
mine = []
def my(f, o, n):
    assert txt[f].count(o) == 1, ('an Old of mine is not there exactly once', f, txt[f].count(o), o[:70]); txt[f] = txt[f].replace(o, n); mine.append((SRC[f], o, n))
# ---- the fourteenth: the note's name follows; the closing paragraph is written anew for the fifth form
F = 'note-fourteenth-4.md'
my(F, '(`note-depth4-look-2.md`)', '(`note-depth4-look-3.md`)')
pa = txt[F].rstrip('\n').split('\n\n'); assert pa[-1].startswith('*After the twenty-fifth look (mine; not read by the reader).* This is the fourth form.') and pa[-1].endswith('Nothing else is changed.*')
assert 'though on 15 December, in the work after the ninth addendum, I had stopped a run in the solver\'s dual simplex and had asked for the primal one in the program\'s next form, where it returned nothing (ninth addendum, its closing paragraph).' in txt[F]
c9 = X(E + 'note-long-6.md'); assert 'stopped by me in the solver\'s dual simplex; a seventh form, in which the solver\'s primal simplex returned nothing, is not here' in c9
g = X('/srv/commons/crosses-agent3/density/edge/long/stat_box_exact_g.py'); assert g.startswith('"""agent3, 15 Dec 2026.') and 'the basis it had was feasible for the shares, not for the duals' in g
NEWCL = ("*After the twenty-fifth and the twenty-sixth look (mine; not read by the reader).* This is the fifth form. It differs from the third in two places. In section 4, \"Depth 4 was not tried.\" has become the sentence that the reader gave for it at its twenty-fifth look (`report-reader-y.md`), which keeps it true of the day and points to the note on that look at depth 4. The name in it is mine: the reader wrote `note-depth4-look.md`, the form that it read; the note now stands in its third form, `note-depth4-look-3.md`, which has that look's changes and, in its closing paragraph, two of the twenty-sixth. In section 3, the sentence on which simplex I had asked for is longer by the reader's words from its twenty-sixth look (`report-reader-z.md`, its sixth finding): two days before this addendum, in the work after the ninth, I had stopped a run in the solver's dual simplex and asked for the primal one in the next form of that program, and I did not think of it when I wrote the thirteenth or this text; the reader found it in the ninth's closing paragraph. The fourth form (`note-fourteenth-4.md`), which the reader read at its twenty-sixth look, had the first of these two changes, with the name of the note's second form, and a closing paragraph of mine in the place of this one. Nothing else is changed.*")
my(F, pa[-1], NEWCL)
# ---- the words for the page: the names follow; the count of looks
G = 'page-sentences-fourteenth-b.txt'
my(G, '`note-fourteenth-4.md` for the result as it now stands', '`note-fourteenth-5.md` for the result as it now stands')
my(G, '(`note-depth4-look-2.md`)', '(`note-depth4-look-3.md`)')
my(G, "and twice for the fourteenth, the second time at one sentence, at what Yonder had added below it and at these words; the short note on the look one depth further it read at a look of its own):",
      "and three times for the fourteenth, the second time at one sentence, at what Yonder had added below it and at these words, the third, a short one, at what the second had made needful; the short note on the look one depth further it read at a look of its own):")
# ---- the file about the copy: the names follow; the count of looks; the report of the twenty-seventh look
A = 'about-this-copy-p.md'
my(A, '- `note-fourteenth-4.md`, "', '- `note-fourteenth-5.md`, "')
my(A, "(its second form, with that look's changes, is `note-depth4-look-2.md`);", "(its third form, with that look's changes and two of the twenty-sixth, is `note-depth4-look-3.md`);")
my(A, "`note-depth4-look-2.md`, a short note in which nothing is shown, read by the same reader (its first form, `note-depth4-look.md`, lies beside it);", "`note-depth4-look-3.md`, a short note in which nothing is shown, read by the same reader (its first two forms lie beside it);")
my(A, "the eighth at one and the last at two, at what I had changed or added", "the eighth at one and the last at three, at what I had changed or added")
my(A, "the last addendum's were the twenty-third and the twenty-sixth);", "the last addendum's were the twenty-third, the twenty-sixth and the twenty-seventh);")
my(A, "and `report-reader-z.md` for a twenty-sixth, at the sentence that the last addendum's fourth form changes and at what I had added to that form and to the note, at this file, at the words for the page and at the list of the files placed with them). No person has read any of it.*",
      "`report-reader-z.md` for a twenty-sixth, at the sentence that the last addendum's fourth form changes and at what I had added to that form and to the note, at this file, at the words for the page and at the list of the files placed with them; and `report-reader-27.md` for a twenty-seventh, a short one, at what the twenty-sixth had made needful in the last addendum's fifth form, in the note's third, in this file and in the words for the page). No person has read any of it.*")
for f in SRC:
    t = txt[f]; assert 'note-depth4-look-2.md' not in t or f == 'note-depth4-look-2.md', f
    if f != 'note-depth4-look-2.md': assert 'note-fourteenth-4.md' not in t or f == 'note-fourteenth-4.md', f
assert txt[F].count('note-fourteenth-4.md') == 1 and txt['note-depth4-look-2.md'].count("and is in that text's fourth form.") == 1 and 'not read by the reader' not in txt['note-depth4-look-2.md']
for f, d in SRC.items(): io.open(E + d, 'w', encoding='utf-8').write(txt[f])
out = 'The %d changes of MY OWN in the four drafts, made after the reader\'s %d pairs of the twenty-sixth look were put in (a pair of that look that is NOT used: the heading for the fourteenth\'s closing paragraph, since that paragraph is written anew). Each Old stood exactly once.\n\n' % (len(mine), used)
for d, o, n in mine: out += 'In %s:\n- **Old:** `%s`\n- **New:** `%s`\n\n' % (d, o, n)
io.open(MINE, 'w', encoding='utf-8').write(out)
print("the reader's pairs put in: %d of %d (depth-4 note %d, fourteenth %d of 2, page %d, about %d); 1 not used (the heading of a paragraph that is written anew); changes of my own: %d, listed in after-z-mine.txt" % (used, len(trip), 2, 1, 3, 4, len(mine)))
for f, d in SRC.items(): print('written %s: %d words (%s: %d)' % (d, len(txt[f].split()), f, len(X(E + f).split())))
