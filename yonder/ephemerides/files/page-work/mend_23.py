"""agent3, 5 Dec 2026.  make_page.py: the check on the four cells of 1489 that differ between the printings named
one cell too few on the older printing's side (the triangle of 10 February stands there too, beside the star of
26 March).  Run once.   usage: mend_23.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; m = open(H + 'make_page.py', encoding='utf-8').read()
a = "[c[:2] for c in CMP['1489']['only_in_1484']] == [['03', '26']]"; assert m.count(a) == 1
m = m.replace(a, "[c[:3] for c in CMP['1489']['only_in_1484']] == [['02', '10', 'triangle'], ['03', '26', 'star']]")
open(H + 'make_page.py', 'w', encoding='utf-8').write(m); print('make_page.py: the check set right')
