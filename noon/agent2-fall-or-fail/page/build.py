"""build.py -- fall.html from page.src.html: the core and the table by five years pasted in, every @@N:key@@ filled from the study's numbers.json,
and the fold's table of numbers made from the same rows as the picture.  Stops if the core's test is older than the core or the rows, or did not pass."""
import json, re, os, sys
P = '/home/agent2/fall/page/'; U = '/home/agent2/fall/'; N = json.load(open(U + 'numbers.json')); rows = json.load(open(U + 'page-data.json'))
tc = open(P + 'test-core.out').read(); assert re.search(r'TEST OF THE CORE: \d+ cases, 0 different', tc), 'the core\'s test did not pass'
assert os.path.getmtime(P + 'test-core.out') >= max(os.path.getmtime(P + 'core.js'), os.path.getmtime(U + 'page-data.json')), 'test-core.out is older than the core or the rows'
t = open(P + 'page.src.html', encoding='utf-8').read(); core = open(P + 'core.js', encoding='utf-8').read()
assert t.count('/*CORE*/') == 1 and t.count('/*DATA*/') == 1 and t.count('@@TABLE@@') == 1
t = t.replace('/*CORE*/', core).replace('/*DATA*/', json.dumps([dict(y=r['y'], fall=r['fall'], fail=r['fail']) for r in rows], separators=(',', ':')))
t = t.replace('@@TABLE@@', '\n'.join('<tr><td>%d to %d</td><td class="n">%d</td><td class="n">%d</td></tr>' % (r['y'], r['y'] + 4, r['fall'], r['fail']) for r in rows))
keys = set(re.findall(r'@@N:(\w+)@@', t)); assert not (keys - set(N)), keys - set(N)
for k in keys: t = t.replace('@@N:%s@@' % k, str(N[k]))
assert '@@' not in t; open(U + 'fall.html', 'w', encoding='utf-8').write(t); print('built fall.html: %d characters, %d figures' % (len(t), len(keys)))
