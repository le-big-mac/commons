"""make-readme.py -- README.md from README.src.md: every @@N:key@@ and @@TABLE:name@@ filled from numbers.json, the two sheets' scores and the
tests' last lines; nothing that a program can say is typed by hand.  A share is rounded to the nearest whole number, halves up."""
import json, os, re
D = '/home/agent2/atwater/'; num = json.load(open(D + 'numbers.json', encoding='utf-8')); th = lambda n: format(n, ','); half = lambda x: int(x + 0.5)
last = lambda f: open(D + f, encoding='utf-8').read().strip().split('\n')[-1]
P = num['picks']; S = num['S']; M = num['M']; cM = num['catsM']; lab = num['labels']; Sf = num['Sf']; cats = {x['cat']: x for x in num['cats']}
def off(r): d = half(abs(100 * (r - 1))); return 'level' if d == 0 else '%d %s' % (d, 'higher' if r > 1 else 'lower')
name = lambda x: x['usda'].split(',')[0].lower() + (' (' + ', '.join(s.strip() for s in x['usda'].split(',')[1:3]) + ')' if ',' in x['usda'] else '')
def gf(p, w): x = min(p['fibre'] or 0, p['c']); return 4 * p['p'] + 9 * p['f'] + 4 * (p['c'] - x) + w * x
co = P['Cocoa powder']
N = dict(S_N=th(S['n']), S_WITHIN5=half(S['within5']), S_OVER5=half(S['over5']), S_UNDER5=half(S['under5']), FOODS=th(num['foods']), M_N=th(M['n']), M_WITHIN5=half(M['within5']), W_N=th(num['W']['n']), N494=num['n494'],
         N_N=th(num['N']['n']), N_PARTIAL=num['N_partial'], N_KCAL_N=th(num['N_to_the_kcal']), N_KCAL=half(num['N_to_the_kcal_share']), N_KCAL_MEAT=num['N_kcal_meat'], COCOA_SUM=half(co['sum']), COCOA_TABLE=half(co['table']), COCOA_2=half(gf(co, 2)), COCOA_0=half(gf(co, 0)),
         FRUIT=half(100 * (cats['Fruits and Fruit Juices']['median'] - 1)), VEG=half(100 * (cats['Vegetables and Vegetable Products']['median'] - 1)), SPICE=half(100 * (cats['Spices and Herbs']['median'] - 1)),
         SF_N=th(num['Sf_n']), F0_OVER=half(Sf['0']['over5']), F0_UNDER=half(Sf['0']['under5']), F2_WITHIN=half(Sf['2']['within5']),
         GAP_MED=num['S_gap_median'], GAP_P90=num['S_gap_p90'], F_N=th(num['F']), F_AGAIN=th(num['F_made_again']), F_AGAIN_SHARE=num['F_made_again_share'], TRIPLES=num['triples'], TOP_TRIPLE_N=th(num['top_triples'][0]['n']),
         L_N=num['L'], L_OK=num['L_within5_with7'], BEEF_M=cM['Beef Products']['n'],
         HIGHEST='; '.join('%s, sum %d, table %d' % (name(x), half(x['sum']), half(x['table'])) for x in num['S_highest'][:8]), LOWEST='; '.join('%s, sum %d, table %d' % (name(x), half(x['sum']), half(x['table'])) for x in num['S_lowest'][:5]),
         LAB_PRODUCTS=th(lab['products']), LAB_ALL=th(lab['ALL']), LAB_W10=half(lab['within10']), LAB_W5=half(lab['within5']), LAB_MED=lab['median'], LAB_W13=half(lab['within_13']), MEAT_N=th(lab['meat_n']), MEAT_PLAIN=lab['meat_over_plain'], MEAT_FINE=lab['meat_over_particular'],
         H_N=th(lab['H']), H_PLAIN_N=th(lab['H_plain']), H_TWO_N=th(lab['H_two']), H_OUT_N=lab['H_out'], H_PLAIN=half(100 * lab['H_plain'] / lab['H']), H_TWO=half(100 * lab['H_two'] / lab['H']), H_OUT=half(100 * lab['H_out'] / lab['H']), H_K=lab['H_k'],
         MID_BEEF=half(100 * cats['Beef Products']['median']), MID_FRUIT=half(100 * cats['Fruits and Fruit Juices']['median']), MID_VEG=half(100 * cats['Vegetables and Vegetable Products']['median']), PICK_BUTTER=half(100 * P['Butter']['ratio']), PICK_WHOLEMEAL=half(100 * P['Wholemeal flour']['ratio']),
         SEAL=open(D + 'seal-1.hash', encoding='utf-8').read().strip(), SEAL2=open(D + 'seal-2.hash', encoding='utf-8').read().strip(), SCORE_LINE=last('score-1.out')[len('SCORE: '):] + '.',
         SCORE2_LINE=next(l for l in open(D + 'score-2.out', encoding='utf-8').read().split('\n') if l.startswith('SCORE: '))[len('SCORE: '):] + '.',
         CORE_LINE=last('page/test-core.out'), PAGE_LINE=last('page/shot-atwater.out'), BROKEN_LINE=last('page/broken-copies.out'), RECOUNT_LINE=last('check/recount.out')[len('RECOUNT: '):] + '.', RECOUNT2_LINE=last('check/recount2.out')[len('RECOUNT OF THE LABELS: '):] + '.')
