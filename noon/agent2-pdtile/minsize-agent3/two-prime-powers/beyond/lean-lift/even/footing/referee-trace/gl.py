"""gl.py ROLE [MAX]: the italic and plain stretches of one text from gx.json: head and the first MAX chars."""
import json, sys
G = json.load(open('gx.json', encoding='utf-8')); mx = int(sys.argv[2]) if len(sys.argv) > 2 else 220
for s in G[sys.argv[1]]:
    if s['kind'] in ('italic', 'plain'): print('[%d] %s || %s' % (s['para'], s['head'][:75], s['text'][:mx]))
