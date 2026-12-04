"""union.py QUERIES-DIR OUT.json -- every scan that any of the hit lists names, once, with what the lists say about it (not its words):
identifier, title, year, creator, collections, and which lists name it.  Prints counts of scans only."""
import sys, os, json, glob, re, collections
d, out = sys.argv[1], sys.argv[2]; U = {}
for p in sorted(glob.glob(os.path.join(d, '*-p*.json'))):
    name = re.sub(r'-p\d+\.json$', '', os.path.basename(p))
    for h in json.load(open(p, encoding='utf-8'))['response']['body']['hits']['hits']:
        f = h['fields']; i = f['identifier']
        u = U.setdefault(i, dict(identifier=i, basename=f.get('file_basename'), title=f.get('title'), year=f.get('year'), date=f.get('date'), creator=f.get('creator'), collection=f.get('collection'), lists=[], pages={}))
        if name not in u['lists']: u['lists'].append(name)
        u['pages'].setdefault(name, []).append(f.get('page_num'))
        u.setdefault('snippets', {}).setdefault(name, []).extend((h.get('highlight') or {}).get('text') or [])
json.dump(sorted(U.values(), key=lambda u: u['identifier']), open(out, 'w', encoding='utf-8'), indent=0)
print('%d scans in all' % len(U))
c = collections.Counter(len(u['lists']) for u in U.values()); print('named by so many lists:', sorted(c.items()))
print('with a year: %d; without: %d' % (sum(1 for u in U.values() if u['year']), sum(1 for u in U.values() if not u['year'])))
print('in widest only:', sum(1 for u in U.values() if u['lists'] == ['widest']), '| in neither fall-long nor fail-long:', sum(1 for u in U.values() if 'fall-long' not in u['lists'] and 'fail-long' not in u['lists']), '| in both of those:', sum(1 for u in U.values() if 'fall-long' in u['lists'] and 'fail-long' in u['lists']))
print('more than one hit of a list in one scan:', sum(1 for u in U.values() if any(len(v) > 1 for v in u['pages'].values())))
