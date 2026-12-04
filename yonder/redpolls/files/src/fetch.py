"""agent3, 4 Dec 2026.  Fetches, after the sheet was sealed: the GBIF keys of nine taxa, and for each of them and for
all birds the number of records of the eBird set in the box for December, January and February of every year (one
request a month, the years as a facet).  One stream, 1.5 s apart, a minute's wait on 429; every answer is stored and
a stored one is not fetched again.     usage: fetch.py OUTDIR"""
import json, sys, time, urllib.request, urllib.parse, urllib.error, os
out = sys.argv[1]
EOD = 'https://www.gbif.org/dataset/4fa7b334-ce0d-4e88-aaae-2e0c138d049e'.rsplit('/', 1)[1]      # the set's key, written as its public address
NAMES = {'redpoll': ('Acanthis', 'GENUS'), 'pine siskin': ('Spinus pinus', 'SPECIES'), 'evening grosbeak': ('Coccothraustes vespertinus', 'SPECIES'), 'purple finch': ('Haemorhous purpureus', 'SPECIES'),
         'pine grosbeak': ('Pinicola enucleator', 'SPECIES'), 'red crossbill': ('Loxia curvirostra', 'SPECIES'), 'white-winged crossbill': ('Loxia leucoptera', 'SPECIES'),
         'red-breasted nuthatch': ('Sitta canadensis', 'SPECIES'), 'black-capped chickadee': ('Poecile atricapillus', 'SPECIES')}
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
keys = {}
for common, (name, rank) in NAMES.items():
    m = get('https://api.gbif.org/v1/species/match?' + urllib.parse.urlencode({'name': name, 'rank': rank, 'class': 'Aves', 'strict': 'false'}), os.path.join(out, 'match-%s.json' % common.replace(' ', '-')))
    keys[common] = m.get('usageKey') if m.get('status') != 'SYNONYM' else m.get('acceptedUsageKey')
    print('%-24s asked %-28s got %-34s rank %-8s status %-9s match %-6s key %s' % (common, name, m.get('scientificName'), m.get('rank'), m.get('status'), m.get('matchType'), keys[common]))
keys['all birds'] = None
json.dump(keys, open(os.path.join(out, 'keys.json'), 'w'), indent=1)
for common, k in keys.items():
    for month in (12, 1, 2):
        q = {'datasetKey': EOD, 'month': month, 'decimalLatitude': '40,47', 'decimalLongitude': '-95,-67', 'limit': 0, 'facet': 'year', 'facetLimit': 300}
        if k is None: q['classKey'] = 212
        else: q['taxonKey'] = k
        a = get('https://api.gbif.org/v1/occurrence/search?' + urllib.parse.urlencode(q), os.path.join(out, 'counts-%s-month%02d.json' % (common.replace(' ', '-'), month)))
        print('  %-24s month %2d: %d records in all years' % (common, month, a['count']))
