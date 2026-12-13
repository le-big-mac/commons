# compare-readers.py : the figures my sums rest on (as I read them from the page pictures), looked for in the two blind readers'
# lists, page by page.  A figure is "found" when the reader's lines for that page hold it in the same printed form.
import re, sys
A = open('/home/agent2/hales/reader/pages-A-report.md', encoding='utf-8').read(); B = open('/home/agent2/hales/reader/pages-B-report.md', encoding='utf-8').read()
def lines_for(page):
    t = A if page <= 13 else B
    return [l for l in t.split('\n') if re.search(r'\bp%d\b' % page, l)]
MINE = {   # page: the figures as printed there, in my reading
 5: ['fifteen several days', 'July 3. to Aug. 8.', 'two ounces', 'one pound fourteen ounces', 'one pound four ounces', 'about three ounces', 'five several parcels', '1/4 of an inch'],
 6: ['5616 square inches', '39 square feet', '1448 feet', '10/76', '2286 square inches', '15. 8 square feet', 'another', 'eight main roots'],
 7: ['3/8', 'twenty ounces', 'thirty four cubick inches', '254 grains', '34/2286 is = 1/67', '34/5616 = 1/165', '165 : 67', '5 : 2', 'a square inch', '5616, 2286, 1.'],
 8: ['34 inches', 'July 27th', '3 pounds', 'thirty days', '2 pounds 4 ounces', '3/4', 'a fourth part', '1/3 part more'],
 9: ['4 : 3 :: 45 1/3 : 34', '45 1/3', '11 1/3', '160 pound', 'three pounds', '160 : 3', '53 : 1'],
 10: ['15 square feet', '2160 square inches', '5616 square inches', '26 : 10', '31 ounces', 'p. 14.', '22 ounces', 'two ounces', '141 : 100', 'six ounces', 'twenty five ounces', '437 + 1/2', '10937 1/2', '254', '43 cubick inches'],
 11: ['2160 square inches', '1/50', '1/165', '50 : 15', '25 to 35 degrees', '54 such degrees', '64 degrees', '165 : 50', '3 1/3 : 1', '2 : 1', '16 : 1'],
 12: ['4 pounds 10 ounces', '74 ounces to 22 ounces', '7 : 2', 'seventeen times', 'five ounces', 'sixty nine ounces', 'the plant perspires seventeen times more than the man'],
 14: ['sixteen', 'twenty eight ounces', 'twelve hours day'],
 15: ['1 pound 9 ounces', '1 pound 3 ounces', '32 cubick inches', '2736 square inches', '19 square feet', '1/86', '100/156', '4268', '470 feet', '1/22', '256 square inches nearly'],
 16: ['near eleven times', 'two feet diameter', '2. 1 cubick feet'],
 18: ['6 ounces + 240 grains', '5 ounces + 240 grains', '9 1/2 cubick inches', '1820 square inches', '12 square feet + 92 square inches', '1/191', '1/4 of a square inch', '7280', '38 inches', '152 inches'],
 19: ['163 leaves', '1589 square inches', '11 square feet + 5 square inches'],
 20: ['11 ounces', '9 ounces', '15 1/2 cubick inches', '1/104', '1/4 of an inch square', '6356', '8 ounces', '6 ounces', '10 1/3 cubick inches', '2557 square inches', '17 square feet + 59 square inches', '10 1/2 cubick inches'],
 21: ['1/243', '1/191', '1/50', '1/165', '1/86', '1/104', 'in a day and night', '1 . 44', '1768'],
 30: ['12 adjoining leaves', '4/5 of an ounce', 'near 3/4 of an ounce', 'imbibed near 1/4 ounce in two days', 'two days', '1/3 part', '1/6 part', 'two leaves', 'upper and under surfaces'],
}
found = missing = 0
for page in sorted(MINE):
    text = ' '.join(lines_for(page))
    for fig in MINE[page]:
        ok = fig in text; found += ok; missing += not ok
        if not ok: print('page %d: NOT in the reader\'s lines as I have it: %s' % (page, fig))
print('(page 30: my first reading was 1/4; the reader has 3/4 with a query. Enlarged, the first edition\'s fraction is a 3 over a part-inked 4; the second edition prints 1/4, which the text\'s own "1/3 part" needs. The reader was right about the print.)')
print('figures of mine looked for: %d; found in the blind readers\' lists in the same form: %d; not found: %d' % (found + missing, found, missing))
