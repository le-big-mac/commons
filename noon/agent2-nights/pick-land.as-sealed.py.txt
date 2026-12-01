"""pick-land.py DIR PICTURES.csv NIGHTS-ALL.csv OUT.csv -- which day landscapes are fetched: for each period B to J as many as nights were taken,
from the query service's answer, without any item that is among the nights (taken or not) or among the others, or has a night word in its
English label: those with the lowest SHA-256 of the item number.  Fixed before any of them is fetched."""
import csv, hashlib, json, os, re, sys
d, pics, nights_csv, out = sys.argv[1:5]
NIGHT = re.compile(r'\b(night|moonlight|moonlit|nocturne|midnight)\b', re.I)
h = lambda q: hashlib.sha256(q.encode()).hexdigest()
P = list(csv.DictReader(open(pics, encoding='utf-8'))); used = {r['qid'] for r in P} | {r['qid'] for r in csv.DictReader(open(nights_csv, encoding='utf-8'))}
rows = []
for k in 'BCDEFGHIJ':
    n = sum(r['kind'] == 'night' and r['period'] == k for r in P); cand = {}
    for b in json.load(open(os.path.join(d, 'land-%s.json' % k), encoding='utf-8'))['results']['bindings']:
        q = b['p']['value'].rsplit('/', 1)[-1]; y = int(b['d']['value'][:4]); lab = b.get('l', {}).get('value', '')
        if q in used or NIGHT.search(lab): continue
        c = cand.setdefault(q, dict(qid=q, kind='land', year=y, period=k, label=lab, file=b['img']['value'].rsplit('/Special:FilePath/', 1)[-1])); c['year'] = min(c['year'], y)
    L = sorted(cand.values(), key=lambda r: h(r['qid']))[:n]; rows += L
    print('period %s: %d of %d candidates (nights taken: %d)' % (k, len(L), len(cand), n))
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['qid', 'kind', 'year', 'period', 'label', 'file']); w.writeheader(); w.writerows(rows)
print(len(rows), 'day landscapes to fetch')
