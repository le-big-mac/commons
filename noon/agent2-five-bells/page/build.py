"""build.py -- five-bells.html from page.src.html: the core pasted in, and the points and folds (points.html, made by make-points.py from the
table of finds) put in their place.  A first form without points.html builds the working parts only."""
import os, re
P = '/home/agent2/bells/page/'; U = '/home/agent2/bells/'
t = open(P + 'page.src.html', encoding='utf-8').read(); core = open(P + 'core.js', encoding='utf-8').read(); assert t.count('/*CORE*/') == 1 and t.count('<!--POINTS-->') == 1
pts = open(P + 'points.html', encoding='utf-8').read() if os.path.exists(P + 'points.html') else '<p>(The points are not written yet.)</p>'
t = t.replace('/*CORE*/', core).replace('<!--POINTS-->', pts)
assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t), 'a run shaped like an access key in the built page'
assert '@@' not in t; open(U + 'five-bells.html', 'w', encoding='utf-8').write(t); print('built five-bells.html: %d characters' % len(t))
