"""make-readme.py -- README.md from README.src.md: every @@N:key@@ and @@TABLE:name@@ filled from numbers.json, measure.json, the looks'
outputs and the tests' last lines; nothing that a program can say is typed by hand.  A share is rounded to the nearest whole number, halves up."""
import json, math, os, re
D = '/home/agent2/coast/'; num = json.load(open(D + 'numbers.json', encoding='utf-8')); MJ = json.load(open(D + 'measure.json', encoding='utf-8')); Lst = json.load(open(D + 'lists.json', encoding='utf-8'))['countries']
pd = json.load(open(D + 'page-data.json', encoding='utf-8')); lab = json.load(open(D + 'label-totals.json', encoding='utf-8')); R = MJ['rulers']; C = MJ['countries']
th = lambda n: format(int(round(n)), ','); half = lambda x: int(x + 0.5); last = lambda f: open(D + f, encoding='utf-8').read().strip().split('\n')[-1]
name = {c['code']: c['name'] for c in pd['countries']}; page = {c['code']: c for c in pd['countries']}; pk = num['picks']; S = sorted(page)
impsay = lambda v: 'finer than the data' if v == 'finer' else 'coarser than 512 km' if v == 'coarser' else ('%.1f km' % v if v < 100 else th(v) + ' km')
l1 = open(D + 'looks1.out', encoding='utf-8').read(); l2 = open(D + 'looks2.out', encoding='utf-8').read()
m = re.search(r'the Factbook against the shoreline\'s own length: ([\d.]+); WRI against it: ([\d.]+); the Factbook against WRI: ([\d.]+)', l1); dis_fb_wri = float(m.group(3))
m = re.search(r'thirty minutes of latitude\): (\d+) km', l1); us556 = int(m.group(1))
sd = {float(a): float(b) for a, b in re.findall(r'opening\s+([\d.]+) km: mean\s+\d+ km, smallest\s+\d+, largest\s+\d+; standard deviation ([\d.]+) in 100', l2)}
dims = re.findall(r'^\s+(\w{3})\s+all in: ([\d.]+) \(raw\s+(\d+) km\) \| (.+?)\s+(closed|an arc), raw\s+(\d+) km: ([\d.]+); over 32 to 256 km: ([\d.]+)', l2, re.M); dd = {d[0]: d for d in dims}; assert len(dims) == 11
N = dict(FB_USA=th(pk['USA']['factbook']), WRI_USA=th(pk['USA']['wri']), FB_CHL=th(pk['CHL']['factbook']), WRI_CHL=th(pk['CHL']['wri']), RAW_USA=th(pk['USA']['raw']), WITHIN10=num['raw_wri_within10'], SET=num['set_n'],
         RAW_WRI_MED='%.3f' % num['raw_wri_median'], RAW_WRI_P10='%.3f' % num['raw_wri_p10'], RAW_WRI_P90='%.3f' % num['raw_wri_p90'], INSIDE=num['inside_n'], IMP_MIN='%.2f' % num['imp_min'], IMP_MIN_C=name[num['imp_min_c']],
         IMP_MAX=th(num['imp_max']), IMP_MAX_C=name[num['imp_max_c']], Q1='%.1f' % num['imp_q1'], Q3='%.1f' % num['imp_q3'], MED='%.1f' % num['imp_med'], FINER=len(num['finer']), ABOVE_RAW=num['above_raw'], COARSER=len(num['coarser']),
         DIS_MIN='%.1f' % num['dis_factbook_min'], DIS_MAX='%.1f' % max(num['dis_factbook']), DIS_MIN_R='%.1f' % num['dis_factbook_min_r'], DIS_WRI0='%.1f' % num['dis_wri'][0], DIS_FB_WRI='%.1f' % dis_fb_wri,
         BIG_N=num['big_n'], BIG_TURN=num['big_turn'], BIG_PAIRS=th(num['big_pairs']), PAIRS=th(num['set_n'] * (num['set_n'] - 1) // 2),
         CROSS_FIN_ESP='%.1f' % num['cross']['FIN-ESP'][0], CROSS_NOR_BRA='%.1f' % num['cross']['NOR-BRA'][0], CROSS_GRC_ITA='%.0f' % num['cross']['GRC-ITA'][0],
         FIN_0=th(pk['FIN']['L'][0]), ESP_0=th(pk['ESP']['L'][0]), FIN_45=th(pk['FIN']['L'][13]), ESP_45=th(pk['ESP']['L'][13]),
         POLYS=th(lab['polygons']), VERTICES=th(lab['vertices']), SPLIT=lab['split'], NOBODY=th(num['nobody_raw']), SPACING=th(1000 * (num['all_raw'] + num['nobody_raw']) / lab['vertices']),
         FINER_NAMES=', '.join(name[c] for c in num['finer']), COARSER_NAMES=', '.join(name[c] for c in num['coarser']), US_GAP=int(abs(12383 * 1.609344 - pk['USA']['factbook'])) + 1, US_IMP='%.0f' % pk['USA']['imp'], US_556=th(us556),
         D_GB1=dd['GBR'][6], D_AUS1=dd['AUS'][6], D_ZAF1=dd['ZAF'][6], SD_05='%.1f' % sd[0.5], SD_45='%.1f' % sd[45.3], SD_128='%.1f' % sd[128.0], SD_256='%.1f' % sd[256.0],
         SEAL=open(D + 'seal-1.hash').read().strip(), SCORE_LINE=last('score-1.out')[len('SCORE: '):] + '.', L05_RAW=half(100 * num['l05_raw_median']),
         TEST_DIV=last('test_dividers.out'), TEST_MEAS=last('test_measure.out'), CORE_LINE=last('page/test-core.out'), PAGE_LINE=last('page/shot-coast.out'), BROKEN_LINE=last('page/broken-copies.out'))
N.update(FIT_R='%.1f' % num['fit']['r'], FIT_P10=half(100 * num['fit']['p10']), FIT_P90=half(100 * num['fit']['p90']), FIT_Q1=half(100 * num['fit']['q1']), FIT_Q3=half(100 * num['fit']['q3']), FIT_SPREAD='%.1f' % num['fit']['spread'],
         WRI_SPREAD='%.2f' % num['fit_wri']['spread'], WRI_P10=half(100 * num['fit_wri']['p10']), WRI_P90=half(100 * num['fit_wri']['p90']), PIECE_Q1='%.1f' % num['piece']['q1'], PIECE_Q3='%.1f' % num['piece']['q3'], PIECE_RATIO='%.1f' % num['piece']['ratio'], PIECE_FINER=num['piece']['finer'],
         MAIN_N=num['fit_main']['n'], MAIN_ALL='%.1f' % num['fit_main']['all'], MAIN_PIECE='%.1f' % num['fit_main']['piece'], US_PIECE='%.1f' % num['usa_piece'], DIS_16='%.1f' % max(num['dis_factbook'][:11]), YARD=num['yard_km'],
         ERI=' and '.join(sorted(set(num['eritrea']))), NOR_MAIN='%.0f' % num['norway_mainland'], VNM_MAIN='%.1f' % num['vietnam_mainland'], L64_LEAST='%.1f' % num['long64']['least'], L64_WRI='%.1f' % num['long64']['wri'])
l3 = open(D + 'looks3.out', encoding='utf-8').read(); assert '0.5 km against:  1.0 km: 1.0  2.0 km: 2.3  4.0 km: 4.0  8.0 km: 5.7  16.0 km: 7.9  45.3 km: 11.4  128.0 km: 13.9  512.0 km: 20.4' in l3 and 'every island in, all the set:        152 countries: finer 23, coarser 4, inside 125' in l3 and '(three quarters over a quarter: 7.9 times)' in l3, 'the yardstick is not as the write-up says'
assert sum(1 for c in S if C[c]['L'][-1] <= 0) == 32 and abs(num['imp']['NOR'] - 2.1) < 0.05 and abs(num['imp']['VNM'] - 14.4) < 0.05 and abs(1 - num['l05_raw_median'] - 0.15) < 0.006 and 0.45 < 1 - C['FIN']['L'][0] / C['FIN']['raw'] < 0.55, 'a figure typed in the write-up is not the study\'s'
assert max(abs(C[c]['raw'] / Lst[c]['wri'] - 1) for c in S) < 0.595 and max(abs(C[c]['raw'] / Lst[c]['wri'] - 1) for c in S) > 0.5, 'the furthest of the sixteen is not about 59 in 100 off'
assert re.fullmatch(r'TEST OF THE DIVIDERS: \d+ cases, 0 different', N['TEST_DIV']) and re.fullmatch(r'TEST OF THE MEASURING: \d+ cases, 0 different', N['TEST_MEAS']) and re.fullmatch(r'TEST OF THE CORE: \d+ cases, 0 different', N['CORE_LINE']) and re.fullmatch(r'PAGE TEST: \d+ assertions, 0 failed', N['PAGE_LINE']) and re.fullmatch(r'BROKEN COPIES: \d+ made besides the 2 that are not broken, 0 not as they should be', N['BROKEN_LINE']), 'a test did not pass'
assert abs(pk['FIN']['L'][0] / pk['ESP']['L'][0] - 2.5) < 0.1 and abs(pk['ESP']['L'][13] / pk['FIN']['L'][13] - 2.5) < 0.1 and num['sheet']['held'] == 13 and num['sheet']['failed'] == 7 and len(num['coarser']) == 4, 'a sentence of the write-up is not carried by the figures'
near = [c for c in num['coarser'] if Lst[c]['factbook'] / C[c]['L'][-1] > 0.9]; far = [c for c in num['coarser'] if c not in near]; assert len(near) == 3 and len(far) == 1
N['COARSER_NOTE'] = '%s; for the first three the figure is within a tenth of what the shoreline gives at 512 km (coasts that are nearly straight at any opening), and for %s the Factbook has %s km where the shoreline gives %s km even at 512 km.' % (
    ', '.join(name[c] for c in near + far), name[far[0]], th(Lst[far[0]]['factbook']), th(C[far[0]]['L'][-1]))
assert abs(num['imp']['FRA'] - 9.1) < 0.05 and abs(sd[45.3] - 1.2) < 0.5, 'France or the scatter is not as the write-up says'
T = {}
longest = sorted(S, key=lambda c: -C[c]['raw'])[:30]
T['long'] = '| country | raw | at 0.5 km | at 4 km | at 45 km | at 512 km | the Factbook | the WRI | the Factbook\'s opening |\n|---|---|---|---|---|---|---|---|---|\n' + '\n'.join('| %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
    name[c], th(C[c]['raw']), th(C[c]['L'][0]), th(C[c]['L'][6]), th(C[c]['L'][13]), th(C[c]['L'][20]), th(page[c]['fb']), th(page[c]['wri']), impsay(num['imp'][c])) for c in longest)
