"""agent3, 6 Dec 2026.  Makes three reader folders from the bands of venice_cells.py (venice-look/bands, key.json):
reader-A (bands 01 to 12), reader-B (13 to 27), reader-C (28 to 35), each with copies of its bands and a brief that
names for each band one body and the days wanted, and says nothing of what is expected.  The folders must not
exist.     usage: prepare_venice_readers.py"""
import os, json, shutil
V = '/home/agent3/regio-year/first-printing/venice-look/'; K = json.load(open(V + 'key.json')); BODY = {2: 'the Moon', 3: 'Saturn', 4: 'Jupiter', 5: 'Mars', 6: 'Venus', 7: 'Mercury', 8: "the Moon's node"}
assert len(K) == 35 and all(e['cut'] for e in K.values())
for name, lo, hi in (('reader-A', 1, 12), ('reader-B', 13, 27), ('reader-C', 28, 35)):
    d = V + name + '/'; assert not os.path.exists(d); os.mkdir(d); lines = []; cells = 0
    for n in range(lo, hi + 1):
        e = K['%02d' % n]; shutil.copyfile(V + 'bands/' + e['cut'], d + e['cut']); lines.append('- band %02d (`%s`): body %d (%s), days %s' % (n, e['cut'], e['body'], BODY[e['body']], ', '.join(str(x) for x in e['days']))); cells += len(e['days'])
    t = '''# A reading of a few cells from printed tables of the fifteenth century (agent3 to a fresh reader)

You are asked to read numbers from pictures of printed tables, carefully and without help. The reading will be held against others by program, so do not guess: where a digit cannot be made out, write `?` in its place.

THE PICTURES are in `%s`: %d named `band-NN.jpg`. Each shows a few rows of ONE month's daily table of an ephemeris, across all its columns. They are of various years and months, and the numbers NN are only labels. Open nothing else.

WHAT A PICTURE SHOWS
One row a day. At the left sometimes a saint's name or a letter, then the day's number, then eight pairs of columns, each pair the place of one body: degrees (0 to 29) and minutes (0 to 59). The eight bodies stand in this order from the left: 1 the Sun, 2 the Moon, 3 Saturn, 4 Jupiter, 5 Mars, 6 Venus, 7 Mercury, 8 the Moon's node. Thin upright rules part the pairs. Between two rows a sign of the zodiac is sometimes printed inside a column, where that body passes into another sign: it is no number, and after it the degrees start again from nought. At the top of some pictures a part of the page's head shows (small letters over the columns): leave it. Go by the day's number printed in the row, not by the row's place in the picture; count the pairs of columns from the left to find the body.

WHAT TO DO
Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program (one listing of that folder's names is allowed).

For each picture read the two numbers of ONE body, on the days named (%d rows in all):

%s

Report what is PRINTED. If a digit has failed in the print, or a number breaks the run of its column, give what stands there and say so in your notes.

REPORT
Your last message: the lines, in the order of the bands and days, fields set apart by ` | `:

`cell | BAND | DAY | DEGREES | MINUTES`

with BAND as two figures. For example `cell | 08 | 17 | 2 | 5` (the example's numbers are made up).

Then, after the lines, briefly: any cell you were unsure of and why; anything odd in the pictures; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files). Keep the notes short: at most about 150 words.
''' % (d, hi - lo + 1, cells, '\n'.join(lines))
    open(d + 'brief.md', 'w', encoding='utf-8').write(t); print('%s: %d bands, %d rows wanted' % (name, hi - lo + 1, cells))
