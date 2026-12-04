"""made_up.py WORLD SEED OUT-PRINTINGS.json OUT-EYE.json -- a made-up history of the sentence in print, for trying the sheet's scorer before the
real paragraphs are opened.  Every printing copies an earlier one, all places at once.  WORLD is
  one     "fail" is born in one funeral address of 1865 (with "which I deem" and the slave power), a best-selling life of 1866 copies it and adds
          "and it shall", a book of 1901 makes "The possibility ... it shall never"; nobody slips otherwise;
  many    no such births: at every copying the word slips between fall and fail 3 times in 100, either way, at both places, whatever the form;
  saying  a copy that quotes the sentence ALONE turns fall into fail 15 times in 100; otherwise slips are 5 in 1000;
  strong  the same with 60 in 100, and after 1894 whoever prints the sentence with its neighbours copies the edition of that year.
The recognised word differs from the printed one once in 100 scans.  Nothing here is fitted to anything."""
import sys, json, random
world, seed, outp, oute = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]; rng = random.Random(seed)
def flip(w): return 'fail' if w == 'fall' else 'fall'
ORIG = dict(word='fall', cause='we believe', goes='it shall not', opens='probability', later='fail', ought='ought not to', marks=[])
pool = [dict(ORIG, year=1840, name='pamphlet')]; rows = []
SEEDS = {1861: dict(ORIG, cause='which we deem'), 1894: dict(ORIG)}
if world == 'one':
    SEEDS.update({1865: dict(ORIG, word='fail', cause='which i deem', marks=['slave power', 'simpson']), 1866: dict(ORIG, word='fail', cause='which i deem', goes='and it shall not', marks=['slave power', '1859']),
                  1896: dict(ORIG, word='fail'), 1901: dict(ORIG, word='fail', cause='which we believe', goes='it shall never', opens='possibility')})
for year in range(1841, 2021):
    n = 2 + (25 if year == 1865 else 0) + (10 if 1866 <= year <= 1870 else 0) + (12 if year == 1909 else 0) + (3 if year > 1880 else 0) + (2 if year > 1950 else 0)
    born = []
    if year in SEEDS: born.append(dict(SEEDS[year], year=year, name='seed %d' % year, heavy=True))
    for k in range(n):
        cands = [p for p in pool if year - p['year'] <= 60] or pool
        par = rng.choices(cands, weights=[(8 if p.get('heavy') else 1) * (3 if year - p['year'] < 8 else 1) for p in cands])[0]
        c = dict(par, year=year, name='p%d-%d' % (year, k), marks=list(par['marks'])); c.pop('heavy', None)
        c['form'] = 'alone' if rng.random() < (0.3 if year < 1900 else 0.6) else 'with neighbours'
        if world == 'many':
            if rng.random() < 0.03: c['word'] = flip(c['word'])
            if rng.random() < 0.03: c['later'] = flip(c['later'])
        if world == 'strong' and year > 1894 and c['form'] == 'with neighbours': c.update(dict(ORIG, marks=[]))
        if world in ('saying', 'strong'):
            if c['word'] == 'fall' and rng.random() < ((0.6 if world == 'strong' else 0.15) if c['form'] == 'alone' else 0.005): c['word'] = 'fail'
            elif c['word'] == 'fail' and rng.random() < 0.005: c['word'] = 'fall'
            if rng.random() < 0.005: c['later'] = flip(c['later'])
        born.append(c)
    for c in born:
        c.setdefault('form', 'with neighbours'); pool.append(c)
        restricted = c['year'] >= 1950 and rng.random() < 0.5; ns = 1 if rng.random() > 0.15 else rng.choice([2, 3])
        sw = [c['word'] if rng.random() > 0.01 else flip(c['word']) for _ in range(ns)]; word = max(set(sw), key=sw.count) if len(set(sw)) == 1 or sw.count(sw[0]) != ns / 2 else 'mixed'
        r = dict(title=c['name'], year=c['year'], n_scans=ns, ids=[c['name']], restricted_only=restricted, sources=['search line'] if restricted else ['paragraph'], scan_words=sw, marks=c['marks'] if not restricted else [], truth=c['word'],
                 word=word, ought=c['ought'], cause=c['cause'] if not restricted else 'unknown', goes=c['goes'] if not restricted else 'unknown', opens=c['opens'] if not restricted else 'unknown',
                 later=(c['later'] if c['form'] == 'with neighbours' and rng.random() < 0.6 else 'absent') if not restricted else 'unknown', form=c['form'] if not restricted else 'unknown')
        rows.append(r)
opn = [r for r in rows if not r['restricted_only']]; E = {}
def see(r): return r['truth'] if rng.random() > 0.02 else 'cannot read'
for s, w in (('A', 'fail'), ('B', 'fall')):
    for r in rng.sample([r for r in opn if r['word'] == w], min(40, len([r for r in opn if r['word'] == w]))): E[r['ids'][0]] = dict(sample=s, ocr=w, reader1=see(r), reader2=see(r))
for r in opn:
    if r['year'] <= 1864 and r['word'] == 'fail': E[r['ids'][0] + '#C'] = dict(sample='C', ocr='fail', reader1=see(r), reader2=see(r))
    if r['title'] == 'seed 1865': E[r['ids'][0] + '#D'] = dict(sample='D', ocr=r['word'], reader1=r['truth'], reader2=r['truth'])
json.dump(dict(printings=rows), open(outp, 'w')); json.dump(E, open(oute, 'w'))
