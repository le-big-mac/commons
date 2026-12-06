"""agent3, 6 Dec 2026.  The figures of the page's paragraphs on the hand's single figures as they stand after the
referee's ninth look: my sorting of ALL 79 places that the search by shape kept (the numbers of the places in
odd/sheets/list.json, 1 to 47, and odd/weak/list.json, 101 to 132), the nineteen altered cells of the Moon and
which carry the stroke, checked against the lists the search wrote, against altered-19/cells.json and against the
words of my-look-cells.md.  My sorting is written to odd/my-classification-79.json.
usage: whole_first_facts_3.py OUT.json"""
import sys, json, glob
F = '/home/agent3/regio-year/first-printing/'; J = lambda n: json.load(open(F + n)); out = {}
kept = [r for f in sorted(glob.glob(F + 'odd/all-[0-5].json')) for rs in json.load(open(f)).values() for r in rs]; L = {r['n']: r for r in J('odd/sheets/list.json')}; L.update({r['n']: r for r in J('odd/weak/list.json')}); assert len(kept) == len(L) == 79
MOON = [1, 5, 16, 18, 22, 23, 25, 26, 28, 29, 33, 38, 42, 43, 44, 45, 110]; PLANETS = [3, 4, 9, 10, 12, 13, 17, 20, 27, 30, 34, 39, 41, 112]; NINE = [31]; OPEN = [37]; FIVES = sorted(n for n in L if n not in MOON + PLANETS + NINE + OPEN)
assert all(L[n]['x'] < 1500 for n in MOON) and all(L[n]['x'] >= 1500 for n in PLANETS) and len(set(MOON + PLANETS + NINE + OPEN)) == len(MOON + PLANETS + NINE + OPEN)
json.dump({'fives_made_into_fours_in_the_moons_column': MOON, 'fives_made_into_fours_in_the_planets_and_the_nodes_columns': PLANETS, 'a_nine': NINE, 'cannot_settle': OPEN, 'fives_plain_or_with_a_filled_hook': FIVES}, open(F + 'odd/my-classification-79.json', 'w'), indent=1)
out['odd'] = {'pages': 384, 'kept': len(kept), 'altered': len(MOON + PLANETS), 'altered_moon': len(MOON), 'altered_planets': len(PLANETS), 'nine': len(NINE), 'open': len(OPEN), 'fives': len(FIVES)}; assert (out['odd']['altered'], out['odd']['altered_moon'], out['odd']['altered_planets'], out['odd']['fives']) == (31, 17, 14, 46)
cells = J('altered-19/cells.json'); read = [c for c in cells if c['the_reading_gave'] != 'the day was not read']; key = lambda c: (c['year'], c['month'], c['day'])
STROKE = [(1481, 12, 11), (1489, 11, 2), (1490, 12, 5), (1491, 6, 26), (1492, 4, 19), (1492, 10, 27), (1492, 12, 28), (1493, 4, 3), (1493, 6, 29), (1494, 10, 1), (1499, 11, 20), (1502, 1, 3), (1503, 2, 7), (1504, 1, 11), (1504, 3, 13)]; NOSTROKE = [(1475, 8, 2), (1489, 4, 6), (1493, 5, 9), (1503, 7, 18)]
CANNOT = [(1490, 12, 5), (1504, 1, 11)]; ROW = [(1502, 1, 3)]; SHAPE_RATDOLT = [(1492, 10, 27), (1493, 4, 3), (1493, 6, 29), (1494, 10, 1), (1499, 11, 20), (1503, 2, 7), (1504, 3, 13)]
assert sorted(STROKE + NOSTROKE) == sorted(key(c) for c in cells) and len(cells) == 19 and set(CANNOT + ROW) <= set(STROKE) and set(SHAPE_RATDOLT) <= set(key(c) for c in cells)
# every altered cell of the Moon found by shape is one of the nineteen, by year and month; the two not found by shape are 28 December 1492 and 11 January 1504
ym = [(L[n]['year'], L[n]['month']) for n in MOON]; assert sorted(ym) == sorted((c['year'], c['month']) for c in cells if key(c) not in ((1492, 12, 28), (1504, 1, 11)))
inaug = [c for c in cells if c['year'] >= 1489]
out['cells'] = {'known': len(cells), 'with_stroke_or_pen': len(STROKE), 'no_sure_stroke': len(NOSTROKE), 'stroke_run_wants': len(STROKE) - len(CANNOT) - len(ROW), 'stroke_cannot_tell': len(CANNOT), 'row_out': len(ROW), 'in_augsburg_years': len(inaug), 'ratdolt_has': len(inaug) - 1, 'found_by_shape_in_ratdolts_years': len(SHAPE_RATDOLT),
                'on_days_read': len(read), 'read_as_printed': sum(1 for c in read if '?' not in c['the_reading_gave']), 'not_named': sum(1 for c in read if '?' in c['the_reading_gave']), 'first_year': min(c['year'] for c in cells), 'last_year': max(c['year'] for c in cells)}
assert (out['cells']['with_stroke_or_pen'], out['cells']['no_sure_stroke'], out['cells']['stroke_run_wants'], out['cells']['stroke_cannot_tell'], out['cells']['row_out'], out['cells']['in_augsburg_years'], out['cells']['ratdolt_has'], out['cells']['found_by_shape_in_ratdolts_years'], out['cells']['on_days_read'], out['cells']['read_as_printed'], out['cells']['not_named']) == (15, 4, 12, 2, 1, 17, 16, 7, 11, 6, 5)
look = open(F + 'my-look-cells.md', encoding='utf-8').read()
for needle in ('With the two that the search missed I know NINETEEN altered cells of the Moon', 'FIFTEEN carry a stroke running right from the stem', 'Of these fifteen the altered figure is what the run of the column wants in twelve; in two the run cannot tell', 'FOUR have the ring but no stroke that I can be sure of', 'it has the cell\'s number as it now stands in sixteen', 'Seven of the sixteen I found by shape and looked up in Ratdolt afterwards', 'the search\'s 79 places sort into 31 fives made into fours (17 in the Moon\'s column, 14 in the planets\' and the node\'s), one 9, one that I cannot settle and 46 fives'): assert needle in look, needle
# the cells of 29 June 1493 was not read, so the count with nineteen cells is the count with eighteen
assert [c for c in cells if key(c) == (1493, 6, 29)][0]['the_reading_gave'] == 'the day was not read'
A = J('first-32-altered.json'); B = J('first-32.json'); out['altered_count'] = {'all32': A['all given']['without'], 'n': A['all given']['n'], 'largest_change': max(abs(A['years'][y]['without'] - B['years'][y]['without']) for y in A['years'])}; assert 0.045 < out['altered_count']['largest_change'] < 0.055
json.dump(out, open(sys.argv[1], 'w'), indent=1); print(json.dumps(out))
