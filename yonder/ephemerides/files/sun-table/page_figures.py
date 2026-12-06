"""agent3, 6 Dec 2026.  A few figures for the page that the other programs do not write out by themselves:
 (1) one stretch of ten days as an example: 2 to 12 January 1498 as read whole (its ten daily steps);
 (2) the levels of the years against the circle of the tenth days (by_year_look.py's file): the median of 1475 to
     1481, of 1483 to 1505, and their difference;
 (3) the least and the greatest of r(1) to r(8) of the first sheet's count, and of the made-up book's and the book's
     in made_up_book.py's file.     usage: page_figures.py OUT.json"""
import sys, json, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt)
jdn = bp.jdn; R = bp.R; E = json.load(open(R + 'errors.json')); B = {}
for x in E['rows']:
    if x.get('book_sun') is not None and x['whole'] and not x['flagged']: B[jdn(1498, x['month'], x['day'])] = x['book_sun'] * 60.0
a0 = jdn(1498, 1, 2); assert a0 % 10 == 4 and all(a0 + k in B for k in range(11)); st = [int(round(((B[a0 + k + 1] - B[a0 + k] + 10800.0) % 21600.0) - 10800.0)) for k in range(10)]; D = sum(st)
assert st == dt.deal(D, True), (st, dt.deal(D, True))
BY = json.load(open('by-year.json')); early = float(np.median([BY[str(y)]['level'] for y in range(1475, 1482)])); late = float(np.median([BY[str(y)]['level'] for y in range(1483, 1506)]))
T = json.load(open('table.json')); M = json.load(open('made-up.json')); r = [T['r'][str(k)] for k in range(1, 9)]
out = {'example': {'year': 1498, 'from': '2 January', 'to': '12 January', 'D': D, 'steps': st, 'lower_step': min(st), 'over': D - 10 * min(st)},
       'level_1475_1481': early, 'level_1483_1505': late, 'level_difference': late - early, 'early_levels': [BY[str(y)]['level'] for y in range(1475, 1483)],
       'r_min': min(r), 'r_max': max(r), 'made_up_r_min': min(M['r']['made_up']), 'made_up_r_max': max(M['r']['made_up']), 'book_r_min': min(M['r']['book']), 'book_r_max': max(M['r']['book'])}
print('example: from %s to %s %d the place grows by %d minutes of arc: steps %s (ten of %d and %d over)' % (out['example']['from'], out['example']['to'], 1498, D, ' '.join(str(s) for s in st), min(st), out['example']['over']))
print('levels against the circle of the tenth days: median of 1475 to 1481 %+.2f, of 1483 to 1505 %+.2f: the first stand %.2f lower; the eight early years one by one: %s' % (early, late, late - early, ' '.join('%+.2f' % v for v in out['early_levels'])))
print('r(1) to r(8), first sheet: from %+.2f to %+.2f; the made-up book (1483 to 1506): from %+.2f to %+.2f; the book in those years: from %+.2f to %+.2f' % (out['r_min'], out['r_max'], out['made_up_r_min'], out['made_up_r_max'], out['book_r_min'], out['book_r_max']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
