"""build.py [trial] : the page sand.html from page.src.html: core.js pasted in at /*CORE*/, the page's figures (../page-data.json) at /*DATA*/null/*END*/,
the folded parts (points.html) at <!--POINTS-->, and the part between the two (more.html) at <!--MORE-->.  It refuses to build while a part says
TO-COME or TO BE WRITTEN.  With "trial" it builds ../sand-trial.html with stand-in words, to try the engine before the figures are there."""
import json, os, sys
B = os.path.dirname(os.path.abspath(__file__)) + '/'; U = B + '../'; trial = len(sys.argv) > 1 and sys.argv[1] == 'trial'
s = open(B + 'page.src.html', encoding='utf-8').read(); core = open(B + 'core.js', encoding='utf-8').read()
for mark in ('/*CORE*/', '/*DATA*/null/*END*/', '<!--POINTS-->', '<!--MORE-->'): assert s.count(mark) == 1, mark
if trial: data = {'after1': '(trial) Absolutely the same, he wrote. These discs: nearly.', 'kinds': ['(trial) as it was.', '(trial) the weight.', '(trial) smooth walls.', '(trial) both.', '(trial) slippery.']}; points = '<p>(trial: no folds yet)</p>'; more = ''
else:
    data = json.load(open(U + 'page-data.json', encoding='utf-8')); points = open(B + 'points.html', encoding='utf-8').read(); more = open(B + 'more.html', encoding='utf-8').read()
    for name, t in (('page-data.json', json.dumps(data)), ('points.html', points), ('more.html', more), ('page.src.html', s)): assert 'TO-COME' not in t and 'TO BE WRITTEN' not in t, name + ' is not finished'
out = s.replace('/*CORE*/', core).replace('/*DATA*/null/*END*/', '/*DATA*/' + json.dumps(data, ensure_ascii=False) + '/*END*/').replace('<!--POINTS-->', points).replace('<!--MORE-->', more)
f = U + ('sand-trial.html' if trial else 'sand.html'); open(f, 'w', encoding='utf-8').write(out); print('built %s: %d characters' % (os.path.basename(f), len(out)))
