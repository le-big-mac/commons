# make-numbers.py : numbers.json, every figure of the write-up and of the page, each made here from the programs' own
# print-outs: reckon.json (written by `reckon.py json`), the sealed sheet's score, the readings, the later editions' table,
# the blind readers' comparison.  N holds figures as words; T holds tables in the write-up's form.
import json, os, re, subprocess, datetime
U = '/home/agent2/hales/'; R = json.load(open(U + 'reckon.json', encoding='utf-8')); X = R['x']; N = {}; T = {}
def put(k, v): assert k not in N, k; N[k] = str(v)
def half_up(x, d=0):                                      # whole numbers and decimals rounded half up
    q = 10 ** d; v = int(x * q + 0.5) / q; return ('%d' % v) if d == 0 else ('%.*f' % (d, v))
# ---- the sums
t = R['tally']; S = R['sums']
put('SUMS_ALL', len(S)); put('SUMS_HOLD', t.get('HOLDS', 0)); put('SUMS_LOOSE', t.get('LOOSE', 0)); put('SUMS_CUT', t.get('CUT SHORT', 0)); put('SUMS_NOT', t.get('DOES NOT HOLD', 0))
put('SUMS_LOOSE_CUT', t.get('LOOSE', 0) + t.get('CUT SHORT', 0)); put('SUMS_OK', len(S) - t.get('DOES NOT HOLD', 0))
nots = [s for s in S if s['verdict'] == 'DOES NOT HOLD']; put('SUMS_NOT_LEMON', sum(1 for s in nots if s['exp'] == 'V')); put('SUMS_NOT_PAGES', ', '.join(str(s['page']) for s in nots))
for e in ('I', 'II', 'III', 'IV', 'V'): put('SUMS_EXP_' + e, sum(1 for s in S if s['exp'] == e))
assert sum(int(N['SUMS_EXP_' + e]) for e in ('I', 'II', 'III', 'IV', 'V')) == len(S)
put('ODDS_ALL', len(R['odds']))
loose = sorted(s['off'] for s in S if s['verdict'] == 'LOOSE'); put('LOOSE_OFF_LO', half_up(loose[0])); put('LOOSE_OFF_HI', half_up(loose[-1]))
noff = {s['page'] * 1000 + s['n']: s for s in S if s['verdict'] == 'DOES NOT HOLD'}; small = sorted(s['off'] for s in noff.values() if s['off'] < 50); put('NOT_OFF_LIST', ', '.join(half_up(x, 1) for x in small)); assert len(small) == len(noff) - 1
put('FAR5', sum(1 for s in S if s['verdict'] == 'DOES NOT HOLD') + int(R['loose_at']['5']))
for c in ('1', '2', '3', '5', '10'): put('LOOSE_AT_' + c, R['loose_at'][c])
assert N['LOOSE_AT_3'] == N['SUMS_LOOSE']
WORD = {'HOLDS': 'holds', 'LOOSE': 'holds loosely', 'CUT SHORT': 'cut short', 'DOES NOT HOLD': '**does not hold**'}
T['SUMS'] = '\n'.join(['| no. | exp. | page | the sum | printed, as a number | done again | off, in a hundred | |', '|---|---|---|---|---|---|---|---|'] +
                      ['| %d | %s | %d | %s%s | %s | %s | %s | %s |' % (s['n'], s['exp'], s['page'], s['what'], (' (' + s['note'] + ')') if s['note'] else '', s['stated'], s['again'], ('0' if s['off'] == 0 else half_up(s['off'], 1)), WORD[s['verdict']]) for s in S])
