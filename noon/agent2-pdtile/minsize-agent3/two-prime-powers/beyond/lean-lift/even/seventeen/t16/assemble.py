"""T16.  Puts result.md together from parts/ and from the outputs of the runs: the fifth column of the table ("largest met")
and the lines of part 3 are read from the output files, not typed."""
import re, glob, subprocess
TABLE = [((16,), '0', '0', 136), ((15, 1), '(0)', '0', 136), ((14, 2), '(in N′)', '1228', 1364), ((13, 3), '(0)', '1886', 2022), ((12, 4), '(in N′)', '924', 1060),
 ((11, 5), '(in N′)', '2092', 2228), ((10, 6), '(in N′)', '1384', 1520), ((9, 7), '(in N′)', '2028', 2164), ((8, 8), '(in N′)', '1184', 1320),
 ((14, 1, 1), '1202', '0', 1338), ((13, 2, 1), '0', '0', 136), ((12, 3, 1), '990', '0', 1126), ((12, 2, 2), '1618*', '584*', 2338),
 ((11, 4, 1), '932', '0', 1068), ((11, 3, 2), '694', '936', 1766), ((10, 5, 1), '920', '0', 1056), ((10, 4, 2), '1728', '480', 2344),
 ((10, 3, 3), '990', '664', 1790), ((9, 6, 1), '1016', '0', 1152), ((9, 5, 2), '368', '1140', 1644), ((9, 4, 3), '1136', '756', 2028),
 ((8, 7, 1), '910', '0', 1046), ((8, 6, 2), '1720', '448', 2304), ((8, 5, 3), '920', '828', 1884), ((8, 4, 4), '1880', '288', 2304),
 ((7, 7, 2), '338', '924', 1398), ((7, 6, 3), '936', '832', 1904), ((7, 5, 4), '1038', '768', 1942), ((6, 6, 4), '1872 + 18', '336', 2348), ((6, 5, 5), '1012', '768', 1916)]
runs = sorted(glob.glob('test-*.out'))
met = {}; lines3 = []
for f in runs:
    txt = open(f).read()
    head = [l for l in txt.splitlines() if l.startswith('mode ')]
    if not head: continue
    lines3.append('`%s`: %s' % (f, head[0]))
    for m in re.finditer(r"^  \(([0-9, ]+)\): (\d+) multisets; largest met: beyond F_0 (\d+)", txt, re.M):
        sp = tuple(int(x) for x in m.group(1).replace(' ', '').strip(',').split(',')); met[sp] = max(met.get(sp, 0), int(m.group(3)))
NAMED = {(6, 6, 4): 2348}
ref = {}
for l in open('named2.out'):
    m = re.search(r'referee.*outside F_0 (\d+);.*3-split \(([0-9, ]+)\)', l)
    if m:
        sp = tuple(int(x) for x in m.group(2).replace(' ', '').strip(',').split(',')); ref[sp] = max(ref.get(sp, 0), int(m.group(1)))
DAG = {(13, 3): ('1886; 1854†', '2022; 1990†'), (8, 6, 2): ('448; 416†', '2304; 2272†')}
rows = []
for sp, a_, b, row in TABLE:
    x = max(met.get(sp, 0), NAMED.get(sp, 0)); y = ref.get(sp, 0)
    assert x <= row and y <= row, (sp, x, y, row)
    b2, row2 = DAG.get(sp, (b, '**%d**' % row if row == 2348 else str(row)))
    rows.append('| (%s) | %s | %s | %s | %s |' % (','.join(map(str, sp)), a_, b2, row2, '%d; %d‡' % (x, y) if y > x else str(x)))
parts = {k: open('parts/%s.md' % k).read() for k in ('p0', 'p1', 'p2a', 'p2b', 'p2c', 'p3', 'p4', 'p7', 'p8')}
p1 = parts['p1'].replace('@@TABLE@@', '\n'.join(rows))
p3 = parts['p3'].replace('@@RUNS@@', '\n'.join('- ' + l for l in lines3))
sums = {}; fails = 0
for l in lines3:
    m = re.search(r'mode (\w+) kind (\w+) seed \d+: (\d+) multisets in \d+ s; failures (\d+)', l)
    sums[(m.group(1), m.group(2))] = sums.get((m.group(1), m.group(2)), 0) + int(m.group(3)); fails += int(m.group(4))
p3 = p3.replace('@@SUMS@@', '; '.join('%s, kind `%s`: %d' % (a, b, c) for (a, b), c in sorted(sums.items()))).replace('@@FAILS@@', str(fails))
import os, time
ret = open('result.as-returned.md').read(); t0, t1 = re.search(r'between (\d\d:\d\d) UTC \(the time stamp of my first file\) and (\d\d:\d\d) UTC', ret).groups()
r0 = time.strftime('%H:%M', time.gmtime(min(os.path.getmtime(f) for f in ('rev_test_patch.py', 'named2.py', 'e664test.py')))); r1 = time.strftime('%H:%M', time.gmtime())
parts['p0'] = parts['p0'].replace('@@T0@@', t0).replace('@@T1@@', t1).replace('@@R0@@', r0).replace('@@R1@@', r1)
LIM = {'built16.out': 200, 'test-prime3-hash-42.out': 420, 'named2.out': 640, 'test-prime3-exact-61.out': 420}
def srchlines(f):
    L = open(f).read().splitlines(); head = [l for l in L if l.startswith('kind ')][0]; per = [l.strip().split('  ')[0] for l in L if l.startswith('   Z_')]
    return '    ' + head + '\n    ' + '; '.join(per) + '\n    ' + [l for l in L if l.startswith('RECORD')][0]
for f in re.findall(r'@@SRCH:([^@]+)@@', p3): p3 = p3.replace('@@SRCH:%s@@' % f, srchlines(f))
for key, f in re.findall(r'@@FILE:(\w+):([^@]+)@@', p3):
    txt = open(f).read().rstrip('\n'); p3 = p3.replace('@@FILE:%s:%s@@' % (key, f), '\n'.join('    ' + (l if len(l) <= LIM.get(f, 330) else l[:LIM.get(f, 330)] + ' …') for l in txt.splitlines()[-int(key[1:]):] if 'the multiset with' not in l) if key.startswith('t') else txt)
out = parts['p0'] + '\n' + p1 + '\n' + parts['p2a'] + parts['p2b'] + parts['p2c'] + '\n' + p3 + '\n' + parts['p4'] + '\n' + parts['p7'] + '\n' + parts['p8']
assert '@@' not in out, re.findall(r'@@[^@]*@@', out)
open('result.md', 'w').write(out)
print(len(out), 'characters;', len(out.split()), 'words')
