"""build.py -- ruler.html from page.src.html: the core pasted in with the page's data (page-data.json), and the figures in the page's words
filled in from numbers.json.  Stops if the core's test is older than the core or the data, or did not pass."""
import json, os, re
P = '/home/agent2/coast/page/'; U = '/home/agent2/coast/'
tc = open(P + 'test-core.out').read(); assert re.search(r'TEST OF THE CORE: \d+ cases, 0 different', tc), 'the core\'s test did not pass'
assert os.path.getmtime(P + 'test-core.out') >= max(os.path.getmtime(P + 'core.js'), os.path.getmtime(U + 'page-data.json')), 'test-core.out is older than the core or the data'
t = open(P + 'page.src.html', encoding='utf-8').read(); core = open(P + 'core.js', encoding='utf-8').read(); data = open(U + 'page-data.json', encoding='utf-8').read(); num = json.load(open(U + 'numbers.json', encoding='utf-8')); lab = json.load(open(U + 'label-totals.json', encoding='utf-8'))
assert t.count('/*CORE*/') == 1 and core.count('/*DATA*/null/*END*/') == 1
t = t.replace('/*CORE*/', core.replace('/*DATA*/null/*END*/', '/*DATA*/' + data.strip() + '/*END*/'))          # (the two marks let the page's test read the data out of the built page)
th = lambda n: format(int(round(n)), ','); half = lambda x: int(x + 0.5); pk = num['picks']; pd = json.loads(data); name = {c['code']: c['name'] for c in pd['countries']}
us_gap = abs(12383 * 1.609344 - pk['USA']['factbook'])
N = dict(VERTICES='%.1f' % (lab['vertices'] / 1e6), POLYS=th(lab['polygons']), WITHIN10=num['raw_wri_within10'], SET=num['set_n'], IMP_MIN_C=name[num['imp_min_c']], IMP_MAX=th(num['imp_max']), IMP_MAX_C=name[num['imp_max_c']],
         Q1='%.1f' % num['imp_q1'], Q3=th(num['imp_q3']), FINER=len(num['finer']), DIS_MIN=half(num['dis_factbook_min']), DIS_MAX=half(max(num['dis_factbook'])), US_GAP=int(us_gap) + 1,
         L05_RAW=half(100 * num['l05_raw_median']), HELD=['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen', 'Twenty'][num['sheet']['held']])
N.pop('DIS_MIN'); N.pop('DIS_MAX')
for c in ('ITA', 'CHL', 'USA', 'JPN', 'AUS'): N['FB_' + c] = th(pk[c]['factbook'])
WORDS = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen', 'Twenty']
N.update(FIN_RAW=th(pk['FIN']['raw']), PIECE_Q1='%.1f' % num['piece']['q1'], PIECE_Q3=th(num['piece']['q3']), FIT_R='%.1f' % num['fit']['r'], FIT_P10=half(100 * num['fit']['p10']), FIT_P90=half(100 * num['fit']['p90']),
         WRI_P10=half(100 * num['fit_wri']['p10']), WRI_P90=half(100 * num['fit_wri']['p90']), YARD=num['yard_km'], FAILED=WORDS[num['sheet']['failed']].lower())
assert num['mainland_pairs']['Chile'] == 21 and num['mainland_pairs']['mainland Australia'] == 21 and num['piece']['ratio'] > 5 and num['fit']['spread'] > 2.5 and num['fit_wri']['spread'] < 1.2, 'the look made on the checker\'s word does not carry the page\'s words'
assert all(x < 11 for x in num['dis_factbook'][:11]) and all(x > 8.5 for x in num['dis_factbook']) and abs(R16 := num['rulers'][10] - 16) < 1e-9, 'one pair in ten up to 16 km is not what the figures say'
assert num['imp_min'] < 0.75 and num['sheet']['scored'] == 20 and us_gap < 5 and 8.5 < num['dis_factbook_min'] < 10.5, 'the figures do not carry the page\'s words'
assert pk['ITA']['factbook'] > pk['CHL']['factbook'] and pk['JPN']['factbook'] > pk['AUS']['factbook'], 'the Factbook\'s two orders are not as the page says'
assert all(a > b for a, b in zip(pk['CHL']['L'], pk['ITA']['L'])) and all(a > b for a, b in zip(pk['AUS']['L'], pk['JPN']['L'])), 'one of the two does not turn round at every opening'
assert 6.5 < 88633 / 12383 < 7.5, 'the tidal shoreline is not seven times the general coastline'
keys = set(re.findall(r'@@N:(\w+)@@', t)); assert keys <= set(N), keys - set(N)
for k in keys: t = t.replace('@@N:%s@@' % k, str(N[k]))
assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t), 'a run shaped like an access key in the built page'
assert '@@' not in t; open(U + 'ruler.html', 'w', encoding='utf-8').write(t); print('built ruler.html: %d characters; %d countries' % (len(t), len(pd['countries'])))