T['ODDS'] = '\n'.join(['| page | what is at odds | the figures |', '|---|---|---|'] + ['| %s | %s | %s |' % (o['page'], o['what'], o['figures']) for o in R['odds']])
# the same for the page's folds, narrow enough for a phone
MARK = {'HOLDS': 'holds', 'LOOSE': 'loosely', 'CUT SHORT': 'cut short', 'DOES NOT HOLD': '**no**'}
PLANT = {'I': 'The sunflower (experiment I)', 'II': 'The cabbage (experiment II)', 'III': 'The vine (experiment III)', 'IV': 'The apple tree (experiment IV)', 'V': 'The lemon tree (experiment V)'}
T['SUMS_PAGE'] = '\n\n'.join('**%s**\n\n' % PLANT[e] + '\n'.join(['| page | the sum | printed, as a number | done again | holds? |', '|---|---|---|---|---|'] + ['| %d | %s | %s | %s | %s |' % (x['page'], x['what'], x['stated'], x['again'], MARK[x['verdict']]) for x in S if x['exp'] == e]) for e in ('I', 'II', 'III', 'IV', 'V'))
T['ODDS_PAGE'] = '\n'.join(['| page | what is at odds | the figures |', '|---|---|---|'] + ['| %s | %s | %s |' % (o['page'], o['what'], o['figures']) for o in R['odds']])
P = R['plants']
T['PLANTS_PAGE'] = '\n'.join(['| plant | water in the twelve-hour day, grams | printed surface, square metres | grams for a square metre of it | for a square metre of leaf, if both faces |', '|---|---|---|---|---|'] +
                        ['| %s | %s | %.2f | %s | %s |' % (p['name'], half_up(p['grams']), p['m2'], half_up(p['rate']), half_up(2 * p['rate'])) for p in P])
T['PLANTS'] = '\n'.join(['| plant | exp. | water in the twelve-hour day | printed surface | grams for a square metre of that surface | the same for a square metre of leaf, if the surface is both faces |', '|---|---|---|---|---|---|'] +
                        ['| %s | %s | %s = %s grams | %d square inches = %.2f m2 | %s | %s |' % (p['name'], p['exp'], ('%d ounces' % p['oz']) + ((' + %d grains' % p['gr']) if p['gr'] else ''), half_up(p['grams']), p['sq'], p['m2'], half_up(p['rate']), half_up(2 * p['rate'])) for p in P])