ins = {c: v for c, v in num['imp'].items() if not isinstance(v, str)}; rows = []
for lo, hi in ((0.5, 1), (1, 2), (2, 4), (4, 8), (8, 16), (16, 32), (32, 64), (64, 128), (128, 256), (256, 512)):
    here = sorted((c for c, v in ins.items() if lo <= v < hi), key=lambda c: -C[c]['raw']); rows.append('| %s to %s km | %d | %s |' % (lo, hi, len(here), ', '.join(name[c] for c in here[:8]) + (' and others' if len(here) > 8 else '')))
assert sum(1 for c, v in ins.items() if 0.5 <= v < 512) == num['inside_n']
T['bins'] = '| the opening | countries | the longest shores among them |\n|---|---|---|\n' + '\n'.join(rows)
ks = [0, 3, 4, 8, 12, 13, 16, 20]
T['order'] = '| opening, km | ' + ' | '.join('%.1f' % R[k] for k in ks) + ' |\n|---|' + '---|' * len(ks) + '\n| the Factbook | ' + ' | '.join('%.1f' % num['dis_factbook'][k] for k in ks) + ' |\n| the WRI | ' + ' | '.join('%.1f' % num['dis_wri'][k] for k in ks) + ' |'
T['dims'] = '| country | every island in | its largest piece | alone, 8 to 128 km | alone, 32 to 256 km |\n|---|---|---|---|---|\n' + '\n'.join('| %s | %s | %s (%s km raw) | %s | %s |' % (name[d[0]], d[1], d[3], th(int(d[5])), d[6], d[7]) for d in dims)
T['failed'] = '\n'.join('    ' + l for l in num['sheet_failed'])
t = open(D + 'README.src.md', encoding='utf-8').read(); keys = set(re.findall(r'@@N:(\w+)@@', t)); assert keys <= set(N), keys - set(N)
for k in keys: t = t.replace('@@N:%s@@' % k, str(N[k]))
for k in set(re.findall(r'@@TABLE:(\w+)@@', t)): t = t.replace('@@TABLE:%s@@' % k, T[k])
chk = D + 'checkers.md'; t = t.replace('@@CHECKERS@@\n', open(chk, encoding='utf-8').read() if os.path.exists(chk) else '')
assert '@@' not in t, 'a mark is left in the write-up'; open(D + 'README.md', 'w', encoding='utf-8').write(t); print('README.md: %d words; %d figures and lines filled in' % (len(t.split()), len(keys)))
