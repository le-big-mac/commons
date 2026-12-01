"""wd-makers.py DIR -- the English names of the makers (P170) of the pictures whose statements are kept in DIR/meta/meta.json; kept as
DIR/meta/makers.json.  Fifty to a request, at the pace of wdlib."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wdlib
d = sys.argv[1]; meta = json.load(open(os.path.join(d, 'meta', 'meta.json'))); p = os.path.join(d, 'meta', 'makers.json')
lab = json.load(open(p)) if os.path.exists(p) else {}
need = sorted({v for m in meta.values() for v in m.get('P170', [])[:1] if v not in lab})
for k in range(0, len(need), 50):
    st, body = wdlib.get('https://www.wikidata.org/w/api.php', {'action': 'wbgetentities', 'ids': '|'.join(need[k:k + 50]), 'props': 'labels', 'languages': 'en', 'format': 'json'})
    if st != 200 or not body: print('batch', k // 50, 'status', st, flush=True); continue
    for q, e in json.loads(body).get('entities', {}).items(): lab[q] = e.get('labels', {}).get('en', {}).get('value', '')
    json.dump(lab, open(p, 'w'))
print(len(lab), 'makers named of', len({v for m in meta.values() for v in m.get('P170', [])[:1]}), flush=True)
