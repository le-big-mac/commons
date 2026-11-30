import json, os, collections
P = json.load(open(os.path.expanduser('~/pq2/rule-drafts/round-sec37/findings-words.json'), encoding='utf-8'))
req = [p for p in P if p['finding'].isdigit() and int(p['finding']) <= 26]
print('pairs parsed in all:', len(P), '; under findings 1 to 26:', len(req), '; findings 1 to 26 that have a pair:', len(set(p['finding'] for p in req)))
print('pairs under finding 1:', sum(1 for p in P if p['finding'] == '1'))
