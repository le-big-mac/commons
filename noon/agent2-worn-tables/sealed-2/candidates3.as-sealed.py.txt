"""candidates3.py SEARCHDIR OUT.csv -- a THIRD list, made after the first sheet was scored and the kept-back second list proved to hold only thirteen
short tables: every item of one more saved search (q7: 'trigonometry' or 'surveying' in the title, 1840 to 1930: textbooks, many with a table of
logarithms bound in at the back) whose scanner is one of the Archive's own and that is in neither earlier list, in the order of the SHA-256 of the identifier."""
import csv, hashlib, json, os, re, sys
OK = re.compile(r'^((tt)?scribe|richc?\d|iasw?\d|iala\d|uoft\d|station\d)')
d, out = sys.argv[1:3]; here = os.path.dirname(os.path.abspath(__file__))
old = {r['identifier'] for f in ('candidates.csv', 'candidates-2.csv') for r in csv.DictReader(open(os.path.join(here, f), encoding='utf-8'))}; al = {}
for r in json.load(open(os.path.join(d, 'q7-trigonometry-surveying-titles-1840-1930.json')))['response']['docs']:
    sc = r.get('scanner', ''); sc = sc if isinstance(sc, str) else ' '.join(sc)
    if OK.match(sc) and r['identifier'] not in old and r['identifier'] not in al: al[r['identifier']] = ('q7', r, sc)
rows = sorted(al.items(), key=lambda kv: hashlib.sha256(kv[0].encode()).hexdigest())
with open(out, 'w', newline='', encoding='utf-8') as fo:
    w = csv.writer(fo); w.writerow(['identifier', 'search', 'pilot', 'year', 'pages', 'scanner', 'contributor', 'title'])
    for k, (q, r, sc) in rows: w.writerow([k, q, '', r.get('year', ''), r.get('imagecount', ''), sc, str(r.get('contributor', ''))[:60], str(r.get('title', ''))[:120].replace('\n', ' ')])
print(len(rows), 'candidates of the third list')
