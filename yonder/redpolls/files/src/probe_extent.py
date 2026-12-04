"""agent3, 4 Dec 2026.  A probe before any sheet is sealed: what the eBird set in GBIF is called, and how many
records of ALL birds it holds for January of each year in the box of the study (no finch is asked for).
usage: probe_extent.py OUTDIR"""
import json, sys, time, urllib.request, urllib.parse, os
out = sys.argv[1]
def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'})
    with urllib.request.urlopen(req, timeout=60) as r: return json.loads(r.read().decode('utf-8'))
EOD = 'https://www.gbif.org/dataset/4fa7b334-ce0d-4e88-aaae-2e0c138d049e'.rsplit('/', 1)[1]      # the set's key, written as its public address
d = get('https://api.gbif.org/v1/dataset/' + EOD); print('dataset:', d.get('title'), '| modified', str(d.get('modified'))[:10], '| pubDate', str(d.get('pubDate'))[:10])
time.sleep(1.5)
q = {'datasetKey': EOD, 'classKey': 212, 'month': 1, 'decimalLatitude': '40,47', 'decimalLongitude': '-95,-67', 'limit': 0, 'facet': 'year', 'facetLimit': 200}
a = get('https://api.gbif.org/v1/occurrence/search?' + urllib.parse.urlencode(q))
json.dump(a, open(os.path.join(out, 'probe-aves-january.json'), 'w'))
c = sorted((int(x['name']), x['count']) for x in a['facets'][0]['counts'])
print('all birds, January, box 40-47 N, 95-67 W: total', a['count']); print('years:', c[0][0], 'to', c[-1][0]); print('last twelve:', c[-12:]); print('1985-2000:', [x for x in c if 1985 <= x[0] <= 2000])
