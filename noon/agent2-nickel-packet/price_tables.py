"""price_tables.py OUTDIR -- what the counts rest on, without the catalogs' texts (which are the Internet Archive's): for every counted
catalog its item name, how many packet prices the pattern found, its commonest price and how many units stand at each price.
  OUTDIR/prices-lot.tsv    the catalogs drawn by lot (sheet 1: every second year 1890 to 1950; sheet 4: 1880 to 1889, 1891, 1893)
  OUTDIR/prices-panel.tsv  the houses followed year by year (sheet 3), with the house's name as the library's record gives it
  OUTDIR/prices-panel-mended.tsv  the same catalogs read by the mended pattern (packets2.py)
  OUTDIR/fetched/             the fetches' own logs (item, answer, size, units): scored-YEAR.tsv and panel-log.tsv, copied"""
import collections, os, re, shutil, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
D = '/home/agent2/pansy-data/'; O = sys.argv[1].rstrip('/') + '/'; os.makedirs(O + 'fetched', exist_ok=True)
def row(i):
    c = collections.Counter(v for p, v in P.units(re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()))); top = max(c.values())
    return sum(c.values()), min(v for v in c if c[v] == top), ' '.join('%d:%d' % kv for kv in sorted(c.items()))
out = ['#year\titem\tunits\tcommonest price in cents\tunits at each price (cents:units)']; years = sorted(set(range(1880, 1890)) | {1891, 1893} | set(range(1890, 1951, 2)))
for y in years:
    k = 0; shutil.copyfile(D + 'text/scored-%d.tsv' % y, O + 'fetched/scored-%d.tsv' % y)
    for l in open(D + 'text/scored-%d.tsv' % y, encoding='utf-8'):
        i, code, size, n = l.rstrip('\n').split('\t')
        if code != '200' or int(n) < 30 or k >= 10: continue
        k += 1; u, m, s = row(i); assert u == int(n); out.append('%d\t%s\t%d\t%d\t%s' % (y, i, u, m, s))
open(O + 'prices-lot.tsv', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); nl = len(out) - 1
out = ['#house\tyear\titem\tunits\tcommonest price in cents\tunits at each price (cents:units)']; seen = set(); shutil.copyfile(D + 'panel/panel-log.tsv', O + 'fetched/panel-log.tsv')
for l in open(D + 'panel/panel-log.tsv', encoding='utf-8'):
    h, y, i, code, size, n = l.rstrip('\n').split('\t')
    if code not in ('200', 'disk') or int(n) < 30 or (h, y) in seen: continue
    seen.add((h, y)); u, m, s = row(i); assert u == int(n); out.append('%s\t%s\t%s\t%d\t%d\t%s' % (h, y, i, u, m, s))
open(O + 'prices-panel.tsv', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
# the same catalogs by the mended pattern (packets2.py: seven and a half cents is read as well)
import packets2 as P2
out2 = ['#house\tyear\titem\tunits by the mended pattern\tcommonest price in cents\tunits at each price (cents:units)']
for l in out[1:]:
    h, y, i = l.split('\t')[:3]; c = collections.Counter(v for p, v in P2.units(re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()))); top = max(c.values())
    out2.append('%s\t%s\t%s\t%d\t%g\t%s' % (h, y, i, sum(c.values()), min(v for v in c if c[v] == top), ' '.join('%g:%d' % kv for kv in sorted(c.items()))))
open(O + 'prices-panel-mended.tsv', 'w', encoding='utf-8').write('\n'.join(out2) + '\n'); print('prices-lot.tsv: %d catalogs; prices-panel.tsv: %d catalogs (of every house with one, kept or not); %d logs copied' % (nl, len(out) - 1, len(years) + 1))
