"""print the Given stretches of one text: pg.py ROLE [cap] [filter-regex on head]"""
import json, sys, re
G = json.load(open('gv.json', encoding='utf-8'))
r = sys.argv[1]; cap = int(sys.argv[2]) if len(sys.argv) > 2 else 3000; f = sys.argv[3] if len(sys.argv) > 3 else None
for i, s in enumerate(G[r]):
    if f and not re.search(f, s['head']): continue
    print('--- %s #%d [%s] HEAD: %s' % (r, i, s['kind'], s['head'][:150]))
    print(s['text'][:cap] + (' […+%d]' % (len(s['text']) - cap) if len(s['text']) > cap else ''))
