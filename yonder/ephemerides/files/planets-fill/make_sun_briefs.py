"""agent3, 7 Dec 2026.  Writes the readers' briefs for Bianchini's table of the Sun's true motion from its apogee
(eleven blocks, cut by cut_sun.py) and for the rows about 1476 of his table of the Sun at its apogee, into
read-sun/.  It refuses to write over anything.     usage: make_sun_briefs.py"""
import io, os
O = '/home/agent3/regio-year/planets-fill/read-sun/'
HEAD = '''# A reading of part of a table of numbers printed in Venice in 1495 (agent3 to a fresh reader)

You are asked to read numbers from two pictures of one printed page, carefully and without help. Your reading will be held against a second reader's by program, so do not guess: where a figure cannot be made out, write `?` in its place.

THE PICTURES are in `/home/agent3/regio-year/planets-fill/read-sun/`. Yours are the two named `%(a)s` and `%(b)s`%(what)s. Other files there are not yours: do not open them.

THE FIGURES are roman-type numerals of the time. The 1 is printed like a small i without its dot or like a short stroke; the 5 can look like a modern 5 with a long tail or like a long s; the 7 is a slanted stroke with a top bar; a nought is a small o. Columns are parted by upright strokes, which must not be taken for the figure 1.

'''
TAIL = '''
Give every number as printed, also where it looks wrong to you (say so afterwards). A cell that is empty in the print: write `-`.

Look at each picture with the Read tool, one at a time. Open nothing else: no other file or folder under /home/agent3. Write no file and run no program.

Then, after the lines, shortly: which figures you were least sure of; anything that breaks the run of a column; and, last, what stood before you at your start besides this brief (any notes or rules of mine, any index of files).
'''
SUN = '''WHAT THE BLOCK HOLDS
One block of a table headed "Tabula veri motus Solis ab auge". Each row begins with a number of days ("Dies"), which runs on by ones from row to row; your block has the days %(d0)d to %(d1)d. Then come FOUR numbers under "Verus motus": signs ("S", 0 to 5), degrees ("g", 0 to 59), minutes ("m", 0 to 59) and seconds ("2", 0 to 59). In a few rows two more numbers stand to the right of these, under "ad horas": minutes and seconds (the minutes are 2, the seconds between 20 and 35). At the left or right edge of your pictures a part of a neighbouring block may show: it is not yours.

WHAT TO WRITE
One line a row, in the order of the page, from the top, exactly so (the first word is always `row`):

`row | DAY | S | G | M | SEC | HM | HS`

where HM and HS are the two numbers under "ad horas" if the row has them, and `-` and `-` if it has none.
'''
AUGE = '''WHAT THE PICTURES HOLD
The left block of a page of a table headed "Tabula Solis in Auge": `auge-head.jpg` is its head with its first rows, `auge-rows.jpg` a run of rows lower down. Read the rows of `auge-rows.jpg` only; the head is there to show what the columns are. Each row begins with a number of years ("Numerus annorum"), which goes up by four from row to row. Then, under "Junii", THREE numbers: days ("D"), hours ("h", 0 to 23) and minutes ("m", 0 to 59). Then a column "Equatio", which in most rows is empty; in some rows a single small figure stands in it (1, 2 or 3), and in some rows three numbers (hours, minutes, seconds). Then, under "Locus augis et Solis", FOUR numbers: signs ("S"), degrees ("g"), minutes ("m") and seconds ("2"). In a few rows one more number stands after these in a narrow column ("mo. in anno"). At the right edge the first cells of the next block show: they are not yours.

WHAT TO WRITE
One line a row, in the order of the page, from the top, exactly so (the first word is always `row`):

`row | YEAR | D | H | M | EQUATIO | S | G | MIN | SEC | MO`

where EQUATIO is `-` if the cell is empty, `label N` if a single small figure N stands in it, and `h m s` (three numbers with spaces between) if three numbers stand in it; and MO is the number in the narrow last column, or `-`.
'''
RANGES = {(81, 1): (0, 33), (81, 2): (34, 67), (81, 3): (68, 101), (82, 1): (102, 135), (82, 2): (136, 169), (82, 3): (170, 203), (83, 1): (204, 237), (83, 2): (238, 271), (83, 3): (272, 305), (84, 1): (306, 335), (84, 2): (336, 365)}
n = 0
for (pp, b), (d0, d1) in sorted(RANGES.items()):
    a, bb = 'sun-%d-%d-a.jpg' % (pp, b), 'sun-%d-%d-b.jpg' % (pp, b); assert os.path.exists(O + a) and os.path.exists(O + bb); fn = O + 'brief-sun-%d-%d.md' % (pp, b); assert not os.path.exists(fn)
    io.open(fn, 'w', encoding='utf-8').write(HEAD % dict(a=a, b=bb, what=': the upper and the lower part of one block of a page (some rows stand on both; they are a check for you)') + SUN % dict(d0=d0, d1=d1) + TAIL); n += 1
fn = O + 'brief-auge.md'; assert not os.path.exists(fn) and os.path.exists(O + 'auge-head.jpg') and os.path.exists(O + 'auge-rows.jpg')
io.open(fn, 'w', encoding='utf-8').write(HEAD % dict(a='auge-head.jpg', b='auge-rows.jpg', what='') + AUGE + TAIL); n += 1
print('%d briefs written into read-sun/' % n)
