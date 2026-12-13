# patches/plain-reader-numbers.py : the plain reader's points that touch make-numbers.py (the page's tables and some new figures).
P = '/home/agent2/hales/make-numbers.py'; s = open(P, encoding='utf-8').read()
i = s.index("T['SUMS_PAGE'] = "); j = s.index("T['ODDS_PAGE'] = "); k = s.index("P = R['plants']\n")
new_tables = (
"PLANT = {'I': 'The sunflower (experiment I)', 'II': 'The cabbage (experiment II)', 'III': 'The vine (experiment III)', 'IV': 'The apple tree (experiment IV)', 'V': 'The lemon tree (experiment V)'}\n"
"T['SUMS_PAGE'] = '\\n\\n'.join('**%s**\\n\\n' % PLANT[e] + '\\n'.join(['| page | the sum | printed, as a number | done again | holds? |', '|---|---|---|---|---|'] + ['| %d | %s | %s | %s | %s |' % (x['page'], x['what'], x['stated'], x['again'], MARK[x['verdict']]) for x in S if x['exp'] == e]) for e in ('I', 'II', 'III', 'IV', 'V'))\n"
"T['ODDS_PAGE'] = '\\n'.join(['| page | what is at odds |', '|---|---|'] + ['| %s | %s. By the figures: %s. |' % (o['page'], o['what'], o['figures']) for o in R['odds']])\n")
s = s[:i] + new_tables + s[k:]
REPS = [
("T['PLANTS_PAGE'] = '\\n'.join(['| plant | water in the twelve-hour day | printed surface | grams for a square metre |', '|---|---|---|---|'] +\n"
 "                        ['| %s | %s grams | %.2f m2 | %s |' % (p['name'], half_up(p['grams']), p['m2'], half_up(p['rate'])) for p in P])",
 "T['PLANTS_PAGE'] = '\\n'.join(['| plant | water in the twelve-hour day, grams | printed surface, square metres | grams for a square metre of it | for a square metre of leaf, if both faces |', '|---|---|---|---|---|'] +\n"
 "                        ['| %s | %s | %.2f | %s | %s |' % (p['name'], half_up(p['grams']), p['m2'], half_up(p['rate']), half_up(2 * p['rate'])) for p in P])"),
("T['EDITIONS_PAGE'] = '\\n'.join(['| the place | first edition, 1727 | later edition |', '|---|---|---|'] + ['| %s, page %s | %s | %s: %s |' % (r[2], r[1], r[3], r[0], r[4]) for r in ed])",
 "T['EDITIONS_PAGE'] = '\\n'.join(['| edition, page, place | first edition, 1727 | the later edition, and the sum |', '|---|---|---|'] + ['| %s, page %s: %s | %s | %s. The sum: %s. |' % (r[0], r[1], r[2], r[3], r[4], r[5]) for r in ed])"),
("put('KEILL_OVER_TODAY', half_up(X['keill_over_today'], 1))",
 "put('KEILL_OVER_TODAY', half_up(X['keill_over_today'], 1)); put('SKIN_FACTOR', half_up(X['skin_factor'], 2)); put('SURF_FACTOR', half_up(X['surf_factor'], 2)); put('TODAY_BOTH_OZ', half_up(X['today_both_oz'])); put('TODAY_BOTH_G', X['today_skin'] + X['today_lungs'])\n"
 "put('CU_20', half_up(20 * 437.5 / 254, 1)); put('DUBOIS_IN2', half_up(float(half_up(X['dubois_ft2'], 1)) * 144))\n"
 "put('CUT_LO', half_up(X['cut_lo'], 2)); put('CUT_HI', half_up(X['cut_hi'], 2)); put('CUT_WIDEST', half_up(X['cut_widest'], 2)); put('CUT_H_LO', half_up(X['cut_h_lo'])); put('CUT_H_HI', half_up(X['cut_h_hi'])); put('CUT_STEM_LO', half_up(X['cut_stem_lo'], 1)); put('CUT_STEM_HI', half_up(X['cut_stem_hi'], 1)); put('HALES_STEM_MM', half_up(X['hales_stem_mm']))\n"
 "put('BOTH_OVER_CUT_LO', half_up(X['both_over_cut_lo'])); put('BOTH_OVER_CUT_HI', half_up(X['both_over_cut_hi'])); put('SLIP_OVER_CUT_LO', half_up(X['slip_over_cut_lo'])); put('SLIP_OVER_CUT_HI', half_up(X['slip_over_cut_hi'], 1)); put('SLIP_M2', half_up(X['sun_m2'] / 4, 1))"),
]
for a, b in REPS: assert s.count(a) == 1, a[:90]
for a, b in REPS: s = s.replace(a, b)
open(P, 'w', encoding='utf-8').write(s); print('make-numbers.py patched')
