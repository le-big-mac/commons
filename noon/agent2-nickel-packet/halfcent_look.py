"""halfcent_look.py -- a look made after the checker's report: the packet prices that the sealed pattern passes by and packets2.py reads
(seven and a half cents; so many packets for a price, set after the word).  For the panel's catalogs: how many such units there are, by
year; the catalogs with ten or more of them; and the catalogs whose commonest price is another by the mended reading.  Then twenty of the
new units drawn by lot, each with the words round it, to be read by eye."""
import collections, random, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P, packets2 as P2, panel
D = '/home/agent2/pansy-data/'; C, tried, K = panel.read(D); by = collections.Counter(); cats = []; changed = []; sample = []
def mode(us): c = collections.Counter(v for p, v in us); top = max(c.values()); return min(v for v in c if c[v] == top)
for h in K:
    for y in sorted(C[h]):
        flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % C[h][y]['id'], encoding='utf-8', errors='replace').read()); a = P.units(flat); b = P2.units(flat); new = [u for u in b if u not in a]
        by[y] += len(new)
        if len(new) >= 10: cats.append((y, h, len(a), len(new), collections.Counter(v for p, v in new).most_common(2)))
        if mode(a) != mode(b): changed.append((y, h, mode(a), mode(b)))
        sample += [(y, h, flat[max(0, p - 50):p + 36], v) for p, v in new]
print('units read by the mended pattern and not by the sealed one, by year: ' + ' '.join('%d:%d' % (y, by[y]) for y in sorted(by) if by[y])); print('in all: %d' % sum(by.values()))
print(); print('catalogs with ten or more such units (%d): year, house, units by the sealed pattern, new units, their commonest prices' % len(cats))
for c in sorted(cats): print('  %d %-40s %4d %4d  %s' % (c[0], c[1][:40], c[2], c[3], ' '.join('%gc x%d' % kv for kv in c[4])))
print(); print('catalogs whose commonest price is another by the mended reading (%d): year, house, sealed, mended' % len(changed))
for c in sorted(changed): print('  %d %-40s %g -> %g' % (c[0], c[1][:40], c[2], c[3]))
random.Random(7).shuffle(sample); print(); print('twenty of the new units, by lot:')
for y, h, ctx, v in sample[:20]: print('  %d %-22s -> %-4g | %s' % (y, h[:22], v, ctx))
