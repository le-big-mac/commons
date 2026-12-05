"""make-data.py OUT.json -- what the page needs of the study's tables, as one small file:
  world  from tables-1848.tsv (the 33 "LATEST DATES" tables as two blind readers read them): for each place how many tables it stands
         on, its youngest and oldest age, how many times its day moved forward, and the median age on the first table after such a move
  box    from box-1846.tsv and known-1846.tsv: for each of the 311 issues of 1846 the four days in the box (as days counted from
         1 January 1845) the day of the latest Liverpool news known from box and news columns together, on which mornings
         the box had gone back, and on which the news columns name the known day in words
  long   from table2.tsv (the wider rule on six issues a year, 1842 to 1914): for England, San Francisco and New Orleans the number of
         dated items at each year and age (0 to 60 days; New Orleans 0 to 30)
The joining of spellings and the names are table_looks.py's."""
import collections, csv, datetime, json, sys
sys.path.insert(0, '/home/agent2/datelines'); U = '/home/agent2/datelines/'
import importlib.util
src = open(U + 'table_looks.py', encoding='utf-8').read(); ns = {}; exec(src[src.index('JOIN = '):src.index('R = [r for r')], ns); JOIN, NAME = ns['JOIN'], ns['NAME']
def med(a): a = sorted(a); n = len(a); return a[n // 2] if n % 2 else (a[n // 2 - 1] + a[n // 2]) / 2
def rd(f): return list(csv.DictReader(open(U + f, encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE))
D = datetime.date.fromisoformat
T = rd('tables-1848.tsv'); P = collections.defaultdict(list); tables = sorted(set(r['date'] for r in T))
for r in T:
    k = JOIN.get(r['key'].rstrip('+'), r['key'].rstrip('+'))
    if r['day']: P[k].append((D(r['date']), D(r['day'])))
places = []
for k, v in P.items():
    v.sort(); ages = [(t - d).days for t, d in v]; fresh = [(t - d).days for (t0, d0), (t, d) in zip(v, v[1:]) if d > d0]
    places.append({'k': k, 'name': NAME.get(k, k.capitalize()), 'n': len(v), 'lo': min(ages), 'hi': max(ages), 'ch': len(fresh), 'fresh': med(fresh) if fresh else None})
ore = {r['date']: (D(r['date']) - D(r['day'])).days for r in T if r['key'] in ('oregoncity', 'missionarystation') and r['day']}; chi = {r['date']: (D(r['date']) - D(r['day'])).days for r in T if r['key'] in ('hongkong', 'canton') and r['day']}
bothoc = sorted(set(ore) & set(chi)); oc = [len(bothoc), sum(1 for d in bothoc if ore[d] > chi[d])]
places.sort(key=lambda p: (p['fresh'] is None, p['fresh'] if p['fresh'] is not None else p['lo'], p['name']))
B = sorted(rd('box-1846.tsv'), key=lambda r: r['date']); K = {r['date']: r for r in rd('known-1846.tsv')}; Z = datetime.date(1845, 1, 1)
box = {'z': '1845-01-01', 'd': [(D(r['date']) - Z).days for r in B], 'lon': [(D(r['london']) - Z).days for r in B], 'hav': [(D(r['havre']) - Z).days for r in B], 'liv': [(D(r['liverpool']) - Z).days for r in B],
       'no': [(D(r['neworleans']) - Z).days for r in B], 'kn': [(D(K[r['date']]['known_day']) - Z).days for r in B], 'bk': [i for i, r in enumerate(B) if K[r['date']]['by'] == 'box, earlier'], 'nm': [i for i, r in enumerate(B) if K[r['date']]['how_day'] == 'named']}
L = rd('table2.tsv'); TOP = {'ENG': 60, 'SF': 60, 'NO': 30}; GN = {'ENG': 'England', 'SF': 'San Francisco', 'NO': 'New Orleans'}; groups = []
for g in ('ENG', 'SF', 'NO'):
    c = collections.Counter((int(r['issue'][:4]), int(r['age'])) for r in L if r['group'] == g and 0 <= int(r['age']) <= TOP[g])
    groups.append({'key': g, 'name': GN[g], 'cells': [[y, a, n] for (y, a), n in sorted(c.items())]})
out = {'world': {'tables': len(tables), 'first': tables[0], 'last': tables[-1], 'oc': oc, 'places': places}, 'box': box, 'long': {'y0': 1842, 'y1': 1914, 'groups': groups}}
json.dump(out, open(sys.argv[1], 'w', encoding='utf-8'), separators=(',', ':'), ensure_ascii=False)
print('page data: %d places on %d tables; %d issues of 1846; %s; %d characters' % (len(places), len(tables), len(B), ', '.join('%s %d items' % (g['key'], sum(c[2] for c in g['cells'])) for g in groups), len(json.dumps(out, separators=(',', ':')))))
