"""agent3, 4 Dec 2026.  AFTERWARDS (nothing sealed on these): the same November counts from GBIF's eBird set for
twelve more birds, to read the first fetch by: birds of water and open country that do not come to feeders, and
more birds that do.  Same boxes, same stream and spacing; answers stored beside the first ones.
usage: fetch_more.py OUTDIR"""
import json, sys, time, urllib.request, urllib.parse, urllib.error, os
out = sys.argv[1]
EOD = 'https://www.gbif.org/dataset/4fa7b334-ce0d-4e88-aaae-2e0c138d049e'.rsplit('/', 1)[1]
NAMES = {'canada goose': 'Branta canadensis', 'ring-billed gull': 'Larus delawarensis', 'red-tailed hawk': 'Buteo jamaicensis', 'american crow': 'Corvus brachyrhynchos', 'rock pigeon': 'Columba livia', 'great blue heron': 'Ardea herodias',
         'european starling': 'Sturnus vulgaris', 'downy woodpecker': 'Dryobates pubescens', 'dark-eyed junco': 'Junco hyemalis', 'american goldfinch': 'Spinus tristis', 'mourning dove': 'Zenaida macroura', 'carolina wren': 'Thryothorus ludovicianus'}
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
    print('%-20s asked %-26s got %-36s rank %-8s status %-9s match %-6s key %s' % (common, name, m.get('scientificName'), m.get('rank'), m.get('status'), m.get('matchType'), keys[common]))
json.dump(keys, open(os.path.join(out, 'keys-more.json'), 'w'), indent=1)
for common, k in keys.items():
    for box, lat in BOXES.items():
        a = get('https://api.gbif.org/v1/occurrence/search?' + urllib.parse.urlencode({'datasetKey': EOD, 'month': 11, 'decimalLatitude': lat, 'decimalLongitude': '-95,-67', 'limit': 0, 'facet': 'year', 'facetLimit': 300, 'taxonKey': k}), os.path.join(out, 'counts-%s-%s.json' % (box, common.replace(' ', '-'))))
        print('  %-6s %-20s November: %d records' % (box, common, a['count']))
