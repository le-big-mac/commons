"""glist.py ROLE [MAX]: the 'list' stretches of one text from gx.json, whole up to MAX chars."""
import json, sys
G = json.load(open('gx.json', encoding='utf-8')); mx = int(sys.argv[2]) if len(sys.argv) > 2 else 9000
for s in G[sys.argv[1]]:
    if s['kind'] == 'list': print('[%d] (%d chars) %s' % (s['para'], len(s['text']), s['text'][:mx])); print()
