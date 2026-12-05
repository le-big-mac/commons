"""make-readme.py -- README.md from README.src.md: every @@N:NAME@@ filled from numbers.json (made by make-numbers.py); stops if a name is
missing or a mark is left."""
import json, re
U = '/home/agent2/datelines/'; N = json.load(open(U + 'numbers.json', encoding='utf-8')); t = open(U + 'README.src.md', encoding='utf-8').read()
keys = set(re.findall(r'@@N:(\w+)@@', t)); assert keys <= set(N), sorted(keys - set(N))
for k in keys: t = t.replace('@@N:%s@@' % k, N[k])
assert t.count('\n\n<!--fold-end-->\n') == 1; t = t.replace('\n\n<!--fold-end-->\n', '\n'); assert '@@' not in t and 'fold-end' not in t; open(U + 'README.md', 'w', encoding='utf-8').write(t); print('README.md: %d words, %d figures filled in' % (len(t.split()), len(keys)))
