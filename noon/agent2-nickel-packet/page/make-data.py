"""make-data.py OUT.json [PANELDIR] -- the page's data, part 1: for each even year from 1890 to 1950 the catalogs the lot drew and counted, each with
its item name at the Internet Archive, its title and house as the library's record gives them, how many packet prices the pattern found
in it and which price is the commonest (as score.py counts: of two equally common the lower); and the year's consumer price index.
Every count is made from the texts again and held against score-1.out."""
import collections, json, os, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
D = '/home/agent2/pansy-data/'; U = '/home/agent2/pansy/'; Y = list(range(1890, 1951, 2)); out = dict(years=[])
S = {}
for l in open(U + 'score-1.out', encoding='utf-8'):
    m = re.match(r'^(\d{4}) +(\d+) +(\d+) +(\d+) +(\d+) \|', l)
    if m: S[int(m.group(1))] = tuple(int(x) for x in m.groups()[1:])
cpi = {int(l.split('\t')[0]): float(l.split('\t')[1]) for l in open(U + 'cpi-1880-1950.tsv', encoding='utf-8') if not l.startswith('#')}
def clean(t): t = re.sub(r'\s+', ' ', t if isinstance(t, str) else ' '.join(t or [])).strip(); return t if len(t) <= 90 else t[:87].rsplit(' ', 1)[0] + '…'
for y in Y:
    rec = {d['identifier']: d for d in json.load(open(D + 'lists-c/list-%d.json' % y, encoding='utf-8'))}; cats = []
    for l in open(D + 'text/scored-%d.tsv' % y, encoding='utf-8'):
        i, code, size, n = l.rstrip('\n').split('\t')
        if code != '200' or int(n) < 30 or len(cats) >= 10: continue
        us = P.units(re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read())); c = collections.Counter(v for p, v in us); top = max(c.values()); mode = min(v for v in c if c[v] == top)
        r = rec.get(i, {}); cr = r.get('creator'); cr = cr[0] if isinstance(cr, list) else (cr or '')
        cats.append(dict(id=i, t=clean(r.get('title', '')), h='' if 'Henry G. Gilbert' in cr else clean(cr), n=len(us), m=mode, at=c[mode]))
    k = len(cats); n5 = sum(c['m'] == 5 for c in cats); n10 = sum(c['m'] == 10 for c in cats); hi = sum(c['m'] > 10 for c in cats); assert (k, n5, n10, n10 + hi) == S[y], (y, k, n5, n10, hi, S[y])
    out['years'].append(dict(y=y, cats=cats))
out['cpi'] = {str(y): cpi[y] for y in range(1890, 1951)}          # the consumer price index of every year (1967 = 100 in the source's table; the page shows it with 1890 as 100)
# part 2: the houses followed year by year (panel.py), in the order of the year in which each left five cents: first the houses that never
# had five cents as their commonest price, then by the year of the first catalog at ten cents or more that follows one at five, then the
# houses that kept five cents to their last catalog.  PD is the folder that holds panel/panel-log.tsv (the made-up one for a trial).
PD = sys.argv[2].rstrip('/') + '/' if len(sys.argv) > 2 else D
if os.path.exists(PD + 'panel/panel-log.tsv'):
    import panel2 as panel          # the mended pattern: the sealed one and, besides, the seven-and-a-half-cent packets of 1919 (three squares of that year differ)
    C, tried, K = panel.read(PD); PY = list(range(1915, 1951)); hs = []
    for h in K:
        m = [C[h][y]['mode'] if y in C[h] else 0 for y in PY]; got = [(y, C[h][y]['mode']) for y in PY if y in C[h]]
        u = [C[h][y]['n'] if y in C[h] else 0 for y in PY]; f = [round(C[h][y]['s5'] * C[h][y]['n']) if y in C[h] else 0 for y in PY]          # each catalog's packet prices, and how many of them stand at five cents
        left = next((y for (y0, m0), (y, m1) in zip(got, got[1:]) if m0 == 5 and m1 > 5), None)          # the first catalog with a higher commonest price that follows one at five cents
        ever5 = any(v == 5 for y, v in got); key = (0, got[0][0]) if not ever5 else (1, left) if left else (2, 0)
        hs.append(dict(h=h, m=m, u=u, f=f, left=left or 0, key=key))
    hs.sort(key=lambda o: (o['key'], o['h'])); out['panel'] = dict(y0=PY[0], houses=[dict(h=o['h'], m=o['m'], u=o['u'], f=o['f'], left=o['left']) for o in hs])
json.dump(out, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
if 'panel' in out: print('the panel: %d houses kept' % len(out['panel']['houses']))
print('%d years, %d catalogs; without a title %d, without a house %d' % (len(out['years']), sum(len(r['cats']) for r in out['years']), sum(not c['t'] for r in out['years'] for c in r['cats']), sum(not c['h'] for r in out['years'] for c in r['cats'])))
