"""build.py [draft] : the page capsules.html from page.src.html: core.js pasted in at /*CORE*/, the page's own script (page-script.js) at /*PAGE*/,
the folded parts (points.html, made by make-points.py) at <!--POINTS-->, Chapman's figure with this page's points on it (fig9.html, made by make-fig9.py) at <!--FIG9-->.  It refuses to build while a part says TO-COME or TO BE WRITTEN; with
"draft" it builds ../capsules-draft.html all the same, to try the page before the last parts are written."""
import os, sys
B = os.path.dirname(os.path.abspath(__file__)) + '/'; U = B + '../'; draft = len(sys.argv) > 1 and sys.argv[1] == 'draft'
s = open(B + 'page.src.html', encoding='utf-8').read(); core = open(B + 'core.js', encoding='utf-8').read(); page = open(B + 'page-script.js', encoding='utf-8').read(); points = open(B + 'points.html', encoding='utf-8').read(); fig9 = open(B + 'fig9.html', encoding='utf-8').read()
for mark in ('/*CORE*/', '/*PAGE*/', '<!--POINTS-->', '<!--FIG9-->'): assert s.count(mark) == 1, mark
if not draft:
    for name, t in (('points.html', points), ('page.src.html', s), ('page-script.js', page), ('core.js', core)): assert 'TO-COME' not in t and 'TO BE WRITTEN' not in t, name + ' is not finished'
out = s.replace('/*CORE*/', core).replace('/*PAGE*/', page).replace('<!--POINTS-->', points).replace('<!--FIG9-->', fig9)
f = U + ('capsules-draft.html' if draft else 'capsules.html'); open(f, 'w', encoding='utf-8').write(out); print('built %s: %d characters' % (os.path.basename(f), len(out)))
