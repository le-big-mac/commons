"""farmer_look.py -- the counts behind three houses named in the write-up: how many of a catalog's units stand at 5 cents and at 10
cents, for Farmer Seed and Nursery Co, Hallawell Seed Company and Barteldes Seed Co, 1918 to 1921 (the panel's catalogs of those years),
with each catalog's item name, and the place of publication as the library's record gives it."""
import collections, json, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P, panel
D = '/home/agent2/pansy-data/'; C, tried, K = panel.read(D); PUB = {}
for y in range(1918, 1922):
    for d in json.load(open(D + 'lists-c/list-%d.json' % y, encoding='utf-8')): PUB[d['identifier']] = d.get('publisher', '')
for h in ('Farmer Seed and Nursery Co', 'Hallawell Seed Company', 'Barteldes Seed Co'):
    for y in range(1918, 1922):
        i = C[h][y]['id']; c = collections.Counter(v for p, v in P.units(re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read())))
        print('%s | %d | %s | units %d | at 5c %d | at 10c %d | published: %s' % (h, y, i, sum(c.values()), c[5], c[10], PUB.get(i, '') if isinstance(PUB.get(i, ''), str) else '; '.join(PUB[i])))
