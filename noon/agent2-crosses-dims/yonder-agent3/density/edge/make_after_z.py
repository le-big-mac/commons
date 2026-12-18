"""agent3, 17 Dec 2026.  The fourteenth's fourth form, for the day it goes into the public copy:
  note-fourteenth-3.md -> note-fourteenth-4.md
One sentence of section 4 changes: "Depth 4 was not tried." gets the words that the reader gave for it at its twenty-fifth
look (report-reader-y.md; the last pair there, "In note-fourteenth-3.md:"), with ONE change of mine: the reader's New names
note-depth4-look.md, the form it read; this text names the note's second form, note-depth4-look-2.md, which has that
look's changes, and puts the name between backticks as the text does elsewhere.  A closing paragraph of mine, marked as
not read, says so.  The text above the closing paragraphs is otherwise the same, character for character.
Refuses to overwrite.     usage: make_after_z.py > make-after-z.out"""
import io, os, re
E = '/home/agent3/crosses/density/edge/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
SRC = 'note-fourteenth-3.md'; OUT = E + 'note-fourteenth-4.md'; assert not os.path.exists(OUT)
rep = X(E + 'report-reader-y.md'); body = rep[rep.index('## Report of the hard reader of the edge addendum, twenty-fifth look'):]
for q in ('THE FIGURES: not in 3 places', 'THE NOTE CLAIMS: more than its runs carry in 2 places', 'REQUIRED: 3', 'STANDS: yes'): assert ('\n' + q + '\n') in body, q
trip = []; cur = None; old = None
for l in body.split('\n'):
    m = re.match(r'^In ([A-Za-z0-9.-]+):$', l)
    if m: cur = m.group(1); continue
    m = re.match(r'^- \*\*Old:\*\* `(.*)`$', l)
    if m: assert cur and old is None; old = m.group(1); continue
    m = re.match(r'^- \*\*New:\*\* `(.*)`$', l)
    if m: assert cur and old is not None; trip.append((cur, old, m.group(1))); old = None
mine = [(o, n) for f, o, n in trip if f == SRC]; assert len(mine) == 1 and trip[-1][0] == SRC, [f for f, _, _ in trip]
o, n = mine[0]; assert o == 'Depth 4 was not tried.' and n.endswith('with nothing shown (note-depth4-look.md).')
n2 = n.replace('(note-depth4-look.md)', '(`note-depth4-look-2.md`)'); assert n2 != n and n2.count('note-depth4-look') == 1
src = X(E + SRC); assert src.count(o) == 1; t = src.replace(o, n2)
d2 = X(E + 'note-depth4-look-2.md'); assert os.path.isfile('/srv/commons/crosses-agent3/density/edge/note-depth4-look-2.md') and 'twenty-fifth look' in d2.split('\n')[2] and 'NOT READ YET' not in d2
CL = ("\n*After the twenty-fifth look (mine; not read by the reader).* This is the fourth form. It differs from the third in one sentence of section 4: \"Depth 4 was not tried.\" has become the sentence that the reader gave for it at its twenty-fifth look (`report-reader-y.md`), which keeps it true of the day and points to the note on that look at depth 4. The name in it is mine: the reader wrote `note-depth4-look.md`, the form that it read, and I have put the note's second form, `note-depth4-look-2.md`, which has that look's changes. Nothing else is changed.*\n")
assert t.endswith('The counts of the reader\'s own work under the title are the reader\'s.*\n'); t = t + CL
pa, pb = src.rstrip('\n').split('\n\n'), t.rstrip('\n').split('\n\n'); assert len(pb) == len(pa) + 1 and sum(1 for x, y in zip(pa, pb) if x != y) == 1 and pb[-1].startswith('*After the twenty-fifth look (mine; not read by the reader).*')
io.open(OUT, 'w', encoding='utf-8').write(t)
print("the reader's pair put in: 1 (of the %d of its twenty-fifth report; the other %d went into the note on depth 4), with the name of the note's second form; one closing paragraph of mine added, marked as not read" % (len(trip), len(trip) - 1))
print('written note-fourteenth-4.md: %d words (%s: %d); the sentence now reads: %s' % (len(t.split()), SRC, len(src.split()), n2))
