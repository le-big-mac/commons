"""AFTER-LOOK (the sealed run failed its first line, W1: one star lay two degrees off and, behind it, another ten minutes). The sealed program
run again, UNTOUCHED, with two headings mended by Busch's own printed list ("CORRECTIONS communicated by Dr. Busch after the Tables were
printed", his p. 56 of the tables, typed in ~/busch/data/corrections.tsv): 18 Camelopardi, for P = 35 0' read 33 0'; epsilon Ursae majoris,
for P = 32 20' read 32 30'. (xi Draconis's mark, 33 5, was already in the sealed program, from the checker's report 104.)
The program's own text is executed as it stands; only what its loader returns for those two marks is changed.
usage: wz2.py"""
import os, sys
p = os.path.expanduser('~/wanzero/src/wz.py'); src = open(p, encoding='utf-8').read(); assert src.rstrip().endswith('\nmain()')
ns = {'__name__': 'wz_as_module'}; exec(compile(src[:src.rindex('\nmain()')], 'wz.py', 'exec'), ns)
corr = [l.rstrip('\n').split('\t') for l in open(os.path.expanduser('~/busch/data/corrections.tsv'), encoding='utf-8') if not l.startswith('#')]
assert ['26', '18 Camelop.', '-', "P=35° 0'", "P=33° 0'"] in corr and any(c[1].startswith('epsilon Urs') and c[3] == "P=32° 20'" and c[4] == "P=32° 30'" for c in corr), 'the two corrections are not in his list as typed'
_load = ns['load']
def load2():
    names, order, mark, ROWS, cat = _load(); assert mark['S09'] == (35, 0) and mark['S16'] == (32, 20)
    mark['S09'] = (33, 0); mark['S16'] = (32, 30); return names, order, mark, ROWS, cat
ns['load'] = load2; sys.argv = ['wz.py', 'real']
print('AFTER-LOOK: the sealed program with two headings mended by Busch\'s own list of corrections (18 Camelopardi 33 0, epsilon Ursae majoris 32 30)')
ns['main']()
