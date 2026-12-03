# The picture page, fifteenth version: with the vertical scale ending at 1.1 the word "exact" of the odd panel stood
# far above its dots; it now stands just above the dots for five and seven marks.  Run once.
import io
p = io.open('make_page.py', encoding='utf-8').read()
a = "panel('panel-odd', 1, 0.5273, '0.527', { long: 'below', found: 'below', at: 20, v: 0.54, exactAt: 2.05, exactV: 0.66 });"
b = "panel('panel-odd', 1, 0.5273, '0.527', { long: 'below', found: 'below', at: 20, v: 0.54, exactAt: 5.2, exactV: 0.625 });"
assert p.count(a) == 1; io.open('make_page.py', 'w', encoding='utf-8').write(p.replace(a, b)); print('make_page.py: the label of the odd panel moved')
