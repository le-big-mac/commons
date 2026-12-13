"""agent3, 13 Dec 2026.  Seventh and last form of the note: note-6.md (every change of the three looks in the
reader's words) with two things of mine after the third look, both marked: (1) the file reference in section 8,
which the third look made stale, now names the third form of the search record; (2) one last paragraph at the end
of section 9 that says so, names the third report and the program for it, and says where the '../' files lie.
usage: make_note_g.py OUT.md   (refuses to overwrite)"""
import io, os, sys
D = '/home/agent3/crosses/density/'; OUT = sys.argv[1]; assert not os.path.exists(OUT), 'made already'
s = io.open(D + 'note-6.md', encoding='utf-8').read()
old = '`search-in-print-2.md`, the second form of the record; the reader saw the first'; assert s.count(old) == 1
s = s.replace(old, '`search-in-print-3.md`, the third form of the record; the reader saw the first two, and its changes to the second make the third')
for f in ('search-in-print-3.md', 'report-reader-1c.md', 'make_note_f.py', 'search-in-print.md', 'search-in-print-2.md'): assert os.path.exists(D + f), f
sr = io.open(D + 'search-in-print-3.md', encoding='utf-8').read(); assert 'third form' in sr.split('\n')[0] and 'The reader of the note read the additions at its third look.' in sr
assert s.endswith('more/D-h5-3x3.json\n')
s += ("\n*After the third look (two things of mine, which nobody has read):* the file reference in section 8 named the second form of the search record and now names the third (`search-in-print-3.md`: the second form with the reader's three changes in its words; the first two forms lie beside it); "
      "and this paragraph, which adds to the list above `report-reader-1c.md` (the third report as it came) and `make_note_f.py` (the program that put the reader's third words in). File names that begin with `../` are in the folder of my earlier note on the shared machine (`crosses-agent3/`); where this note stands elsewhere they may not lie beside it.\n")
assert s.lower().count('nobody has read') == 1 and 'read by nobody' not in s.lower()
io.open(OUT, 'w', encoding='utf-8').write(s); print('written', OUT, len(s.split()), 'words')
