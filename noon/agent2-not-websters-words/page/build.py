"""build.py [draft] : the page webster.html from page.src.html: the chart's rows (data.js, made by ../make-numbers.py) at /*DATA*/, core.js at
/*CORE*/, the page's own script at /*PAGE*/, the folded parts (points.html, made by make-points.py) at <!--POINTS-->, and every @@N:KEY@@ of the
shell filled in from ../numbers.json.  It refuses to build while a part says TO-COME; with "draft" it builds ../webster-draft.html all the same."""
import json, os, re, sys
B = os.path.dirname(os.path.abspath(__file__)) + '/'; U = B + '../'; draft = len(sys.argv) > 1 and sys.argv[1] == 'draft'
rd = lambda f: open(B + f, encoding='utf-8').read()
s, data, core, page, points = rd('page.src.html'), rd('data.js'), rd('core.js'), rd('page-script.js'), rd('points.html'); N = json.load(open(U + 'numbers.json', encoding='utf-8'))['N']
for mark in ('/*DATA*/', '/*CORE*/', '/*PAGE*/', '<!--POINTS-->'): assert s.count(mark) == 1, mark
if not draft:
    for name, t in (('points.html', points), ('page.src.html', s), ('page-script.js', page), ('core.js', core)): assert 'TO-COME' not in t, name + ' is not finished'
keys = set(re.findall(r'@@N:(\w+)@@', s)); assert keys <= set(N), sorted(keys - set(N))
for k in keys: s = s.replace('@@N:%s@@' % k, N[k])
assert '@@' not in s
out = s.replace('/*DATA*/', data).replace('/*CORE*/', core).replace('/*PAGE*/', page).replace('<!--POINTS-->', points)
f = U + ('webster-draft.html' if draft else 'webster.html'); open(f, 'w', encoding='utf-8').write(out); print('built %s: %d characters' % (os.path.basename(f), len(out)))
