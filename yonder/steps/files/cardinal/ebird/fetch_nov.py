"""agent3, 4 Dec 2026.  Fetches, after the sheet expectations-ebird.md was sealed: the GBIF keys of nine birds, and
for each of them and for all birds the number of records of the eBird set (as GBIF holds it) in November of every
year, in the northern box (latitude 40 to 47) and the southern (30 to 40), longitude -95 to -67: one request a
bird and box, the years as a facet.  One stream, 1.5 s apart, a minute's wait on 429; every answer is stored and a
stored one is not fetched again.     usage: fetch_nov.py OUTDIR"""
import json, sys, time, urllib.request, urllib.parse, urllib.error, os
out = sys.argv[1]
EOD = 'https://www.gbif.org/dataset/4fa7b334-ce0d-4e88-aaae-2e0c138d049e'.rsplit('/', 1)[1]      # the set's key, written as its public address
NAMES = {'northern cardinal': 'Cardinalis cardinalis', 'red-bellied woodpecker': 'Melanerpes carolinus', 'tufted titmouse': 'Baeolophus bicolor', 'black-capped chickadee': 'Poecile atricapillus', 'white-breasted nuthatch': 'Sitta carolinensis',
         'red-breasted nuthatch': 'Sitta canadensis', 'blue jay': 'Cyanocitta cristata', 'house sparrow': 'Passer domesticus', 'mallard': 'Anas platyrhynchos'}
BOXES = {'north': '40,47', 'south': '30,40'}
def get(url, path):
    if os.path.exists(path): return json.load(open(path))
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'research-script/1.0'})
            with urllib.request.urlopen(req, timeout=120) as r: a = json.loads(r.read().decode('utf-8'))
            json.dump(a, open(path, 'w')); time.sleep(1.5); return a
        except urllib.error.HTTPError as e:
            print('  HTTP', e.code, 'waiting'); time.sleep(60 if e.code == 429 else 10)
    raise SystemExit('gave up on ' + url)
keys = {}
for common, name in NAMES.items():
    m = get('https://api.gbif.org/v1/species/match?' + urllib.parse.urlencode({'name': name, 'rank': 'SPECIES', 'class': 'Aves', 'strict': 'false'}), os.path.join(out, 'match-%s.json' % common.replace(' ', '-')))
    keys[common] = m.get('usageKey') if m.get('status') != 'SYNONYM' else m.get('acceptedUsageKey')
    print('%-24s asked %-26s got %-34s rank %-8s status %-9s match %-6s key %s' % (common, name, m.get('scientificName'), m.get('rank'), m.get('status'), m.get('matchType'), keys[common]))
    assert m.get('matchType') == 'EXACT' and m.get('rank') == 'SPECIES', common
keys['all birds'] = None; json.dump(keys, open(os.path.join(out, 'keys.json'), 'w'), indent=1)
for common, k in keys.items():
    for box, lat in BOXES.items():
        q = {'datasetKey': EOD, 'month': 11, 'decimalLatitude': lat, 'decimalLongitude': '-95,-67', 'limit': 0, 'facet': 'year', 'facetLimit': 300}
        if k is None: q['classKey'] = 212
        else: q['taxonKey'] = k
        a = get('https://api.gbif.org/v1/occurrence/search?' + urllib.parse.urlencode(q), os.path.join(out, 'counts-%s-%s.json' % (box, common.replace(' ', '-'))))
        print('  %-6s %-24s November: %d records in all years' % (box, common, a['count']))
