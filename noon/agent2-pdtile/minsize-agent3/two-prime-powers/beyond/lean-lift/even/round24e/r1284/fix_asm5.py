s = open('assemble.py').read()
old = "values = dict(METLIST="
assert s.count(old) == 1
new = '''def rowmax(label):
    return max(int(x) for f in rowfiles for x in re.findall(r'largest %s met: (\\d+)' % re.escape(label), read(f)))

# the numbers of the row tests that the text names, looked up
for label, val in (('S_X', 7200), ('S_Y', 6336), ('S_ZD', 256), ('Wt(X u Z)', 7616), ("N'(B)", 30920), ("S' + N'", 34592), ("S'", 7200), ('|Pi|', 10896), ('III°', 65376)):
    assert rowmax(label) == val, (label, rowmax(label), val)
assert re.search(r'largest S_Y met: 0 ', read('row-sx.out')) and re.search(r'largest S_X met: 832 ', read('row-sy.out'))
assert re.search(r'largest S_Y met: 6336 at \\(45, \\[0, 0, 0, 0, 0, 0, 5, 13, 19, 20, 31, 37\\]\\)', read('row-sy.out'))
w16 = read('weights-sixteen.out'); assert 'largest weight met: 7504' in w16 and 'largest weight met: 6336' in read('weights-twelve.out')
x75 = read('pairs-x75-31.out'); assert x75.startswith('family x75, seed 31: 34406 pairs')
assert max(int(l.split(' | ')[3]) for l in x75.splitlines() if l.startswith('C3 X=(7, 5)')) == 4200
assert max(int(l.split(' | ')[3]) for l in x75.splitlines() if l.startswith('C3 X=(7, 5) (iii)')) == 2400
assert max(r[1] for key, r in rows.items() if key[0].startswith('C3 X=(7, 5)')) == 4200
for fn, n1, n2 in (('lift-pairs25.out', 'Z_42525: 3187812 bad signings', 15), ('lift-singles25.out', 'Z_42525: 3187812 bad signings', 5), ('lift-seven49.out', 'Z_59535: 3186660 bad signings', 3), ('lift-eleven.out', 'Z_467775: 3187820 bad signings', 4)):
    assert read(fn).count(n1) == n2 == read(fn).count('bad signings; outside F_0'), fn
assert "N' 28544" in read('lift-pairs25.out') and "N' 28552" in read('lift-eleven.out') and 'Z_8505: 3186660 bad signings' in read('lift-base.out')
'''
s = s.replace(old, new + old)
open('assemble.py', 'w').write(s)
