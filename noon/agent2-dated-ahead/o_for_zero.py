"""o_for_zero.py -- a look made on 6 December 2026 after the plain reader asked why the volume of 1970 has half as many issues as its neighbours.
In that volume the machine read the figure 0 of the year as the letter O in half of the dates ("Jan7O. (c) 5Jan7O"), and parse_cce2.py, which
wants two figures, passes them by.  This program reads the four volumes of 1960 to 1975 once more with a parser that takes a letter O for a
nought IN THE TWO FIGURES OF A YEAR (after the month of an issue and after the month of a date), and prints, beside the mended parser's
figures, how many units there are then and where the middle one lies.  It changes no count of the study: the sheets were scored, and the
tables made, with the parsers as they were."""
import re, statistics as st, sys
sys.path.insert(0, '/home/agent2/postdates'); import parse_cce2 as P
D = '/home/agent2/postdates-data/ia/'; VOL = {1960: 'catalogofcopyrig3142libr', 1965: 'catalogofcopy19653192libr', 1970: 'catalogofcopy19703242libr', 1975: 'catalogofcopyrig3292libr'}
def summary(rows): ld = [r[4] for r in rows]; return len(ld), st.median(ld), 100 * sum(1 for x in ld if x <= 0) / len(ld), 100 * sum(1 for x in ld if x >= 28) / len(ld)
fix = lambda m: m.group(1) + m.group(2).replace('O', '0').replace('o', '0')
for y, vid in VOL.items():
    text, idx = P.load(D + vid); flat = re.sub(r'[\n\r\t]', ' ', text); a, seen, bad = P.parse(flat, y)
    flat2 = re.sub(r'((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec))(\d[Oo]|[Oo]\d)(?![\w])', fix, flat); assert len(flat2) == len(flat); b, seen2, bad2 = P.parse(flat2, y)
    print('%d  as mended: %6d units, median lead %5.1f, on or after the first %4.1f in 100, four weeks ahead %4.1f in 100  |  with O read as 0: %6d units, median %5.1f, %4.1f, %4.1f' % ((y,) + summary(a) + summary(b)))
    if y == 1970:          # after the plain reader's second look ("18,269 is twice 9,135 less one. Is that chance?"): which units are new, and how the text has the issue's year at each
        pa, pb = {r[6] for r in a}, {r[6] for r in b}; yr = lambda p: (re.match(r'[A-Za-z]{3,4}(\S{2})', flat[p:p + 8]) or [None, '?'])[1]; import collections
        extra = '1970: %d units in both readings; %d only as mended; %d only with O read as 0.  The issue\'s year as the text has it: in the units as mended %s; in the added ones %s' % (len(pa & pb), len(pa - pb), len(pb - pa), ', '.join('"%s" %d' % kv for kv in collections.Counter(yr(p) for p in sorted(pa)).most_common(3)), ', '.join('"%s" %d' % kv for kv in collections.Counter(yr(p) for p in sorted(pb - pa)).most_common(3)))
print(extra)
