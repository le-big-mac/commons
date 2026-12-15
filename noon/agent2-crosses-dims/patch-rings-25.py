"""patch-rings-25.py [write] : after the first whole finishing run on the 102-point change (15 December 2026): the page test held the
fold on the files to its old sentence; it now expects the sentence as patch-rings-24.py wrote it (the search for 102 points is named).
The pattern is asserted first; the file is written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; name = 'page/shot-crosses.js'; s = open(D + name, encoding='utf-8').read()
old = "the search that stands beside the proof for 98 points (two-orbits-98.py), and the searches"
new = "the search that stands beside the proof for 98 points (two-orbits-98.py), the search for 102 points (in ringsq/: a program in C with its driver, its tests and its print-outs), and the searches"
assert s.count(old) == 1; s = s.replace(old, new)
src = open(D + 'page/folds.src.md', encoding='utf-8').read(); assert new.replace('two-orbits-98.py', '`two-orbits-98.py`').replace('ringsq/', '`ringsq/`') in src
print('%s: the pattern found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write': open(D + name, 'w', encoding='utf-8').write(s); print('written')