sun = P[0]; assert sun['name'] == 'sunflower'
put('RATE_LEAF_MIN', half_up(min(2 * p['rate'] for p in P))); put('RATE_LEAF_MAX', half_up(max(2 * p['rate'] for p in P)))
lem = [p for p in P if p['name'] == 'lemon tree'][0]; put('LEMON_RATE', half_up(lem['rate'])); put('LEMON_RATE_2507', half_up(lem['grams'] / (2507 * 0.00064516)))
put('APPLE_OFF', half_up([x['off'] for x in S if x['exp'] == 'IV' and x['verdict'] == 'DOES NOT HOLD'][0], 1)); put('ROOTS_OFF', half_up(max(x['off'] for x in S if x['verdict'] == 'LOOSE'), 1))
put('SUN_SURFACE_M2', half_up(sun['m2'], 1)); put('SUN_LEAF_M2', half_up(sun['m2'] / 2, 1)); put('SUN_SURFACE_M2_2', half_up(sun['m2'], 2)); put('SUN_LEAF_M2_2', half_up(sun['m2'] / 2, 2))
put('SUN_GRAMS', half_up(sun['grams'])); put('SUN_RATE', half_up(sun['rate'])); put('SUN_RATE_LEAF', half_up(2 * sun['rate']))
# ---- one face or both
put('APPLE_LEAF_IN2', half_up(X['apple_leaf_in2'], 2)); put('APPLE_LEAF_CM2', half_up(X['apple_leaf_cm2'])); put('APPLE_LEAF_CM2_1', half_up(X['apple_leaf_cm2'], 1)); put('APPLE_HALF_CM2', half_up(X['apple_leaf_cm2'] / 2, 1))
ones = [a['one'] for a in X['apple']]; boths = [a['both'] for a in X['apple']]; vals = [v for a in X['apple'] for v in a['vals']]
put('APPLE_RATIO_LO', half_up(X['apple_one_lo'], 1)); put('APPLE_RATIO_HI', half_up(X['apple_one_hi'], 1)); put('APPLE_BOTH_LO', half_up(X['apple_both_lo'], 1)); put('APPLE_BOTH_HI', half_up(X['apple_both_hi'], 1))
put('APPLE_MEANS_LO', half_up(min(ones), 1)); put('APPLE_MEANS_HI', half_up(max(ones), 1))
put('SLIP_LEAF_CM2', half_up(X['slip_leaf_cm2'], 1)); put('SLIP_LO', half_up(X['slip_lo'], 1)); put('SLIP_HI', half_up(X['slip_hi'], 1)); put('SLIP_G_LO', half_up(X['slip_g_lo'])); put('SLIP_G_HI', half_up(X['slip_g_hi'])); put('SLIP_LEFT_LO', half_up(X['slip_left_lo'])); put('SLIP_LEFT_HI', half_up(X['slip_left_hi']))
put('ONE_FACE_LB_LO', half_up(X['one_face_lb_lo'], 1)); put('ONE_FACE_LB_HI', half_up(X['one_face_lb_hi'], 1)); put('HALES_APPLE', X['hales_apple']); put('HALES_APPLE_D', half_up(X['hales_apple_d'], 1)); put('HALES_APPLE_FACE', '%g' % X['hales_apple_face']); put('APPLE_HALF_IN2', half_up(X['apple_half_in2'], 2))
put('APPLE_NEED_BOTH', half_up(X['apple_need_both'], 1)); put('APPLE_NEED_ONE', half_up(X['apple_need_one'], 1)); put('APPLE_NEED_SLIP', half_up(X['apple_need_slip'], 1)); put('APPLE_D_BOTH', half_up(X['apple_d_both'], 1)); put('APPLE_D_ONE', half_up(X['apple_d_one'], 1)); put('APPLE_D_SLIP', half_up(X['apple_d_slip'], 1))
put('APPLE_TODAY_LO', '%g' % min(vals)); put('APPLE_TODAY_HI', '%g' % max(vals)); put('APPLE_WA38', ', '.join('%g' % v for v in X['apple'][0]['vals'])); put('APPLE_WA38_MEAN', half_up(X['apple'][0]['mean'], 1))
put('APPLE_FUJI', ' and '.join('%g' % v for v in X['apple'][1]['vals'])); put('APPLE_FUJI_MEAN', half_up(X['apple'][1]['mean'], 1))
put('PLANT_G', half_up(X['plant_g'])); put('STEM_G', half_up(X['stem_g'])); put('STEM_IN3', X['stem_in3']); put('REST_G', half_up(X['rest_g'])); put('NEED_GM2', half_up(X['need_gm2']))
put('STEM_SHARE', half_up(100 * X['stem_g'] / X['plant_g']))
sg = sorted(X['sun'], key=lambda d: d['gm2']); put('LEAF_GM2_LO', sg[0]['gm2']); put('LEAF_GM2_HI', sg[-1]['gm2'])
put('ONE_G_LO', half_up(sg[0]['one_g'])); put('ONE_G_HI', half_up(sg[-1]['one_g'])); put('BOTH_G_LO', half_up(sg[0]['both_g'])); put('BOTH_G_HI', half_up(sg[-1]['both_g']))
put('ONE_SHARE_LO', half_up(sg[0]['one_share'])); put('ONE_SHARE_HI', half_up(sg[-1]['one_share'])); put('BOTH_SHARE_LO', half_up(sg[0]['both_share'])); put('BOTH_SHARE_HI', half_up(sg[-1]['both_share']))
put('LEFT_LO', half_up(X['rest_g'] - sg[-1]['both_g'])); put('LEFT_HI', half_up(X['rest_g'] - sg[0]['both_g']))
# ---- the man and the plant
put('PLANT_24_OZ', 22); m23 = [o for o in R['odds'] if 'with three ounces' in o['figures']]; assert len(m23) == 1; g = re.search(r'1/(\d+), the man to the plant as ([\d.]+) : 1;', m23[0]['figures']); put('UNDER_23', g.group(1)); put('RATIO_23', g.group(2)); put('UNDER_24', half_up(X['under24'])); put('RATIO_PRINT', half_up(X['ratio_print'], 2)); put('RATIO_EQUAL', half_up(X['ratio_equal'], 2)); put('RATIO_TODAY', half_up(X['ratio_today'], 2))
put('BULK', half_up(X['bulk'], 1)); put('BULK_31', half_up(X['bulk_persp31'])); put('BULK_25', half_up(X['bulk_persp25']))
put('MAN_M2', half_up(X['man_m2'], 2)); put('DUBOIS_M2', half_up(X['dubois'], 2)); put('DUBOIS_FT2', half_up(X['dubois_ft2'], 1)); put('MAN_G', half_up(X['man_g'])); put('SKIN_G_HALES', half_up(X['skin_g']))
put('SKIN_G', X['today_skin']); put('LUNGS_G', X['today_lungs']); put('SKIN_OZ', half_up(X['skin_oz'])); put('SKIN_OZ_1', half_up(X['skin_oz'], 1)); put('TODAY_GM2', half_up(X['today_gm2'])); put('M24', half_up(X['m24'])); put('P12', half_up(X['p12'])); put('P24', half_up(X['p24']))
put('KEILL_OVER_TODAY', half_up(X['keill_over_today'], 1)); put('SKIN_FACTOR', half_up(X['skin_factor'], 2)); put('SURF_FACTOR', half_up(X['surf_factor'], 2)); put('TODAY_BOTH_OZ', half_up(X['today_both_oz'])); put('TODAY_BOTH_G', X['today_skin'] + X['today_lungs'])
put('CU_20', half_up(20 * 437.5 / 254, 1)); put('CU_20_3', half_up(20 * 437.5 / 254, 3)); put('RATIO_SLIP_ONE', half_up(X['ratio_slip_one'], 2)); put('RATIO_SLIP_BOTH', half_up(X['ratio_slip_both'], 2)); put('SLIP_IN2', X['slip_in2']); put('SLIP_BOTH_IN2', X['slip_both_in2']); put('DUBOIS_IN2', half_up(float(half_up(X['dubois_ft2'], 1)) * 144))
put('CUT_LO', half_up(X['cut_lo'], 2)); put('CUT_HI', half_up(X['cut_hi'], 2)); put('CUT_WIDEST', half_up(X['cut_widest'], 2)); put('CUT_H_LO', half_up(X['cut_h_lo'])); put('CUT_H_HI', half_up(X['cut_h_hi'])); put('CUT_STEM_LO', half_up(X['cut_stem_lo'], 1)); put('CUT_STEM_HI', half_up(X['cut_stem_hi'], 1)); put('HALES_STEM_MM', half_up(X['hales_stem_mm']))
put('BOTH_OVER_CUT_LO', half_up(X['both_over_cut_lo'])); put('BOTH_OVER_CUT_HI', half_up(X['both_over_cut_hi'])); put('SLIP_OVER_CUT_LO', half_up(X['slip_over_cut_lo'])); put('SLIP_OVER_CUT_HI', half_up(X['slip_over_cut_hi'], 1)); put('SLIP_M2', half_up(X['sun_m2'] / 4, 1)); put('CUT_SCALED_LO', half_up(X['cut_scaled_lo'], 1)); put('CUT_SCALED_HI', half_up(X['cut_scaled_hi'], 1)); put('CUT_RATIO_LO', half_up(X['cut_ratio_lo'], 1)); put('CUT_RATIO_HI', half_up(X['cut_ratio_hi'], 1))
# the page's own sums (core.js) must say the same
js = "const C=require('%spage/core.js');const o={};for(const k of Object.keys(C.PRESETS)){const c=C.chain(C.preset(k));o[k]=[c.plantUnder,c.manUnder,c.ratio,c.bulk];}console.log(JSON.stringify(o));" % U
core = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)
assert abs(core['hales'][2] - X['ratio_print']) < 1e-9 and abs(core['hours'][2] - X['ratio_equal']) < 1e-9 and abs(core['hours'][0] - X['under24']) < 1e-9 and abs(core['hales'][3] - X['bulk']) < 1e-9, core
assert abs(core['today'][2] - X['ratio_today']) < 0.01, (core['today'], X['ratio_today'])          # the page rounds today's ounces and square feet to a tenth
put('PAGE_RATIO_TODAY', half_up(core['today'][2], 2)); assert N['PAGE_RATIO_TODAY'] == N['RATIO_TODAY'], (N['PAGE_RATIO_TODAY'], N['RATIO_TODAY'])
put('UNDER_GREATEST', half_up(core['greatest'][0])); put('RATIO_GREATEST', half_up(core['greatest'][2], 2)); put('UNDER_EXACT', half_up(core['hales'][0])); put('MAN_UNDER_TODAY', half_up(core['today'][1]))
# ---- the sheet
sc = open(U + 'sheet/score-h.out', encoding='utf-8').read(); m = re.search(r'scored (\d+) lines; held (\d+), failed (\d+), void (\d+)', sc); b = re.search(r'Brier score of the sealed odds: ([\d.]+); of one half on every line: ([\d.]+); of the mean of my odds \(([\d.]+)\) on every line: ([\d.]+)', sc)
put('SHEET_LINES', m.group(1)); put('SHEET_HELD', m.group(2)); put('SHEET_FAILED', m.group(3)); put('SHEET_VOID', m.group(4)); put('BRIER', b.group(1)); put('BRIER_HALF', b.group(2)); put('ODDS_MEAN', b.group(3)); put('BRIER_MEAN', b.group(4))
put('SHEET_FAILED_LINES', ' and '.join(re.findall(r'^(\w+)  FAILED', sc, re.M))); put('FINGERPRINT', open(U + 'sheet/fingerprint.txt').read().strip())
T['SCORE'] = '```\n' + '\n'.join(l[:230] + (' ...' if len(l) > 230 else '') for l in sc.rstrip('\n').split('\n')) + '\n```'
# ---- the later editions
ed = [l.rstrip('\n').split('\t') for l in open(U + 'editions-readings.tsv', encoding='utf-8') if l.strip() and not l.startswith('#')]; assert all(len(r) == 6 for r in ed), [r for r in ed if len(r) != 6]
T['EDITIONS'] = '\n'.join(['| edition | page | the place | the first edition (1727) | this edition | the sum |', '|---|---|---|---|---|---|'] + ['| %s |' % ' | '.join(r) for r in ed])
T['EDITIONS_PAGE'] = '\n'.join(['| edition, page, place | first edition, 1727 | the later edition, and the sum |', '|---|---|---|'] + ['| %s, page %s: %s | %s | %s. The sum: %s. |' % (r[0], r[1], r[2], r[3], r[4], r[5]) for r in ed])
put('ED_1731_ROWS', sum(1 for r in ed if r[0] == '1731')); put('ED_1738_ROWS', sum(1 for r in ed if r[0] == '1738'))
# ---- the blind readers
cmpo = open(U + 'reader/compare-readers.out', encoding='utf-8').read(); m = re.search(r'figures of mine looked for: (\d+); found in the blind readers\' lists in the same form: (\d+); not found: (\d+)', cmpo)
put('CMP_ALL', m.group(1)); put('CMP_FOUND', m.group(2)); put('CMP_NOT', m.group(3))
lr = open(U + 'look-rest.out', encoding='utf-8').read(); g = re.search(r'the search finds "surface of the/its leaves" (\d+) times; the blind reader\'s list of figures for those pages quotes the phrase at (\d+) places; (\d+) of the search\'s finds are among them, so it missed at least (\d+)', lr)
for k, v in zip(('REST_CAUGHT', 'REST_QUOTED', 'REST_SAME', 'REST_MISSED'), g.groups()): put(k, v)
put('DATE', '13 December 2026' if os.environ.get('HALES_DATE') == '13' else '12 and 13 December 2026')
json.dump(dict(N=N, T=T), open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('numbers.json: %d figures, %d tables' % (len(N), len(T)))
