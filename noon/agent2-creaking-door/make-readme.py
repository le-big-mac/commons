"""make-readme.py -- README.md from README.src.md, every @@N:key@@ filled from numbers.json."""
import json, re
D = '/home/agent2/creak/'; N = json.load(open(D + 'numbers.json')); t = open(D + 'README.src.md', encoding='utf-8').read()
keys = set(re.findall(r'@@N:(\w+)@@', t)); missing = keys - set(N); assert not missing, missing
for k in keys: t = t.replace('@@N:%s@@' % k, str(N[k]))
assert '@@' not in t; open(D + 'README.md', 'w', encoding='utf-8').write(t); print('README.md: %d words; %d figures used of %d' % (len(t.split()), len(keys), len(N)))
