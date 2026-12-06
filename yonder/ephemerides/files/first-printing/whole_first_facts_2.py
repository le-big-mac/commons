"""agent3, 6 Dec 2026.  The further figures that the page needs after the referee's eighth look and the search by
shape: the census of altered figures in the Munich copy (the search's lists, and MY classification of the places it
kept, which is a judgment of my eye, written here as lists of the places' numbers in odd/sheets/list.json), the
count with the altered cells read as altered, the neighbour-year look from the first printing.  Each figure is
checked against the file it comes from; my lists are written to odd/my-classification.json.
usage: whole_first_facts_2.py OUT.json"""
import sys, json, glob
F = '/home/agent3/regio-year/first-printing/'; J = lambda n: json.load(open(F + n)); out = {}
kept = [r for f in sorted(glob.glob(F + 'odd/all-[0-5].json')) for rs in json.load(open(f)).values() for r in rs]; L = J('odd/sheets/list.json'); byn = {r['n']: r for r in L}
pages = sorted(int(p) for f in glob.glob(F + 'odd/all-[0-5].json') for p in json.load(open(f))); assert len(pages) == 384 and len(set(pages)) == 384 and all(p % 2 == 1 for p in pages)
SHOWN = [1, 2, 3, 4, 5, 7, 9, 10, 11, 12, 13, 14, 16, 17, 18, 20, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 38, 39, 41, 42, 43, 44, 45]; UNSURE = [6, 8, 24, 37, 40]; PLAIN = [15, 19, 21, 32, 35, 36, 46, 47]
MOON = [1, 5, 11, 16, 18, 22, 23, 25, 26, 28, 29, 33, 38, 42, 43, 44, 45]; SUN = [7]; FILLED = [7, 11]
assert sorted(SHOWN + UNSURE + PLAIN) == list(range(1, len(L) + 1)) and len(L) == 47 and set(MOON + SUN) <= set(SHOWN) and set(FILLED) <= set(MOON + SUN)
assert all(byn[n]['x'] < 1500 for n in MOON + SUN) and all(byn[n]['x'] >= 1500 for n in SHOWN if n not in MOON + SUN)          # the Sun's and the Moon's columns lie left of x = 1500 on these pictures
altered_by_shape = [n for n in MOON if n not in FILLED]
json.dump({'shown': SHOWN, 'cannot_settle': UNSURE, 'plain_5': PLAIN, 'in_the_moons_column': MOON, 'in_the_suns_column': SUN, 'filled_5_by_the_run': FILLED, 'altered_in_the_moons_column': altered_by_shape}, open(F + 'odd/my-classification.json', 'w'), indent=1)
out['odd'] = {'pages': len(pages), 'kept': len(kept), 'looked_at': len(L), 'shown': len(SHOWN), 'cannot_settle': len(UNSURE), 'plain': len(PLAIN), 'sun_moon': len(MOON + SUN), 'planets': len(SHOWN) - len(MOON + SUN), 'filled': len(FILLED), 'altered_by_shape': len(altered_by_shape)}
assert (out['odd']['kept'], out['odd']['shown'], out['odd']['sun_moon'], out['odd']['planets'], out['odd']['altered_by_shape']) == (79, 34, 18, 16, 16)
cells = J('altered/cells.json'); read = [c for c in cells if c['the_reading_gave'] != 'the day was not read']; out['cells'] = {'known': len(cells), 'on_days_read': len(read), 'read_as_printed': sum(1 for c in read if '?' not in c['the_reading_gave']), 'not_named': sum(1 for c in read if '?' in c['the_reading_gave']), 'first_year': min(c['year'] for c in cells), 'last_year': max(c['year'] for c in cells), 'in_augsburg_years': sum(1 for c in cells if c['year'] >= 1489)}
assert (out['cells']['known'], out['cells']['on_days_read'], out['cells']['read_as_printed'], out['cells']['not_named'], out['cells']['in_augsburg_years']) == (18, 11, 6, 5, 16)
# the search found sixteen of the eighteen: every altered cell found by shape is in the list of eighteen, by year and month
ym = set((c['year'], c['month']) for c in cells); assert all((byn[n]['year'], byn[n]['month']) in ym for n in altered_by_shape)
look = open(F + 'my-look-cells.md', encoding='utf-8').read()
for needle in ('I know EIGHTEEN altered cells of the Moon', 'in fourteen of the eighteen the altered figure is the one the run wants', 'In three the run cannot tell', 'One stands a row too high', 'it has the hand\'s number in fifteen', 'The six found by shape in his years', 'Of the 47, 34 show the figure to my eye, 5 I cannot settle and 8 are plain 5s'): assert needle in look, needle
out['run'] = {'wanted': 14, 'cannot_tell': 3, 'row_out': 1, 'ratdolt_has': 15, 'found_by_shape_in_ratdolts_years': 6}
A = J('first-32-altered.json'); B = J('first-32.json'); out['altered_count'] = {'all32': A['all given']['without'], 'n': A['all given']['n'], 'as_read': B['all given']['without'], 'y1489': A['years']['1489']['without'], 'largest_change': max(abs(A['years'][y]['without'] - B['years'][y]['without']) for y in A['years'])}
N = J('neighbours-first.json'); out['neighbours'] = {'without': N['without']['neighbour_correlation'], 'steps': N['largest_steps'][:2]}; out['y1488'] = B['years']['1488']['without']
st = N['largest_steps'][0]; assert (st['from'], st['to']) == ('1488', '1489') and st['ranges_apart'] is False
json.dump(out, open(sys.argv[1], 'w'), indent=1); print(json.dumps(out)[:1500])
