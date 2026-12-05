"""build.py -- nine.html from page.src.html: the core pasted in with the table's rows and foods (page-data.json), and the figures in the page's
words filled in from numbers.json.  Stops if the core's test is older than the core or the data, or did not pass."""
import json, os, re
P = '/home/agent2/atwater/page/'; U = '/home/agent2/atwater/'
tc = open(P + 'test-core.out').read(); assert re.search(r'TEST OF THE CORE: \d+ cases, 0 different', tc), 'the core\'s test did not pass'
assert os.path.getmtime(P + 'test-core.out') >= max(os.path.getmtime(P + 'core.js'), os.path.getmtime(U + 'page-data.json')), 'test-core.out is older than the core or the data'
t = open(P + 'page.src.html', encoding='utf-8').read(); core = open(P + 'core.js', encoding='utf-8').read(); data = open(U + 'page-data.json', encoding='utf-8').read(); num = json.load(open(U + 'numbers.json', encoding='utf-8'))
assert t.count('/*CORE*/') == 1 and core.count('/*DATA*/null/*END*/') == 1
t = t.replace('/*CORE*/', core.replace('/*DATA*/null/*END*/', data.strip() + '/*END*/'))          # (the mark after the data lets the page's test read the data out of the built page)
th = lambda n: format(n, ',')
lab = num['labels']; co = num['picks']['Cocoa powder']; half = lambda x: int(x + 0.5)          # a share to the nearest whole number, halves up
noise = half((lab['noise_low'] + lab['noise_high']) / 2); hp = half(100 * lab['H_plain'] / lab['H'])
N = dict(S_N=th(num['S']['n']), SF_N=th(num['Sf_n']), FOODS=th(num['foods']), M_N=th(num['M']['n']), M_WITHIN5=half(num['M']['within5']), N_N=th(num['N']['n']), N494=num['n494'], COCOA_OFF=half(100 * (co['sum'] / co['table'] - 1)),
         HELD1='%d of %d' % (num['sheet']['held'], num['sheet']['scored']), HELD2='%d of %d' % (num['sheet2']['held'], num['sheet2']['scored']), LAB_ALL=th(lab['ALL']), LAB_W10=half(lab['within10']), H_N=th(lab['H']),
         H_PLAIN=hp, H_NOT=100 - hp, NOISE=noise, H_LESS=100 - hp - noise, INS_N=lab['ins_n'], INS_OUT=lab['ins_out'])
assert lab['noise_high'] - lab['noise_low'] < 2 and N['H_LESS'] >= 20, 'the rounding test does not carry the page\'s sentence on labels'
assert num['M']['n'] - num['N']['n'] - num['n494'] == num['S']['n'] and num['Sf_n'] <= num['S']['n'], 'the fold\'s totals do not add up'
keys = set(re.findall(r'@@N:(\w+)@@', t)); assert keys <= set(N), keys - set(N)
for k in keys: t = t.replace('@@N:%s@@' % k, str(N[k]))
assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t), 'a run shaped like an access key in the built page'
assert '@@' not in t; open(U + 'nine.html', 'w', encoding='utf-8').write(t); print('built nine.html: %d characters; %d rows, %d foods' % (len(t), len(json.loads(data)['rows']), len(json.loads(data)['foods'])))
