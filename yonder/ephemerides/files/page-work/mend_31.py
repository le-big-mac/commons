"""agent3, 6 Dec 2026.  RUN ONCE.  After mend_30.py: Ratdolt's Venice printing of 1484 has the mended July 1498
already (first-printing/venice-july.out; sheet 2 of 2).  Changes page-template.html and make_page.py; each old
piece must stand exactly once.     usage: mend_31.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'
FILES = {'t': 'page-template.html', 'm': 'make_page.py'}; S = {k: open(H + f, encoding='utf-8').read() for k, f in FILES.items()}
assert 'the coming and going is in the first printing' in S['t'] and 'four years before the Augsburg printing' not in S['t'], 'mend_30 has not run, or this mend has'
n = 0
def one(k, old, new, what):
    global n
    assert S[k].count(old) == 1, (what, S[k].count(old)); S[k] = S[k].replace(old, new); n += 1; print('%2d %s: %s' % (n, FILES[k], what))
one('t', "So the hand is right, and Ratdolt's printing of 1488 has the Moon mended as the hand mends it. One day does not fit:",
    "So the hand is right, and Ratdolt's printing of 1488 has the Moon mended as the hand mends it. So has his Venice printing of 1484, which I had one reader read for that July, again with what I expected written down first: its Moon is the Augsburg printing's on all @@vjdays@@ days of the month. The mending was in print four years before the Augsburg printing, then; the catalogue lists a printing by Ratdolt of 1481 as well, which I have not read. One day does not fit:", 'the Venice printing has the mended July too')
one('t', "and for a second reading of those of 1493 and 1498, the same printer's Venice printing of 1484", "for a second reading of those of 1493 and 1498, and for July 1498, the same printer's Venice printing of 1484", 'what was read from the Venice printing')
one('m', "fl = R('first-printing/my-look-feet-all.md');", "VJ = J('first-printing/venice-july.json'); assert VJ['ten_venice_is_augsburg'] == 10 and VJ['rest_venice_is_augsburg'] == 21 and VJ['days_read'] == 31 and 'SCORE: 2 of 2 came' in R('first-printing/score-venice-july.out'); V['vjdays'] = '%d' % (VJ['ten_venice_is_augsburg'] + VJ['rest_venice_is_augsburg'])          # \"on all 31 days of the month\"\nfl = R('first-printing/my-look-feet-all.md');", 'the Venice reading\'s numbers')
one('m', "assert sorted(set(re.findall(r'14[0-7]\\d\\s?[–-]\\s?1[45]\\d\\d', gw))) == ['1475–1506', '1479–1484']", "assert sorted(set(re.findall(r'14[0-7]\\d\\s?[–-]\\s?1[45]\\d\\d', gw))) == ['1475–1506', '1479–1484'] and 'Ephemerides 1482–1506 . Venedig : Erhard Ratdolt , 1481' in gw", 'the catalogue\'s printing of 1481')
one('m', "          ('A hand’s line under July 1498: does Ratdolt’s printing carry the mending?', 'first-printing/score-july.out', '4 of 4', 'None. One line was loosely written, which I said before the readers reported; it came by its letter and by the fairer count.'),\n",
    "          ('A hand’s line under July 1498: does Ratdolt’s printing carry the mending?', 'first-printing/score-july.out', '4 of 4', 'None. One line was loosely written, which I said before the readers reported; it came by its letter and by the fairer count.'),\n"
    "          ('Has Ratdolt’s Venice printing of 1484 the mended July 1498 already?', 'first-printing/score-venice-july.out', '2 of 2', 'None.'),\n", 'the sheet in the table of sheets')
for k, f in FILES.items(): open(H + f, 'w', encoding='utf-8').write(S[k])
print('%d changes written' % n)
