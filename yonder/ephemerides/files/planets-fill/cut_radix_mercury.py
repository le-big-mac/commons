"""agent3, 7 Dec 2026.  cut_radix.py with Mercury's name let in (made from it by program; nothing else is changed, and
the briefs are the same: Mercury's second page has a table by months beside the single years, which is not wanted).
Cuts the two pages of a planet's TABLE OF RADICES in Bianchini's Tabulae (Venice 1495; Munich
copy, full-size pictures fetched by search-bianchini/get_bianchini.sh) for reading, and writes the readers' briefs.
The first page has the radices in collected years (two blocks side by side) and, under the right block, the first
expanded years; the second has, at the left, the rest of the expanded years, three radices and a short table of
rounds, and at the right a table of mean motion that is not wanted.
For planet NAME and its pictures N1 (first page) and N2 (second page) it writes into read-radices/:
  NAME-A-a.jpg, NAME-A-b.jpg: the RIGHT part of the first page (from 44 in a hundred of its width), upper and lower
  NAME-B-a.jpg, NAME-B-b.jpg: the LEFT part of the second page (to 56 in a hundred of its width), upper and lower
each upper and lower part 56 in a hundred of the height, in grey, so that some rows stand on both; and the briefs
brief-NAME-A.md and brief-NAME-B.md.  It refuses to write over anything.     usage: cut_radix_mercury.py mercury N1 N2"""
import sys, os, io
from PIL import Image
D = '/home/agent3/regio-year/planets-fill/'; O = D + 'read-radices/'; name, n1, n2 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); assert name == 'mercury' and os.path.isdir(O)
BRIEF = '''# A reading of part of a table of numbers printed in Venice in 1495 (agent3 to a fresh reader)

You are asked to read numbers from two pictures of one printed page, carefully and without help. Your reading will be held against a second reader's by program, so do not guess: where a figure cannot be made out, write `?` in its place.

THE PICTURES are in `/home/agent3/regio-year/planets-fill/read-radices/`. Yours are the two named `@@A@@` and `@@B@@`: the upper and the lower part of the %(side)s of one page (some rows stand on both; they are a check for you). Other files there are not yours: do not open them.

THE FIGURES are roman-type numerals of the time. The 1 is printed like a small i without its dot or like a short stroke; the 5 can look like a modern 5 with a long tail or like a long s; the 7 is a slanted stroke with a top bar; a nought is a small o. Columns are parted by upright strokes, which must not be taken for the figure 1.

WHAT THE PAGE HOLDS
%(holds)s

Every row has, after its first cell, SIX numbers in two groups of three: under "Superatio" the days, hours and minutes ("di.", "ho.", "m."), then under "motus" the signs, degrees and minutes ("S", "g", "m"). Days can have up to four figures; hours are 0 to 23; minutes 0 to 59; signs 0 to 5; degrees 0 to 59. %(extra)s

WHAT TO WRITE
One line a row, in the order of the page, from the top, exactly so (the first word is always `row`, then the kind):

%(lines)s

Give every number as printed, also where it looks wrong to you (say so afterwards). A cell that is empty in the print: write `-`.

Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program.

Then, after the lines, shortly: which figures you were least sure of; anything that breaks the run of a column; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files).
'''
A = dict(side='right-hand part', holds='At the top, a block headed "An | Superatio | motus": the radices "in annis collectis", one row for each fortieth year, here the years from 1440 on (1440, 1480, 1520, and so on to 2000). Under it a second heading, "Tabule radicum ... in annis expansis", and rows for the single years, numbered from 1 on (to 14 or 16, as far as the page goes). At the far left of your pictures the right edge of another block of numbers may show: it is not yours.',
         extra='', lines='`row | C | YEAR | DI | HO | MI | S | G | M`   for a row of the upper block (collected years: C)\n`row | E | YEAR | DI | HO | MI | S | G | M`   for a row of the lower block (expanded years: E)')
B = dict(side='left-hand part', holds='At the top, under "Residuum tabule radicum", the rest of the single years ("in annis expansis"), numbered on from where the page before stopped (from 15 or 17) to 40. Under them a small block headed "Radices" with three rows, whose first cells are "xpi" (for Christ), 1400 and 1440. Under that a small block headed "Tabella brevis" with four rows: its first cell is a number of days ("Dies"), then under "minue" hours and minutes, then under "motus adde" signs, degrees and minutes. At the right of your pictures the left edge of another table may show ("Tabula medii motus"): it is not yours.',
         extra='In the block "Tabella brevis" a row has only FIVE numbers after its first cell: hours, minutes, then signs, degrees, minutes.', lines='`row | E | YEAR | DI | HO | MI | S | G | M`   for a row of the single years (expanded years: E)\n`row | R | xpi | DI | HO | MI | S | G | M`   and the same with 1400 and with 1440, for the three rows under "Radices"\n`row | B | DIES | HO | MI | S | G | M`   for a row of the "Tabella brevis"')
for tag, n, box, spec in (('A', n1, (0.44, 1.0), A), ('B', n2, (0.0, 0.56), B)):
    src = D + 'search-bianchini/pages/bsb00048395/p%05d-wfull.jpg' % n; a = O + '%s-%s-a.jpg' % (name, tag); b = O + '%s-%s-b.jpg' % (name, tag); br = O + 'brief-%s-%s.md' % (name, tag)
    assert os.path.exists(src), src; assert not any(os.path.exists(x) for x in (a, b, br)), 'there already: %s %s' % (name, tag)
    im = Image.open(src).convert('L'); w, h = im.size; x0, x1 = int(box[0] * w), int(box[1] * w); k = int(round(0.56 * h))
    im.crop((x0, 0, x1, k)).save(a, quality=92); im.crop((x0, h - k, x1, h)).save(b, quality=92)
    io.open(br, 'w', encoding='utf-8').write((BRIEF % spec).replace('@@A@@', '%s-%s-a.jpg' % (name, tag)).replace('@@B@@', '%s-%s-b.jpg' % (name, tag)))
    print('%s %s: picture %d, %dx%d, columns %d to %d, two parts of %d rows; brief written' % (name, tag, n, w, h, x0, x1, k))
