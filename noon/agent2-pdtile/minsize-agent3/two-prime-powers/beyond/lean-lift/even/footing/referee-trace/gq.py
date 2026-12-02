"""gq.py REGEX [KINDS [ROLES [B A]]]: hits of REGEX inside my own stretches (gx.json), by kind; one line per hit with head."""
import re, json, sys
G = json.load(open('gx.json', encoding='utf-8'))
pat = re.compile(sys.argv[1]); kinds = sys.argv[2].split(',') if len(sys.argv) > 2 else ['italic', 'list', 'plain']
roles = None if len(sys.argv) <= 3 or sys.argv[3] == 'ALL' else sys.argv[3].split(',')
b = int(sys.argv[4]) if len(sys.argv) > 4 else 120; a = int(sys.argv[5]) if len(sys.argv) > 5 else 200
n = 0; per = {}
for r, S in G.items():
    if roles and r not in roles and not ('-' + r) in roles: continue
    if roles and ('-' + r) in roles: continue
    for s in S:
        if s['kind'] not in kinds: continue
        for m in pat.finditer(s['text']):
            n += 1; per[r] = per.get(r, 0) + 1
            print('%s | %s | %s | …%s⟦%s⟧%s…' % (r, s['kind'], s['head'][:70], s['text'][max(0, m.start() - b):m.start()], m.group(0), s['text'][m.end():m.end() + a]))
print(n, 'hits;', per)
