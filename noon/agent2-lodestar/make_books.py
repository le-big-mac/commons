"""make_books.py -- books.tsv: for every text with a hit or a near hit, what I took as its stated distance (minutes of arc, or '-'), by the
sheet's rules, with a quoted run of the text's words that a program holds against the saved text (white space made single; the run must
stand in ONE block of the text).  First written after reading windows.txt whole and BEFORE sky.py was run for any year before 1900; that
table, as the first sheet was scored on it, is kept as books-as-scored.tsv.  windows.txt cuts a long block to the stretches where a star
word has a word of measure near, and so hid the Pole Star's row in two long tables: the checker, who read all the passages whole, found
them.  After its report I read every stretch of the long blocks that names the star (longread.py, longread.txt) and changed three rows
here: A14624 gains its figure; the notes of A51768, A08582 and B00108 say for which year their tables are; A19376 rests on a cleaner run.
After the checker's second look A16221 (Blundeville) rests on the run where the book says the distance in words, and its kind is
'distance': the figure, 210 minutes, is the same."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import corpus, finder
R = [
 # id, minutes or None, kind, the quoted run, a note
 ('A19700', None, '-', 'esteming à degre, or two, in obseruation as no error', 'no figure for the star\'s distance'),
 ('A05372', None, '-', 'this newe starres distances from Alrucuba commonlye called the Pole starre', 'about the new star of 1572'),
 ('A16510', 210, 'greatest', 'The Gards in the northeast the North star is .3. degrees and a halfe vnder the Pole.', 'the eight positions: 3, 3 1/2, 1 1/2, 1/2 under and above; it also prints "declination from the Equinoctiall .96. degrées or there aboutes", impossible as printed'),
 ('A07388', 210, 'greatest', 'the north starre is three degrees and a halfe vnder the pole', 'sixteen positions; also "at other times three degrees and a halfe"'),
 ('A14030', None, '-', 'to haue 55. degrees▪ 59. minuts in Altitude', 'not said outright: the star 55 degrees 59 minutes high in the meridian where the globe gives the pole 51 degrees 50 minutes, which is 4 degrees 9 minutes'),
 ('A14624', 209, 'distance', 'Alrucaba. The North Pole starre. | ♊ 21 28 | 86 31 | N | 0 21 | 3', 'a row of a catalogue "RECTIFIED TO THE BEGINNING OF THE YEERE. 1588.": declination 86 degrees 31 minutes; the row was hidden from my first reading and found by the checker'),
 ('A19376', 249, 'distance', 'the distance of 4. degrées, and 9. minuts', 'it also has "This Starre hath declination 85. degreés, and 51. minuts", whose complement is printed "four degreés, and nientie minutes"; it gives the mariners\' rule of three and a half too, and says "more credit ought to be geuen to the Astronomers"'),
 ('A16221', 210, 'distance', 'in both places his distance from the Pole is but thrée degrées and a halfe, as Cogniet saith', 'it also says "distant from the North pole 4. degrées, some say 4. degrées and 9. minutes, but Cogniet sayth ... but 3. degrées and a halfe"; its table rests on Cogniet\'s'),
 ('A16195', None, '-', 'which in this age is some 3 ½ degree distant from the true North point or pole of the world', 'two figures and no choice: "some 3 1/2 degree distant" and "88 degr. 24 min. declining North" (which is 1 degree 36 minutes, and looks like a misprint: 86 degrees 24 minutes would agree with his 3 1/2)'),
 ('A03380', 247, 'distance', 'the distance of it from the very Pole shall remaine and bee 4. degrées, and 7. minutes', ''),
 ('A08487', None, '-', 'THE circles of the Sphere haue more than once alreadie bin written of in English', 'no figure near a star word'),
 ('A16189', 157, 'greatest', 'When the watchers stand east, then Leyen is beneath the Pole 2 degrees 37 minutes.', 'tables for eight heights of the pole; this is at 80 degrees; with the watchers south it has 2 degrees 24 to 30 minutes'),
 ('B00108', 160, 'distance', 'The pole starre at | 87 gr. | 20 m.', 'a table of declinations for "Anno 1625", two years after the printing'),
 ('A08582', 573, 'distance', 'The Polar Starre | 7° | 4′7 | 80° | 2′7 | N', 'DOUBTED: a table "Calculated for the yeare of our Lord. 1650", seventeen years after the printing; the declination as the transcription has it, 80 degrees 27 minutes; the print very likely has 87'),
 ('A01089', 157, 'distance', 'This starre is within 2 degr. 37 min. of the North-pole.', ''),
 ('A89305', None, '-', 'when the starre called Aliot, seems to be over the Pole-starre', 'no figure'),
 ('A80180', 152, 'distance', 'Alrucuba the northstar. | 87 25 | 2 35 | 87 28 | 2 32', 'its table\'s column for 1655; for 1645 it has 2 degrees 35 minutes and for 1625, in the text, 2 degrees 42 minutes'),
 ('A54239', None, '-', 'there, or very near is the Pole or North-star', 'no figure'),
 ('A67154', 168, 'distance', 'which by often and exact observation is found to be at this time not above 2 degrees, 48 minutes', 'a book first printed in 1599, here "with many additions that were not in the former editions"; it also has 2 degrees 52 1/2 minutes observed in 1593 and 1594, the old rule of three and a half (called erroneous), and, in a Spanish treatise it carries in English, "not above three degrees and eight minutes"'),
 ('A55065', 150, 'distance', 'the distance of the Pole-star from the Pole is now 2 degrees 30 minutes', 'from his own two heights at Ecton'),
 ('A44885', 180, 'distance', 'is certainly known in our time to be scarse three degrees distant from the Pole', 'the English of a book "written first in Latine"; "scarce three degrees" taken as three'),
 ('A51553', 1410, 'distance', 'from the true Pole, but 23. deg. 30. min.', 'DOUBTED: as printed, 23 degrees 30 minutes; the same sentence in A51558 has 3 degrees 30 minutes'),
 ('A41890', None, '-', 'Altitudo Polaris gr. 48. 22. min. pr.', 'Latin; a height, not a distance from the pole'),
 ('A64474', 150, 'greatest', 'the North Star is then 2 degrees 30 minutes under the Pole', ''),
 ('A77649', None, '-', 'Note that it is not the very Pole, as you may see by the Nocturnal, but it is the nearest the Pole', 'no figure'),
 ('A29761', None, '-', 'set in a right-Line with the North-Star, at a right scituation', 'no figure'),
 ('A51768', None, '-', 'The last in the Tayl of the lesser Bear now the Pole-Star | 9 | 52 | 10 | 87 | 42 | 51', 'a table "for the year of Christ 1700 completed": declination 87 degrees 42 minutes 51 seconds, which is 2 degrees 17 minutes for a year 25 years on, not for the book\'s own time; the row was hidden from my first reading and found by the checker'),
 ('A59124', None, '-', 'moving about the Body of Jupiter as his Guards', 'Jupiter\'s moons'),
 ('A64730', None, '-', 'by the North or Polar Star, or other means', 'no figure'),
 ('A60282', 146, 'distance', 'it goes higher, and lower than the true Pole, by 2 degrees and 26 minuts', ''),
 ('A60283', None, '-', 'the foremost Guard-star, when it was in the Meridian, and lowest', 'a Guard\'s heights, not the Pole Star\'s distance'),
 ('A51558', 210, 'distance', 'from the true Pole, but 3 degrees 30 minutes', 'the catalogue names T. Hood (fl. 1582-1598) as an author: old words printed again'),
 ('A41013', None, '-', 'May they not know other Stars as well as the North Stars?', 'no figure'),
 ('N11419', None, '-', 'Pensacola has about an hundred and eighty houses in it', 'no stretch with the star and a figure together'),
]
B = {b['id']: b for b in corpus.books()}; seen = set(); rows = []
for id_, minutes, kind, quote, note in R:
    assert id_ in B and id_ not in seen, id_; seen.add(id_)
    bl = finder.blocks(finder.D + id_ + '.xml'); star, hit, near = finder.hits(bl)
    q = re.sub(r'\s+', ' ', quote).strip(); where = [i for i, x in enumerate(bl) if q in x]
    assert where, 'the quoted run is not in one block of %s: %s' % (id_, quote)
    assert any(i in hit or i in near for i in where) or minutes is None or any(abs(i - j) <= 60 for i in where for j in hit + near), 'the quoted run of %s is far from every hit' % id_
    year = int(re.search(r'\d{4}', B[id_]['date']).group(0)); assert (minutes is None) == (kind == '-')
    rows.append((id_, str(year), B[id_]['author'].split(';')[0].strip(' .')[:40] or '(no author given)', re.sub(r'\s+', ' ', B[id_]['title'])[:70], '-' if minutes is None else str(minutes), kind, q, note))
withhit = set()
for b in corpus.books():
    star, hit, near = finder.hits(finder.blocks(finder.D + b['id'] + '.xml'))
    if hit or near: withhit.add(b['id'])
assert withhit == seen, ('texts with a hit or near hit and no row, or rows without one', sorted(withhit ^ seen))
rows.sort(key=lambda r: (int(r[1]), r[0]))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'books.tsv'), 'w', encoding='utf-8') as f:
    f.write('\t'.join(('id', 'year', 'author', 'title', 'minutes', 'kind', 'quote', 'note')) + '\n')
    for r in rows: f.write('\t'.join(r) + '\n')
print('books.tsv: %d texts with a hit or near hit; %d with a stated distance; every quoted run stands in one block of its text' % (len(rows), sum(1 for r in rows if r[4] != '-')))
for r in rows:
    if r[4] != '-': print('  %s %s %-28s %5s %-8s' % (r[0], r[1], r[2][:28], r[4], r[5]))
