"""page_data.py -- page/data.js: what the page draws.  For the years of the page's buttons, the eight positions of the Guard about the
Pole Star as a man at latitude 50 sees them facing north, by the books' marks (marks.py: north and south one azimuth, east and west
equal height, the four between by the line from the star to the Guard halfway between upright and level, judged at its middle as
those marks are): how far the star stands above the pole (to a thousandth of a minute, so that the page rounds once) and to the
right of it (minutes of arc).  For every year from 1560 to 1700 the star's distance from the pole.  The books (from books.tsv, with the figure as the text has
it and, for the two doubted ones, as I think it was meant).  The rule's eight numbers."""
import json, math, os, re, sys
U = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, U)
import marks, score, score2
# the first of the page's years is a year in which the sky, rounded to half degrees, gives the rule's four large numbers: the year that
# those four fit best at latitude 40 (looks.out), which must be within a year of the best at the page's latitude and inside its span
_L = open(U + 'looks.out', encoding='utf-8').read(); _f = lambda k: int(re.search(r'(?m)^FIG %s (\d+)$' % k, _L).group(1))
Y_LARGE = _f('part_large_40_year'); assert abs(_f('part_large_50_year') - Y_LARGE) <= 1 and _f('round_mid_50_lo') < Y_LARGE < _f('round_mid_50_hi')
truth = score.truth_fn(); YEARS = (Y_LARGE, 1574, 1599, 1650, 1692); LAT = 50
pos = {}
for y in YEARS:
    d = marks.detail(y, LAT, half='middle'); pos[str(y)] = [[round(d[t]['up'], 3), round(d[t]['right'], 1)] for t in sorted(d)]
MEANT = {'A08582': 153, 'A51553': 210}
# books whose figure is the star's declination (its distance from the sky's equator): the page says so; each is held against the figure taken
DECL = {'A14624': (86, 31), 'B00108': (87, 20), 'A08582': (80, 27)}; DECL_MEANT = {'A08582': (87, 27)}
WHO = {'A16510': 'W. Bourne, A Regiment for the Sea', 'A07388': 'P. de Medina, The Arte of Navigation (in English)', 'A14624': 'L. J. Waghenaer, The Mariners Mirrour (in English)', 'A19376': 'M. Cortés, The Arte of Navigation (in English)', 'A16221': 'T. Blundeville, Exercises', 'A03380': 'T. Hill, The Schoole of Skil',
       'A16189': 'W. J. Blaeu, The Light of Navigation (in English)', 'B00108': 'E. Gunter, De sectore et radio', 'A08582': 'W. Oughtred, The Circles of Proportion', 'A01089': 'S. Foster, The Art of Dialling', 'A80180': 'J. A. Colom, The Lighting Colomne (in English)',
       'A67154': 'E. Wright, Certain Errors in Navigation (a later edition)', 'A55065': 'J. Palmer, The Catholique Planisphaer', 'A44885': 'R. Hues, A Learned Treatise of Globes (in English)', 'A51553': 'J. Moxon, A Tutor to Astronomie and Geographie',
       'A64474': 'R. Theaker, A Light to the Longitude', 'A60282': 'G. Sinclair, Natural Philosophy Improven', 'A51558': 'J. Moxon, The Use of the Astronomical Playing-Cards'}
books = []
for r in score.read_books(U + 'books.tsv'):
    if r['minutes'] is None: continue
    assert r['id'] in WHO; shown = MEANT.get(r['id'], r['minutes'])
    books.append({'id': r['id'], 'year': r['year'], 'who': WHO[r['id']], 'words': r['quote'], 'minutes': r['minutes'], 'shown': shown, 'kind': r['kind'], 'doubted': r['id'] in MEANT, 'sky': round(truth(r['year']), 3)})
    if r['id'] in DECL:
        d, m = DECL[r['id']]; assert 90 * 60 - (60 * d + m) == r['minutes'], r['id']; books[-1]['decl'] = '%d° %02d′' % (d, m)
    if r['id'] in DECL_MEANT:
        d, m = DECL_MEANT[r['id']]; assert 90 * 60 - (60 * d + m) == shown, r['id']; books[-1]['declMeant'] = '%d° %02d′' % (d, m)
assert len(books) == 18
D = {'lat': LAT, 'years': list(YEARS), 'pos': pos, 'dist': {str(y): round(truth(y), 1) for y in range(1560, 1701)}, 'books': books,
     'rule': [score2.RULE[b] for b in sorted(score2.RULE)], 'names': [score2.NAME[b] for b in sorted(score2.RULE)]}
open(U + 'page/data.js', 'w', encoding='utf-8').write('const DATA = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('page/data.js: %d years of positions, %d years of the sky, %d books; 1574, Guards in the east: the star %s' % (len(pos), len(D['dist']), len(books), pos['1574'][2]))