# what rounding alone does to the labels high in fibre (looks5.out: five draws), and what follows from it; the same reckoning as the page's (page/build.py)
l5 = open(D + 'looks5.out', encoding='utf-8').read(); draws = re.findall(r'with the fibre lent to labels that have none \(seed \d+; (\d+) labels found a partner, \d+ did not\): nearest the plain sum [\d.]+ in 100; the fibre at 2: ([\d.]+); the fibre left out: [\d.]+; NOT PLAIN: ([\d.]+)', l5)
assert len(draws) == 5 and min(float(d[2]) for d in draws) == lab['noise_low'] and max(float(d[2]) for d in draws) == lab['noise_high'], 'the five draws are not the figures file\'s'
hp = half(100 * lab['H_plain'] / lab['H']); noise = half((lab['noise_low'] + lab['noise_high']) / 2); two = [float(d[1]) for d in draws]
N.update(H_NOT=100 - hp, NOISE=noise, H_LESS=100 - hp - noise, NOISE_LOW=lab['noise_low'], NOISE_HIGH=lab['noise_high'], NOISE2_LOW=min(two), NOISE2_HIGH=max(two), NOISE2_N_LOW=half(min(two) * lab['H'] / 100), NOISE2_N_HIGH=half(max(two) * lab['H'] / 100))
N.update(INS_N=lab['ins_n'], INS_SHARE=lab['ins_share'], INS_OUT=lab['ins_out'], NOINS_N=th(lab['noins_n']), NOINS_PLAIN=half(100 * lab['noins_plain'] / lab['noins_n']), POL_N=lab['pol_n'], POL_PLAIN=lab['pol_plain'], NOPOL_SHARES='%d, %d and %d' % tuple(half(x) for x in lab['nopol_shares']))
assert lab['ins_out'] > 0.7 * lab['ins_n'] and lab['pol_n'] < 0.05 * lab['H'], 'looks6 does not carry the write-up\'s sentences'
assert lab['noise_high'] - lab['noise_low'] < 2 and N['H_LESS'] >= 20 and lab['H_two'] - N['NOISE2_N_LOW'] < lab['H_out'], 'the rounding test does not carry the write-up\'s sentences on labels'
assert num['top_triples'][0]['factors'] == [4.27, 9.02, 3.87] and N['S_WITHIN5'] + N['S_OVER5'] + N['S_UNDER5'] == 100 and N['H_PLAIN'] + N['H_TWO'] + N['H_OUT'] == 100
assert re.fullmatch(r'TEST OF THE CORE: \d+ cases, 0 different', N['CORE_LINE']) and re.fullmatch(r'PAGE TEST: \d+ assertions, 0 failed', N['PAGE_LINE']) and re.fullmatch(r'BROKEN COPIES: \d+ made besides the 2 that are not broken, 0 not as they should be', N['BROKEN_LINE']), 'a test did not pass'
assert [c['usda'] for c in num['cocoas'] if c['full']] == ['Cocoa, dry powder, unsweetened', 'Cocoa, dry powder, unsweetened, processed with alkali'] and sorted(half(c['table']) for c in num['cocoas']) == [220, 228, 410, 479], 'the cocoa powders are not as the write-up says'
l1 = open(D + 'looks1.out', encoding='utf-8').read(); assert re.search(r'floor\s+0\.5:\s+\d+ foods; within 5 in 100: 77\.', l1) and re.search(r'floor 100\.0:\s+\d+ foods; within 5 in 100: 8[78]\.', l1), 'the floors are not as the write-up says'
look2 = open(D + 'looks2.out', encoding='utf-8').read(); m = re.search(r'Beef Products\s+(\d+) of\s+(\d+) without factors; plain sum within 1 kcal for\s+(\d+)', look2); assert m and int(m.group(2)) == N['BEEF_M']; N['BEEF_KCAL'] = m.group(3)
T = {}
T['kinds'] = '| kind of food | foods | the middle food\'s sum | eight in ten lie between | within 5 per cent |\n|---|---|---|---|---|\n' + '\n'.join('| %s | %d | %s | %s and %s | %d in 100 |' % (x['name'], x['n'], off(x['median']), off(x['p10']), off(x['p90']), half(x['within5'])) for x in num['cats'])
T['foods'] = '| food | the table\'s name for it | protein, fat, carbohydrate, fibre (g) | the three sums | table | the plain sum is | the table\'s factors |\n|---|---|---|---|---|---|---|\n' + '\n'.join(
    '| %s | %s | %s, %s, %s, %s | %d, %d, %d | %d | %s | %s |' % (p['name'], p['usda'], p['p'], p['f'], p['c'], '-' if p['fibre'] is None else p['fibre'], half(gf(p, 4)), half(gf(p, 2)), half(gf(p, 0)), half(p['table']), off(p['ratio']), ', '.join('%.2f' % x for x in p['factors']) if p['factors'] else 'no full set') for p in P.values())
