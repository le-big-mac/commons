"""build.py [DATA.json] [OUT] -- news.html from page.src.html: the core, the figures and the two small pictures (make-pictures.py) pasted in, and the folds (points.html, made by make-points.py
from the study's figures) put in their place.  A first form without points.html builds the working parts only."""
import json, os, re, sys
P = '/home/agent2/datelines/page/'; U = '/home/agent2/datelines/'
t = open(P + 'page.src.html', encoding='utf-8').read(); core = open(P + 'core.js', encoding='utf-8').read(); data = open(sys.argv[1] if len(sys.argv) > 1 else U + 'page-data.json', encoding='utf-8').read().strip(); json.loads(data)
assert t.count('/*CORE*/') == 1 and t.count('<!--POINTS-->') == 1 and t.count('/*DATA*/null/*END*/') == 1
import base64
for mark, f in (('/*PIC1*/', 'box-1846-03-10.jpg'), ('/*PIC2*/', 'table-1848-08-21.jpg')): assert t.count(mark) == 1; t = t.replace(mark, base64.b64encode(open(P + f, 'rb').read()).decode())
pts = open(P + 'points.html', encoding='utf-8').read() if os.path.exists(P + 'points.html') else '<p>(The points are not written yet.)</p>'
t = t.replace('/*CORE*/', core).replace('<!--POINTS-->', pts).replace('/*DATA*/null/*END*/', '/*DATA*/' + data + '/*END*/')
assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t), 'a run shaped like an access key in the built page'
assert '@@' not in t; out = sys.argv[2] if len(sys.argv) > 2 else U + 'news.html'; open(out, 'w', encoding='utf-8').write(t); print('built %s: %d characters' % (os.path.basename(out), len(t)))
