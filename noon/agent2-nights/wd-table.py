"""wd-table.py DIR OUT.csv -- from the kept records: the NIGHTS (a painting, an English label with a night word, a picture, a date of making
known to the year, 1500 to 1929), one row each: qid, label, year, period, file (the picture's name on Wikimedia Commons), collection, words.
Prints the counts.  Reads the records as data only."""
import csv, glob, json, os, re, sys, collections
d, out = sys.argv[1], sys.argv[2]
NIGHT = re.compile(r'\b(night|moonlight|moonlit|nocturne|midnight)\b', re.I)
PERIODS = [('A', 1500, 1599), ('B', 1600, 1649), ('C', 1650, 1699), ('D', 1700, 1749), ('E', 1750, 1799), ('F', 1800, 1824), ('G', 1825, 1849), ('H', 1850, 1874), ('I', 1875, 1899), ('J', 1900, 1929)]
def period(y): return next((k for k, a, b in PERIODS if a <= y <= b), '')
def first(claims, p):
    for c in claims.get(p, []):
        v = c.get('mainsnak', {}).get('datavalue', {}).get('value')
        if v is not None: return v
    return None
rows, why = [], collections.Counter()
for f in sorted(glob.glob(os.path.join(d, 'ent', '*.json'))):
    for q, e in json.load(open(f, encoding='utf-8')).get('entities', {}).items():
        label = e.get('labels', {}).get('en', {}).get('value', ''); cl = e.get('claims', {})
        if not any(c.get('mainsnak', {}).get('datavalue', {}).get('value', {}).get('id') == 'Q3305213' for c in cl.get('P31', [])): why['not a painting'] += 1; continue
        if not NIGHT.search(label): why['no night word as a whole word'] += 1; continue
        img = first(cl, 'P18'); t = first(cl, 'P571')
        if not img: why['no picture'] += 1; continue
        if not t or t.get('precision', 0) < 9: why['no date to the year'] += 1; continue
        y = int(t['time'][:5])
        if not 1500 <= y <= 1929: why['outside 1500 to 1929'] += 1; continue
        coll = first(cl, 'P195'); why['kept'] += 1
        rows.append(dict(qid=q, label=label, year=y, period=period(y), file=img, collection=(coll or {}).get('id', ''), words=' '.join(sorted({w.lower() for w in NIGHT.findall(label)}))))
rows.sort(key=lambda r: (r['year'], int(r['qid'][1:])))
with open(out, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['qid', 'label', 'year', 'period', 'file', 'collection', 'words']); w.writeheader(); w.writerows(rows)
print(dict(why)); c = collections.Counter(r['period'] for r in rows); print('nights by period:', ' '.join('%s %d' % (k, c[k]) for k, _, _ in PERIODS))