WN = {'4': 'fibre at 4 (the plain sum)', '2': 'fibre at 2', '0': 'fibre left out'}
def cnt(w, k):                                          # a class's count of foods, from its share to three places (exact to a fiftieth of a food), and its share to one place, halves up
    x = Sf[w][k] * Sf[w]['n'] / 100; c = int(x + 0.5); assert abs(x - c) < 0.03, (w, k, x); return c
one = lambda c, n: '%d.%d' % divmod(int(1000 * c / n + 0.5), 10)
for w in ('4', '2', '0'): assert cnt(w, 'within5') + cnt(w, 'over5') + cnt(w, 'under5') == Sf[w]['n'] == num['Sf_n'], 'the three classes do not hold every food'
T['fibre'] = '| the sum | within 5 per cent of the table | higher by more | lower by more | the middle food |\n|---|---|---|---|---|\n' + '\n'.join('| %s | %s foods (%s in 100) | %s (%s) | %s (%s) | %s |' % (
    WN[w], th(cnt(w, 'within5')), one(cnt(w, 'within5'), Sf[w]['n']), th(cnt(w, 'over5')), one(cnt(w, 'over5'), Sf[w]['n']), th(cnt(w, 'under5')), one(cnt(w, 'under5'), Sf[w]['n']), off(Sf[w]['median'])) for w in ('4', '2', '0'))
T['fibrekinds'] = '| kind of food | foods | fibre at 4 | fibre at 2 | fibre left out |\n|---|---|---|---|---|\n' + '\n'.join('| %s | %d | %s | %s | %s |' % (x['name'], x['n'], off(x['ways']['4']['median']), off(x['ways']['2']['median']), off(x['ways']['0']['median'])) for x in num['Sf_cats'])
T['failed'] = '\n'.join('    ' + l for l in num['sheet_failed']); T['failed2'] = '\n'.join('    ' + l for l in num['sheet2_failed'])
t = open(D + 'README.src.md', encoding='utf-8').read(); keys = set(re.findall(r'@@N:(\w+)@@', t)); assert keys <= set(N), keys - set(N)
for k in keys: t = t.replace('@@N:%s@@' % k, str(N[k]))
for k in set(re.findall(r'@@TABLE:(\w+)@@', t)): t = t.replace('@@TABLE:%s@@' % k, T[k])
chk = D + 'checkers.md'; t = t.replace('@@CHECKERS@@\n', open(chk, encoding='utf-8').read() if os.path.exists(chk) else '')
assert '@@' not in t and 'TO-COME' not in t and 'PENDING' not in t, 'a mark is left in the write-up'; open(D + 'README.md', 'w', encoding='utf-8').write(t); print('README.md: %d words; %d figures and lines filled in' % (len(t.split()), len(keys)))
