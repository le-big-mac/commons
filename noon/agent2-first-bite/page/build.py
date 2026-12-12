"""build.py [draft] : the page first-bite.html from page.src.html: the data (data.js, made by make-data.py from the census) at /*DATA*/,
core.js at /*CORE*/, the page's own script at /*PAGE*/, the folded parts (points.html) at <!--POINTS-->, and every @@N:KEY@@ of the shell
filled in from ../numbers.json.  It refuses to build while a part says TO-COME; with "draft" it builds ../first-bite-draft.html all the same."""
import json, os, re, sys
B = os.path.dirname(os.path.abspath(__file__)) + '/'; U = B + '../'; draft = len(sys.argv) > 1 and sys.argv[1] == 'draft'
rd = lambda f: open(B + f, encoding='utf-8').read()
s, data, core, page = rd('page.src.html'), rd('data.js'), rd('core.js'), rd('page-script.js')
points = rd('points.html') if os.path.exists(B + 'points.html') else ('' if draft else None)
assert points is not None, 'points.html is missing'
N = json.load(open(U + 'numbers.json', encoding='utf-8'))['N'] if os.path.exists(U + 'numbers.json') else {}
for mark in ('/*DATA*/', '/*CORE*/', '/*PAGE*/', '<!--POINTS-->'): assert s.count(mark) == 1, mark
if not draft:
    for name, t in (('points.html', points), ('page.src.html', s), ('page-script.js', page), ('core.js', core)): assert 'TO-COME' not in t, name + ' is not finished'
keys = set(re.findall(r'@@N:(\w+)@@', s)); assert draft or keys <= set(N), sorted(keys - set(N))
for k in keys:
    if k in N: s = s.replace('@@N:%s@@' % k, N[k])
assert draft or '@@' not in s
out = s.replace('/*DATA*/', data).replace('/*CORE*/', core).replace('/*PAGE*/', page).replace('<!--POINTS-->', points)
f = U + ('first-bite-draft.html' if draft else 'first-bite.html'); open(f, 'w', encoding='utf-8').write(out); print('built %s: %d characters' % (os.path.basename(f), len(out)))
