"""pick.py DIR NIGHTS-ALL.csv OUT.csv -- which pictures are fetched: fixed BEFORE any picture is, and by item number alone.
NIGHTS: of each period, all, or if there are more than 100 the 100 with the lowest SHA-256 of the item number ("Q123").
OTHERS: of each period, as many as the nights taken: from the query service's answer (paintings with a picture and a date in the period known to
the year), without any item that is among the nights or has a night word in its English label, the ones with the lowest SHA-256 of the item
number.  An item's year is its earliest date in the period; its picture the first the answer gives."""
import csv, hashlib, json, os, re, sys, collections
d, nights_csv, out = sys.argv[1], sys.argv[2], sys.argv[3]
NIGHT = re.compile(r'\b(night|moonlight|moonlit|nocturne|midnight)\b', re.I)
PERIODS = 'ABCDEFGHIJ'; CAP = 100
h = lambda q: hashlib.sha256(q.encode()).hexdigest()
nights = list(csv.DictReader(open(nights_csv, encoding='utf-8'))); allnight = {r['qid'] for r in nights}
rows = []
for k in PERIODS:
    N = sorted([r for r in nights if r['period'] == k], key=lambda r: h(r['qid']))[:CAP]
    for r in N: rows.append(dict(qid=r['qid'], kind='night', year=r['year'], period=k, label=r['label'], file=r['file']))
    j = json.load(open(os.path.join(d, 'othersp-%s.json' % k), encoding='utf-8'))['results']['bindings']; cand = {}
    for b in j:
        q = b['p']['value'].rsplit('/', 1)[-1]; y = int(b['d']['value'][:4]); lab = b.get('l', {}).get('value', '')
        f = b['img']['value'].rsplit('/Special:FilePath/', 1)[-1]
        if q in allnight or NIGHT.search(lab): continue
        c = cand.setdefault(q, dict(qid=q, kind='other', year=y, period=k, label=lab, file=f)); c['year'] = min(c['year'], y)
    O = sorted(cand.values(), key=lambda r: h(r['qid']))[:len(N)]
    rows += O; print('period %s: nights %d of %d; others %d of %d candidates' % (k, len(N), sum(r['period'] == k for r in nights), len(O), len(cand)))
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['qid', 'kind', 'year', 'period', 'label', 'file']); w.writeheader(); w.writerows(rows)
print(len(rows), 'pictures to fetch;', sum(r['kind'] == 'night' for r in rows), 'nights')
