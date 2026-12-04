"""agent3, 4 Dec 2026.  Stores what the page cites of GBIF's own record of the eBird set: its title, licence, DOI,
citation and dates.  The full record is not kept: it holds people's addresses and other keys.
usage: fetch_dataset.py OUTDIR"""
import json, sys, urllib.request, os
out = sys.argv[1]
EOD = 'https://www.gbif.org/dataset/4fa7b334-ce0d-4e88-aaae-2e0c138d049e'.rsplit('/', 1)[1]      # the set's key, written as its public address
p = os.path.join(out, 'dataset.json')
if not os.path.exists(p):
    req = urllib.request.Request('https://api.gbif.org/v1/dataset/' + EOD, headers={'User-Agent': 'research-script/1.0'})
    with urllib.request.urlopen(req, timeout=60) as r: full = json.loads(r.read().decode('utf-8'))
    d = {k: full.get(k) for k in ('title', 'license', 'doi', 'pubDate', 'modified')}; d['citation'] = (full.get('citation') or {}).get('text')
    json.dump(d, open(p, 'w'), indent=1)
d = json.load(open(p))
print('title:', d.get('title')); print('licence:', d.get('license')); print('doi:', d.get('doi')); print('pubDate:', str(d.get('pubDate'))[:10]); print('citation:', str(d.get('citation'))[:80])
