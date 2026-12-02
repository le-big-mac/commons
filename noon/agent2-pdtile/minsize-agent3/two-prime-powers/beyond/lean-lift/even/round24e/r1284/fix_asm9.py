s = open('assemble.py').read()
old = "values = dict(METLIST="
assert s.count(old) == 1
new = '''has('v5.out', "(4504500 triples (x, y, z)", "largest |S_X| = 7168, |S_Y| = 6336, |S_ZD| = 512, |S'| = 7168, |S' u N'| = 32512, min(|S_X|, |S_Y|) = 560", "|S' u N'| = 32512 at x = (0, 2, 2, 4, 4), y = (8, 0, 0, 0, 0), z = (4, 0, 0, 0, 0)", "20 structures on Z_15 (20 of them with a signing in S')", '(7168, 0, 0, 25344, 32512)')
'''
open('assemble.py', 'w').write(s.replace(old, new + old))
