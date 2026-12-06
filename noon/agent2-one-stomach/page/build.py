"""build.py [DATA.json] [OUT] -- stomach.html from page.src.html: the core and the data pasted in, and the folds (points.html, made by make-points.py from the write-up) put in
their place.  Without points.html it builds the working parts only."""
import json, os, re, sys
P = '/home/agent2/beaumont/page/'; U = '/home/agent2/beaumont/'
t = open(P + 'page.src.html', encoding='utf-8').read(); core = open(P + 'core.js', encoding='utf-8').read(); data = open(sys.argv[1] if len(sys.argv) > 1 else U + 'page-data.json', encoding='utf-8').read().strip(); json.loads(data)
assert t.count('/*CORE*/') == 1 and t.count('<!--POINTS-->') == 1 and t.count('/*DATA*/null/*END*/') == 1
pts = open(P + 'points.html', encoding='utf-8').read() if os.path.exists(P + 'points.html') else '<p>(The points are not written yet.)</p>'
t = t.replace('/*CORE*/', core).replace('<!--POINTS-->', pts).replace('/*DATA*/null/*END*/', '/*DATA*/' + data + '/*END*/')
assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t), 'a run shaped like an access key in the built page'
assert '@@' not in t; out = sys.argv[2] if len(sys.argv) > 2 else U + 'stomach.html'; open(out, 'w', encoding='utf-8').write(t); print('built %s: %d characters' % (os.path.basename(out), len(t)))
