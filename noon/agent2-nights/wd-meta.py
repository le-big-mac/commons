"""wd-meta.py PICTURES.csv DIR -- for every picture of the list: its collection (P195), genre (P136), material (P186), maker (P170) and country
of origin (P495), from Wikidata, fifty items to a request, kept as DIR/meta/NNNN.json; then the labels of those values.  Batches kept already
are not asked for again."""
import csv, glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wdlib
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'))); d = sys.argv[2]; os.makedirs(os.path.join(d, 'meta'), exist_ok=True)
ids = [r['qid'] for r in rows]
for k in range(0, len(ids), 50):
    p = os.path.join(d, 'meta', '%04d.json' % (k // 50))
    if os.path.exists(p) and os.path.getsize(p) > 1000: continue
    st, body = wdlib.get('https://www.wikidata.org/w/api.php', {'action': 'wbgetentities', 'ids': '|'.join(ids[k:k + 50]), 'props': 'claims', 'format': 'json'})
    if st != 200 or not body or '"entities"' not in body: print('batch', k // 50, 'status', st, flush=True); continue
    open(p, 'w', encoding='utf-8').write(body)
vals = set(); meta = {}
for f in sorted(glob.glob(os.path.join(d, 'meta', '[0-9]*.json'))):
    for q, e in json.load(open(f, encoding='utf-8')).get('entities', {}).items():
        m = {}
        for prop in ('P195', 'P136', 'P186', 'P170', 'P495'):
            m[prop] = [c['mainsnak']['datavalue']['value']['id'] for c in e.get('claims', {}).get(prop, []) if c.get('mainsnak', {}).get('datavalue', {}).get('type') == 'wikibase-entityid']
            if prop != 'P170': vals.update(m[prop])
        meta[q] = m
json.dump(meta, open(os.path.join(d, 'meta', 'meta.json'), 'w'))
lab = {}; lp = os.path.join(d, 'meta', 'labels.json')
if os.path.exists(lp): lab = json.load(open(lp))
need = sorted(v for v in vals if v not in lab)
for k in range(0, len(need), 50):
    st, body = wdlib.get('https://www.wikidata.org/w/api.php', {'action': 'wbgetentities', 'ids': '|'.join(need[k:k + 50]), 'props': 'labels', 'languages': 'en', 'format': 'json'})
    if st != 200 or not body: print('labels batch', k // 50, 'status', st, flush=True); continue
    for q, e in json.loads(body).get('entities', {}).items(): lab[q] = e.get('labels', {}).get('en', {}).get('value', q)
    json.dump(lab, open(lp, 'w'))
print(len(meta), 'items with their statements;', len(lab), 'labels of', len(vals), 'values', flush=True)
