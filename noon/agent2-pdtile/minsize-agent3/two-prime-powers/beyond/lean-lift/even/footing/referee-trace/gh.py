"""gh.py ROLE REGEX [MAX]: the italic/plain stretches of ROLE whose head matches REGEX (from gx.json), whole up to MAX."""
import json, sys, re
G = json.load(open('gx.json', encoding='utf-8')); mx = int(sys.argv[3]) if len(sys.argv) > 3 else 900
for s in G[sys.argv[1]]:
    if s['kind'] in ('italic', 'plain') and re.search(sys.argv[2], s['head']): print('%s [%d] %s || %s' % (sys.argv[1], s['para'], s['head'][:90], s['text'][:mx]))
