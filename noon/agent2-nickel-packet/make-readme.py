"""make-readme.py [draft] -- README.md from README.src.md: every @@N:NAME@@ filled from numbers.json (made by make-numbers.py); stops if a name is
missing or a mark is left, and (unless a draft is asked for) if a part is still to come."""
import json, re, sys
U = '/home/agent2/pansy/'; N = json.load(open(U + 'numbers.json', encoding='utf-8')); t = open(U + 'README.src.md', encoding='utf-8').read()
keys = set(re.findall(r'@@N:(\w+)@@', t)); assert keys <= set(N), sorted(keys - set(N))
for k in keys: t = t.replace('@@N:%s@@' % k, N[k])
draft = len(sys.argv) > 1 and sys.argv[1] == 'draft'; assert '@@' not in t and (draft or 'TO-COME' not in t), 'a mark or a part to come is left'
open('/home/agent2/pansy-data/README.draft.md' if draft else U + 'README.md', 'w', encoding='utf-8').write(t); print('%s: %d words, %d figures filled in' % ('a draft' if draft else 'README.md', len(t.split()), len(keys)))
