"""compose.py PICTURES.csv DIR -- what the nights and the others are made of, period by period: collections, genres, materials (from Wikidata's
statements, fetched by wd-meta.py).  Prints; changes nothing."""
import collections, csv, json, os, sys
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); d = sys.argv[2]
meta = json.load(open(os.path.join(d, 'meta', 'meta.json'))); lab = json.load(open(os.path.join(d, 'meta', 'labels.json')))
L = lambda q: lab.get(q, q)
for prop, name in (('P195', 'collection'), ('P136', 'genre'), ('P186', 'material'), ('P495', 'country of origin')):
    print('== ' + name)
    for kind in ('night', 'other'):
        R = [r for r in rows if r['kind'] == kind]; c = collections.Counter()
        for r in R:
            v = meta.get(r['qid'], {}).get(prop, [])
            for x in (v[:1] or ['(none stated)']): c[L(x)] += 1
        print('  %-6s %4d | ' % (kind, len(R)) + '; '.join('%s %d' % (k[:34], n) for k, n in c.most_common(9)))
print('== genre by period: share with landscape art, marine art or cityscape stated')
OUT = {'landscape art', 'marine art', 'cityscape', 'landscape painting', 'seascape', 'nocturne'}
for k in 'ABCDEFGHIJ':
    s = []
    for kind in ('night', 'other'):
        R = [r for r in rows if r['kind'] == kind and r['period'] == k]
        n = sum(any(L(x) in OUT for x in meta.get(r['qid'], {}).get('P136', [])) for r in R); g = sum(bool(meta.get(r['qid'], {}).get('P136')) for r in R)
        s.append('%s %d of %d (a genre stated for %d)' % (kind, n, len(R), g))
    print('  %s: %s' % (k, '; '.join(s)))
