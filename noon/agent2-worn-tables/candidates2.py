"""candidates2.py SEARCHDIR FIRST.csv OUT.csv -- the SECOND set of scans, kept back until the first sheet was scored: every item of four more saved
searches (q3 navigators and pocket books, q4 antilogarithms, q5 table makers by name, q6 places of figures and squares) whose scanner is one of the
Archive's own book scanners and that is NOT among the first set's 390, in the order of the SHA-256 of the identifier."""
import csv, hashlib, json, os, re, sys
OK = re.compile(r'^((tt)?scribe|richc?\d|iasw?\d|iala\d|uoft\d|station\d)')
d, first, out = sys.argv[1:4]; old = {r['identifier'] for r in csv.DictReader(open(first, encoding='utf-8'))}; al = {}
for f in ('q3-navigators-and-pocket-books-to-1945.json', 'q4-antilogarithm-in-title.json', 'q5-table-makers-by-name-to-1945.json', 'q6-figure-places-squares-to-1945.json'):
    for r in json.load(open(os.path.join(d, f)))['response']['docs']:
        sc = r.get('scanner', ''); sc = sc if isinstance(sc, str) else ' '.join(sc)
        if OK.match(sc) and r['identifier'] not in old and r['identifier'] not in al: al[r['identifier']] = (f.split('-')[0], r, sc)
rows = sorted(al.items(), key=lambda kv: hashlib.sha256(kv[0].encode()).hexdigest())
with open(out, 'w', newline='', encoding='utf-8') as fo:
    w = csv.writer(fo); w.writerow(['identifier', 'search', 'pilot', 'year', 'pages', 'scanner', 'contributor', 'title'])
    for k, (q, r, sc) in rows:
        w.writerow([k, q, '', r.get('year', ''), r.get('imagecount', ''), sc, str(r.get('contributor', ''))[:60], str(r.get('title', ''))[:120].replace('\n', ' ')])
import collections
print(len(rows), 'candidates of the second set;', dict(collections.Counter(v[0] for v in al.values())))
