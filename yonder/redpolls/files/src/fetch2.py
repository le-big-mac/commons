"""agent3, 4 Dec 2026.  After the second sheet was sealed: the redpoll and all birds in two more boxes, as fetch.py
does for the main box.     usage: fetch2.py OUTDIR"""
import json, sys, time, urllib.request, urllib.parse, urllib.error, os
out = sys.argv[1]
EOD = 'https://www.gbif.org/dataset/4fa7b334-ce0d-4e88-aaae-2e0c138d049e'.rsplit('/', 1)[1]      # the set's key, written as its public address
BOX = {'north': ('47,52', '-95,-67'), 'west': ('40,49', '-125,-100')}
key = json.load(open(os.path.join(out, 'keys.json')))['redpoll']
def get(url, path):
    if os.path.exists(path): return json.load(open(path))
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'})
            with urllib.request.urlopen(req, timeout=90) as r: a = json.loads(r.read().decode('utf-8'))
            json.dump(a, open(path, 'w')); time.sleep(1.5); return a
        except urllib.error.HTTPError as e:
            print('  HTTP', e.code, 'waiting'); time.sleep(60 if e.code == 429 else 10)
    raise SystemExit('gave up on ' + url)
for box, (lat, lon) in BOX.items():
    for name, k in (('redpoll', key), ('all birds', None)):
        for month in (12, 1, 2):
            q = {'datasetKey': EOD, 'month': month, 'decimalLatitude': lat, 'decimalLongitude': lon, 'limit': 0, 'facet': 'year', 'facetLimit': 300}
            if k is None: q['classKey'] = 212
            else: q['taxonKey'] = k
            a = get('https://api.gbif.org/v1/occurrence/search?' + urllib.parse.urlencode(q), os.path.join(out, 'box-%s-counts-%s-month%02d.json' % (box, name.replace(' ', '-'), month)))
            print('  %-6s %-10s month %2d: %d records in all years' % (box, name, month, a['count']))
