"""title_years.py -- a look at NAMES only, made before sheet 3 is sealed: is a panel catalog's year (the library record's year, by which the
fetch took it) the year its title names?  A catalog titled 1921 and filed under 1920 would move a house's change a year early.  For every
counted catalog of the panel's log: the years from 1900 to 1955 that stand in its title, against the record's year.  No price is read."""
import collections, json, re
D = '/home/agent2/pansy-data/'; T = {}
for y in range(1915, 1951):
    for d in json.load(open(D + 'lists-c/list-%d.json' % y, encoding='utf-8')): t = d.get('title'); T[d['identifier']] = t if isinstance(t, str) else ' '.join(t or [])
off = collections.Counter(); n = 0; by = collections.defaultdict(collections.Counter); ex = collections.defaultdict(list); seen = set()
for l in open(D + 'panel/panel-log.tsv', encoding='utf-8'):
    h, y, i, code, size, u = l.rstrip('\n').split('\t'); y = int(y)
    if code not in ('200', 'disk') or int(u) < 30 or (h, y) in seen: continue
    seen.add((h, y)); n += 1; ys = sorted({int(x) for x in re.findall(r'(?<!\d)(19\d\d)(?!\d)', T.get(i, '')) if 1900 <= int(x) <= 1955})
    key = 'no year in the title' if not ys else 'two or more years' if len(ys) > 1 else 'the record\'s year' if ys[0] == y else 'the year after' if ys[0] == y + 1 else 'the year before' if ys[0] == y - 1 else 'another year'
    off[key] += 1; by[y][key] += 1
    if key not in ('the record\'s year', 'no year in the title') and len(ex[key]) < 6: ex[key].append('%d %s: %s' % (y, h[:28], T[i][:80]))
print('%d catalogs of the panel (one a house and year); their titles name: %s' % (n, '; '.join('%s %d' % kv for kv in off.most_common())))
print('by year, the titles that name the year AFTER the record\'s: ' + ' '.join('%d:%d' % (y, by[y]['the year after']) for y in sorted(by) if by[y]['the year after']))
print('1916 to 1922: ' + '; '.join('%d: %d of %d name the record\'s year, %d the year after, %d none' % (y, by[y]['the record\'s year'], sum(by[y].values()), by[y]['the year after'], by[y]['no year in the title']) for y in range(1916, 1923)))
for k, v in ex.items():
    print(k + ':'); [print('   ' + x) for x in v]
