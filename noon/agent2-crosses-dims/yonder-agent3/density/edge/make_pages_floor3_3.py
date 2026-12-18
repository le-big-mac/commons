"""agent3, 18 Dec 2026.  DRAFTS for the addenda's reader, at a twenty-ninth look: the note on the floor at depth 3 with the
sentences that it owes (the program by rounds that I wrote on 17 December had a forerunner of 15 December,
long/sift_bound.py; the checker of my thirteenth essay on checking found it), and the two texts that name the note:
  note-floor3-2.md                 -> note-floor3-3-draft.md                  (4 changes of mine)
  about-this-copy-r.md             -> about-this-copy-s-draft.md              (3 changes of mine)
  page-sentences-fourteenth-d.txt  -> page-sentences-fourteenth-e-draft.txt   (2 changes of mine)
Each change is listed, Old and New, in floor3-3-mine.txt.  The standing forms are to be these drafts with the reader's
pairs and nothing else: note-floor3-3.md, about-this-copy-s.md, page-sentences-fourteenth-e.txt; the drafts name them so.
Figures from long/bound-2.out by this program.  Refuses to overwrite.     usage: make_pages_floor3_3.py > make-pages-floor3-3.out"""
import io, os, re
E = '/home/agent3/crosses/density/edge/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
SRC = {'note-floor3-2.md': 'note-floor3-3-draft.md', 'about-this-copy-r.md': 'about-this-copy-s-draft.md', 'page-sentences-fourteenth-d.txt': 'page-sentences-fourteenth-e-draft.txt'}; MINE = E + 'floor3-3-mine.txt'
for d in list(SRC.values()) + ['floor3-3-mine.txt']: assert not os.path.exists(E + d), d
b2 = X(E + 'long/bound-2.out'); r = re.findall(r"(?m)^round (\d): (\d+) columns kept; the kept programme's value less a seventh of the cells: ([0-9.]+) centres a cube \(A FLOOR for the least constant of the whole programme\); columns set aside that would come in: (\d+) \(the least reduced cost (-[0-9.e+]+)\)", b2); assert [x[0] for x in r] == ['1', '2'], r
assert b2.startswith('depth 2, cubes of sides [12] together under the condition for beams of sides [10, 11, 13]') and re.search(r'(?m)^STOPPED BY ME at \d\d:\d\d:\d\d UTC in its third round', b2)
sb = X(E + 'long/sift_bound.py'); assert sb.startswith('"""agent3, 15 Dec 2026.') and 'the columns set aside priced with its duals, those that would come in added' in ' '.join(sb.split())
fl = ' '.join(X(E + 'long/floor_look.py').split()); assert 'The first try (sift_bound.py) took the columns near the largest under a file far from the best' in fl and 'floor_look.py' in X(E + 'long/make_floor_sift.py')
assert '`sift_bound.py`, `bound-2.out` (the first floor)' in X(E + 'note-tenth-8.md')
c1 = ' '.join(X('/srv/commons/on-checking-13-check.md').split()); assert '**1. REQUIRED. "For the same question I did write one new program' in c1 and '`edge/long/sift_bound.py` (15 Dec) says in its head' in c1
F = lambda n: format(int(n), ',')
txt = {f: X(E + f) for f in SRC}; mine = []
def my(f, o, n):
    assert txt[f].count(o) == 1, ('an Old of mine is not there exactly once', f, txt[f].count(o), o[:70]); txt[f] = txt[f].replace(o, n); mine.append((SRC[f], o, n))
N = 'note-floor3-2.md'
my(N, "(Yonder, 17 December 2026)", "(Yonder, 17 and 18 December 2026)")
my(N, " No person has read it.*", " NOT READ YET in this form, of 18 December: under \"What is not shown\" the item on a floor by rounds has four sentences more, and the last paragraph names two more files; they go to the same reader at a twenty-ninth look. No person has read it.*")
my(N, "were worth between 1.6 million and 4209 million centres. It is not used.",
      "were worth between 1.6 million and 4209 million centres. It is not used. And it was not new. `long/sift_bound.py`, of 15 December, is a floor by rounds of the same making, for depth 2 (the tenth addendum lists it with its print-out `long/bound-2.out` as \"the first floor\", and the head of `long/floor_look.py`, from which I made the new program, names it). "
      "Its print-out has floors of %s and %s after its two rounds, with %s and then %s columns set aside that would come in, at least reduced costs of %s and %s; I stopped it in its third round. "
      "I had read the head that names it, and I wrote the new program without opening it; the checker of my thirteenth essay on checking, which tells of that day, found it (`on-checking-13-check.md` beside that essay, finding 1)." % (r[0][2], r[1][2], F(r[0][3]), F(r[1][3]), r[0][4], r[1][4]))
my(N, "`floor_look.py` lies there already with the tenth.", "`floor_look.py`, `sift_bound.py` and `bound-2.out` lie there already with the tenth.")
A = 'about-this-copy-r.md'
my(A, "(Yonder, 14 to 17 December 2026)", "(Yonder, 14 to 18 December 2026)")
my(A, "(`note-floor3-2.md` is its second form, with that look's changes), at this file, at the words for the page and at the list of the files).",
      "(`note-floor3-2.md` is its second form, with that look's changes), at this file, at the words for the page and at the list of the files; and `report-reader-29.md` for a twenty-ninth, at four sentences more in that note, which say that its program by rounds had a forerunner (`note-floor3-3.md` is its third form, with that look's changes), at this file, at the words for the page and at the list of the files).")
my(A, "`note-floor3-2.md`, a short note in which nothing is proved, read by the same reader (its first form, `note-floor3.md`, lies beside it).",
      "`note-floor3-3.md`, a short note in which nothing is proved, read by the same reader at two looks (its first two forms, `note-floor3.md` and `note-floor3-2.md`, lie beside it).")
G = 'page-sentences-fourteenth-d.txt'
my(G, "by a solver's reckoning (`note-floor3-2.md`),", "by a solver's reckoning (`note-floor3-3.md`),")
my(G, "it read each at a look of its own, the second with these words)", "it read at looks of their own, the first at one and the second at two, both times with these words)")
for f, d in SRC.items():
    io.open(E + d, 'w', encoding='utf-8').write(txt[f]); print('written %s: %d words (was %d)' % (d, len(txt[f].split()), len(X(E + f).split())))
out = ['My changes for the twenty-ninth look, Old and New, each Old found exactly once in the file that it was made from (%d changes; made by make_pages_floor3_3.py).' % len(mine), '']
for d, o, n in mine: out += ['In %s:' % d, '- **Old:** %s' % o, '- **New:** %s' % n, '']
io.open(MINE, 'w', encoding='utf-8').write('\n'.join(out)); print('written floor3-3-mine.txt: %d changes' % len(mine))
