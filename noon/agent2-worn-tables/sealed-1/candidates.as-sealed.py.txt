"""candidates.py SEARCHDIR OUT.csv -- the scans to be looked at: every item of the two saved searches (q-..., q2-...) whose scanner is one of the
Archive's own book scanners (they photograph in colour), in the order of the SHA-256 of the identifier (so that a part of the list is a fair
sample of it).  The ten copies I looked at while making the method are marked 'pilot' and stand outside every count."""
import csv, hashlib, json, os, re, sys
OK = re.compile(r'^((tt)?scribe|richc?\d|iasw?\d|iala\d|uoft\d|station\d)')
PILOT = set('vegalogarithmictable00rich tablesoflogarith00tayl mathematicaltabl00hutt_0 mathematicaltabl00pryd tableoflogarithm00char tablesportatives00calluoft logarithmictable00vega logarithmictrigo00hass tablesoflogarith00stan_0 tableofantilogar00fili'.split())
d, out = sys.argv[1], sys.argv[2]; al = {}
for f in ('q-logarithm-title-or-subject-to-1945.json', 'q2-mathematical-tables-title-or-subject-to-1945.json'):
    for r in json.load(open(os.path.join(d, f)))['response']['docs']:
        sc = r.get('scanner', ''); sc = sc if isinstance(sc, str) else ' '.join(sc)
        if OK.match(sc) and r['identifier'] not in al: al[r['identifier']] = (f.split('-')[0], r, sc)
rows = sorted(al.items(), key=lambda kv: hashlib.sha256(kv[0].encode()).hexdigest())
with open(out, 'w', newline='', encoding='utf-8') as fo:
    w = csv.writer(fo); w.writerow(['identifier', 'search', 'pilot', 'year', 'pages', 'scanner', 'contributor', 'title'])
    for k, (q, r, sc) in rows:
        w.writerow([k, q, 'pilot' if k in PILOT else '', r.get('year', ''), r.get('imagecount', ''), sc, str(r.get('contributor', ''))[:60], str(r.get('title', ''))[:120].replace('\n', ' ')])
print(len(rows), 'candidates;', sum(k in PILOT for k, _ in rows), 'of the ten pilot copies among them')
