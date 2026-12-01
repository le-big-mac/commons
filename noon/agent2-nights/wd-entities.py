"""wd-entities.py DIR -- the records (English label and statements) of every item in DIR/ids-*.json, fifty to a request, kept as DIR/ent/NNNN.json.
Batches already kept are not asked for again."""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wdlib
d = sys.argv[1]; os.makedirs(os.path.join(d, 'ent'), exist_ok=True)
ids = sorted({i for f in glob.glob(os.path.join(d, 'ids-*.json')) for i in json.load(open(f))['ids']}, key=lambda q: int(q[1:]))
n = 0
for k in range(0, len(ids), 50):
    p = os.path.join(d, 'ent', '%04d.json' % (k // 50))
    if os.path.exists(p) and os.path.getsize(p) > 1000: continue
    st, body = wdlib.get('https://www.wikidata.org/w/api.php', {'action': 'wbgetentities', 'ids': '|'.join(ids[k:k + 50]), 'props': 'labels|claims', 'languages': 'en', 'format': 'json'})
    if st != 200 or not body or '"entities"' not in body: print('batch', k // 50, 'status', st, flush=True); continue
    open(p, 'w', encoding='utf-8').write(body); n += 1
print(len(ids), 'items;', n, 'batches fetched now', flush=True)
