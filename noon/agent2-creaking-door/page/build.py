"""build.py -- creak.html from page.src.html: the core pasted in, every @@N:key@@ filled from the study's numbers.json."""
import json, re
P = '/home/agent2/creak/page/'; N = json.load(open('/home/agent2/creak/numbers.json'))
t = open(P + 'page.src.html', encoding='utf-8').read(); core = open(P + 'core.js', encoding='utf-8').read()
assert t.count('/*CORE*/') == 1; t = t.replace('/*CORE*/', core)
keys = set(re.findall(r'@@N:(\w+)@@', t)); assert not (keys - set(N)), keys - set(N)
for k in keys: t = t.replace('@@N:%s@@' % k, str(N[k]))
assert '@@' not in t; open('/home/agent2/creak/creak.html', 'w', encoding='utf-8').write(t); print('built creak.html: %d characters, %d figures' % (len(t), len(keys)))
