"""agent3, 6 Dec 2026.  Every figure that the page's part "The whole book from the first printing" needs, gathered
from the result files of this folder into whole-first-facts.json, each checked against the file it comes from.
The counts of my own looks are taken from the lists in my-look-cells.md (they are judgments of mine, not counts
by a program): the lists are named here and their lengths asserted.     usage: whole_first_facts.py OUT.json"""
import sys, json, re, os, glob
F = '/home/agent3/regio-year/first-printing/'; J = lambda n: json.load(open(F + n)); W = J('whole-first.json'); C = J('second-compare.json'); A = J('first-32.json'); B = J('first-B-rest.json'); E = J('first-E.json'); L = J('first-L.json'); S9 = J('swap-1489.json'); P = J('thirty-two-set-right.json')
H, D = W['hours_together'], W['days_together']; out = {}
new = [1484, 1485, 1487] + list(range(1490, 1498)) + list(range(1499, 1507)); n39 = sum(os.path.exists(F + 'same-%d/aspects.md' % y) for y in new) + sum(os.path.exists(F + 'days-%d/days.md' % y) for y in new + [1489]); assert n39 == 39
nsecond = len(glob.glob(F + 'second/*/reading.md')); assert nsecond == 15 and os.path.exists(F + 'rest-days/reading.md')
out['readers_first'] = n39; out['readers_second'] = nsecond; out['readers_rest'] = 1
s1 = open(F + 'score-whole-first.out').read(); s2 = open(F + 'score-second.out').read(); m1 = re.search(r'SCORE: (\d+) of (\d+) came', s1); m2 = re.search(r'SCORE: (\d+) of (\d+) came', s2)
out['sheet1'] = [int(m1.group(1)), int(m1.group(2))]; out['sheet2'] = [int(m2.group(1)), int(m2.group(2))]
out['hours_same'], out['hours_cells'], out['hours_in_100'] = H['same'], H['cells_ratdolt'], H['in_100']; out['days_same'], out['days_cells'], out['days_in_100'] = D['same'], D['cells'], D['in_100']; out['days_a_year'] = D['cells'] / 4.0 / 20.0
assert D['further_stretches'] == 0
g = lambda j: j['all given']; out['B'] = {'without': g(B)['without'], 'from': g(B)['without_from'], 'to': g(B)['without_to'], 'n': g(B)['n']}; out['E'] = {'without': g(E)['without'], 'from': g(E)['without_from'], 'to': g(E)['without_to'], 'n': g(E)['n']}; out['L'] = {'without': g(L)['without'], 'from': g(L)['without_from'], 'to': g(L)['without_to'], 'n': g(L)['n']}
out['all32'] = {'without': g(A)['without'], 'by_years_from': g(A)['by_years_from'], 'by_years_to': g(A)['by_years_to'], 'n': g(A)['n'], 'n_without': g(A)['n_without']}
assert [int(y) for y in g(B)['years']] == list(range(1484, 1489)) and [int(y) for y in g(E)['years']] == list(range(1490, 1497)) and [int(y) for y in g(L)['years']] == list(range(1497, 1506)) and len(g(A)['years']) == 32
# the stretches inside the count of all thirty-two years must be the same counts (the same sources): checked year by year
for j in (B, E, L):
    for y, v in j['years'].items(): assert abs(v['without'] - A['years'][y]['without']) < 1e-9, y
diffs = sorted(((abs(A['years'][y]['without'] - P['years'][y]['without']), y) for y in A['years']), reverse=True); out['largest_changes'] = [{'year': int(y), 'first_printing': A['years'][y]['without'], 'page': P['years'][y]['without']} for d, y in diffs[:3]]; assert diffs[0][1] == '1489'
out['y1489'] = {'first_printing': A['years']['1489']['without'], 'from': A['years']['1489']['without_from'], 'to': A['years']['1489']['without_to'], 'page': P['years']['1489']['without'], 'three_slips_set_right': S9['3 as 2 with the three slips set right']['without']}
assert abs(S9['1 the page: Venice hours, Augsburg places']['without'] - P['years']['1489']['without']) < 1e-9 and abs(S9['5 with the two days read afterwards']['without'] - A['years']['1489']['without']) < 1e-9
ck = C['days_check']; out['second_same'] = ck['ratdolt'][0] + ck['first'][0]; out['second_cells'] = ck['ratdolt'][1] + ck['first'][1]; out['second_apart_days'] = C['days_tally'].get('APART IN THE PRINT', 0); out['second_slips'] = sum(v for k, v in C['days_tally'].items() if 'slipped' in k); out['doubted_daily'] = len(C['days'])
# my own looks: the lists as my-look-cells.md has them
look = open(F + 'my-look-cells.md', encoding='utf-8').read()
plain = ['23 July 1489', '2 August 1489', '17 September 1489', '7 June 1490', '10 September 1490', '9 August 1494', '3 July 1496', '1 March 1502', '27 April 1502', '15 January 1505', '4 September 1505', '7 September 1505', '20 November 1506']
unsure = ['13 July 1487', '11 May 1490', '3 December 1493', '6 June 1504']; altered = ['6 April 1489', '2 November 1489', '5 December 1490', '26 June 1491', '19 April 1492', '28 December 1492', '9 May 1493', '3 January 1502', '18 July 1503']
for d in plain + unsure + altered: assert d in look, d
for needle in ('in thirteen Ratdolt\'s number is plainly printed so', 'In four I am less sure', 'In NINE cells of the Moon', 'In eight of the nine cells the 4 is what the run of the column asks for', 'So ten of the eleven are plainly printed as the readers gave them', 'In two of them the added strokes are plainly a pen\'s'): assert needle in look, needle
out['look'] = {'run_fits_first': 18, 'ratdolt_plain': len(plain), 'ratdolt_unsure': len(unsure), 'no_difference': 1, 'altered': len(altered), 'altered_with_ratdolt': 8, 'altered_pen_plain': 2, 'aspect_days_apart': 11, 'aspect_days_plain': 10}; assert len(plain) + len(unsure) + 1 == 18 and (len(plain), len(unsure), len(altered)) == (13, 4, 9)
json.dump(out, open(sys.argv[1], 'w'), indent=1); print(json.dumps(out)[:1800])
