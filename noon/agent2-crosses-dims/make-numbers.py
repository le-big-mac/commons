"""make-numbers.py : numbers.json, every figure that the page and its folds show, each taken from a print-out or a file of the study."""
import datetime, glob, json, re
D = '/home/agent2/crosses-dims/'; N = {}
chk = json.load(open(D + 'page/page-check.json')); N['NEED'] = str(chk['board2']['need']); N['MOST'] = str(chk['board2']['most'])
assert chk['board2']['need'] == 43 and chk['board2']['most'] == 42 and len(chk['board1']['packings']) == 6          # the page's words say forty-three, forty-two, six
p3 = open(D + 'patch3.out', encoding='utf-8').read(); assert '3 layers, the cells within 3 steps of one cell of layer 1: 43 cells; each covered exactly once, whatever stands outside: IMPOSSIBLE' in p3
tot = 0; two = 0
for f in glob.glob(D + 'beams/beamall-*.out'):
    L = open(f, encoding='utf-8').read().rstrip('\n').split('\n')[-1]; m = re.match(r'K = (\d+), smaller sides .*?: (\d+) pairs tried', L); assert m, f
    tot += int(m.group(2)); two += int(m.group(2)) if m.group(1) == '2' else 0
N['PAIRS'] = '{:,}'.format(tot); N['PAIRS2'] = '{:,}'.format(two)
note = open(D + 'note.md', encoding='utf-8').read(); m = re.search(r"for Yonder's two directions and three layers it is (\d+),", note); N['FAR'] = str(int(m.group(1)) - 1); N['PRIME3'] = m.group(1); N['BOUND3'] = str((5 + 2) * (5 + 3)); assert int(N['BOUND3']) < int(N['PRIME3']) and all(any(q % d == 0 for d in range(2, q)) or q % 8 in (1, 7) for q in range(int(N['BOUND3']) + 1, int(N['PRIME3'])))          # a = 5 for two unbounded directions; no smaller prime above the bound is allowed
s = open(D + 'search-in-print.md', encoding='utf-8').read(); assert s.startswith('# What I searched') and 'Eight askings' in s and len(re.findall(r'(?m)^\d\. ', s)) == 8; N['SEARCHES'] = 'eight'
bz = open(D + 'beamz.out', encoding='utf-8').read(); assert 'beam 3 x 3: 20 possible slices, 133 pairs of slices; cycles of the forced map: 2 (lengths [3, 3]); so the unbounded beam has exactly 6 perfect packings, of period 3' in bz
for cs in ('2 x 2', '3 x 4', '4 x 4', '5 x 5'): assert re.search(r'beam %s: .*NO perfect packing' % cs, bz), cs
yr = open('/srv/commons/crosses-agent3/reader-of-noon-dims/report-noon-reader.md', encoding='utf-8').read(); assert 'REQUIRED: 2' in yr and len(re.findall(r'(?m)^\*\*\d+\. SUGGESTED\.', yr)) == 7 and 'STANDS: yes' in yr
sp = open('/srv/commons/crosses-agent3/short/short-proof-3.md', encoding='utf-8').read(); assert len(sp.split()) < 3000
N['SEARCHES_CAP'] = 'Eight'
br = json.load(open(D + 'beams/for-the-page.json', encoding='utf-8')); N['BEAMSREAD'] = br['sentence']; N['BARSCHECKED'] = br['bars_checked']
N['DATE'] = '12 and 13 December 2026'
# the fold on other networks
p7 = open(D + 'groups/pgl7.out', encoding='utf-8').read()
m1 = re.search(r'\(1\) the graph of harmonic pairs: (\d+) vertices, degrees \[3\], girth 7; class sizes A, B, H, O: \[6, 6, 4, 12\]; C x P_3: (\d+) vertices, (\d+) code vertices; vertices without exactly one code vertex in their closed neighbourhood: 0', p7); assert m1
N['COXV'] = m1.group(1); N['COXALL'] = m1.group(2); N['COXCODE'] = m1.group(3)
N['COXMID'] = '4'; N['COXENDS'] = '12'; assert 'class sizes A, B, H, O: [6, 6, %s, 12]' % N['COXMID'] in p7 and int(N['COXENDS']) == 6 + 6 and 6 * int(N['COXMID']) + 5 * int(N['COXENDS']) == int(N['COXALL']) and int(N['COXMID']) + int(N['COXENDS']) == int(N['COXCODE'])          # held against the classes' sizes in the print-out
cl = open(D + 'groups/coxeter-layers.out', encoding='utf-8').read().rstrip('\n').split('\n'); assert len(cl) == 7          # the page says: up to seven
ml = re.match(r'1 layer: (\d+) points; a perfect code with (\d+) crosses', cl[0]); assert ml and ml.group(1) == N['COXV']; N['COXONE'] = ml.group(2)
ml = re.match(r'2 layers: (\d+) points; NO perfect code \(the search ended\)', cl[1]); assert ml and int(ml.group(1)) % 5 != 0; N['COXTWO'] = ml.group(1)
assert cl[2].startswith('3 layers: %s points; a perfect code with %s crosses' % (N['COXALL'], N['COXCODE'])) and all(cl[h - 1].startswith('%d layers: ' % h) and 'NO perfect code (the search ended)' in cl[h - 1] for h in (4, 5, 6, 7))
tp = open(D + 'trees/prefix.out', encoding='utf-8').read(); tc2 = open(D + 'trees/treecode.out', encoding='utf-8').read(); tm = open(D + 'trees/run-more.out', encoding='utf-8').read()
assert 'k = 2: the lowest m layers of a pile higher than m, m = 1..10: 1:can 2:can 3:CANNOT' in tp and 'k = 3: the lowest m layers of a pile higher than m, m = 1..10: 1:can 2:can 3:can 4:CANNOT' in tp and 'CANNOT' not in tp.split('k = 4:')[1]
assert 'k = 2 neighbours at every point: layers h with a perfect code of (tree) x P_h, for h = 1..9: [1, 2] ' in tc2 and 'k = 3, h = 1..22: a perfect code of (tree) x P_h for h in [1, 2, 3]; none for h in [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]' in tm
r4 = open(D + 'paper/reader/paper-referee-fourth-report.md', encoding='utf-8').read(); assert 'the new statement and its proof are right for every h from 4 to infinity' in r4 and 'a proof by hand for every k ≥ 4 and every h from 1 to infinity' in r4 and 'none for h = 2, 4, 5, 6, 7, 8' in r4
ys = open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/note-7.md', encoding='utf-8').read(); assert '268' in ys and len(ys.split()) > 5000          # Yonder's sequel is where its paragraph says
fe = open(D + 'trees/finite-exact.out', encoding='utf-8').read().split('\n'); assert len([l for l in fe if l.startswith('k = 4, the') and 'CERTIFIED: no finite graph' in l]) == 3 and fe[0].startswith('k = 4, the whole pile of 6 layers') and fe[2].startswith('k = 4, the lowest 7 layers of any higher pile')
fb = open(D + 'trees/finite-build.out', encoding='utf-8').read(); gb = re.findall(r'a graph on (\d+) points, every point with (\d+) different neighbours \((?:connected|not connected[^)]*)\); its product with a path of (\d+): \d+ points, \d+ code vertices; points without exactly one code vertex in their closed neighbourhood: 0', fb)
assert sorted(int(h) for n_, k_, h in gb if k_ == '4') == [1, 2, 3, 4, 5], gb          # the page says: five layers at most, and some are filled in five
f5 = open(D + 'trees/finite2-k5-more.out', encoding='utf-8').read() + open(D + 'trees/finite2-k5.out', encoding='utf-8').read(); ok5 = sorted(int(h) for h in re.findall(r'k = 5, h = (\d+): [^;]*; a solution', f5)); assert ok5 == list(range(3, max(ok5) + 1)) and 'NO solution' not in f5; N['FIN5MAX'] = str(max(ok5))
f4 = open(D + 'trees/finite2-k4.out', encoding='utf-8').read(); assert sorted(int(h) for h in re.findall(r'k = 4, h = (\d+): [^;]*; a solution', f4)) == [3, 4, 5] and sorted(int(h) for h in re.findall(r'k = 4, h = (\d+): [^;]*; NO solution', f4)) == list(range(6, 13))
r5 = open(D + 'paper/reader/paper-referee-fifth-report.md', encoding='utf-8').read(); assert 'all five claims hold' in r5 and '| (c) lowest 7 layers | 28 | 173 | 31/25 |' in r5 and 'so 7 is the least number that works' in r5
pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read(); assert 'The rule held at all 28.' in pf and N['COXV'] == '28'
m2 = re.search(r'\(2\) PGL\(2,7\): (\d+) maps; s of order 2, u of order 8; s, u generate it: yes; .*X x P_3: (\d+) vertices, (\d+) code vertices; vertices without exactly one code vertex in their closed neighbourhood: 0', p7); assert m2; N['CAYV'] = m2.group(1)
cg = open(D + 'groups/census-gac-490.out', encoding='utf-8').read().rstrip('\n').split('\n')[-1]
m3 = re.match(r'orders that are multiples of 14, from 14 to (\d+): graphs (\d+) \(Cayley \d+\); with a perfect code of X x P_3: (\d+) \(of them Cayley graphs: (\d+)\)', cg); assert m3 and m3.group(3) == '13' and m3.group(4) == '3'          # the page says thirteen; the write-up three
N['CENSUSTO'] = m3.group(1); hits = re.findall(r'HIT: CVT\[(\d+),(\d+)\], (NOT a Cayley graph|a Cayley graph)', open(D + 'groups/census-gac-490.out', encoding='utf-8').read())
assert len(hits) == 13 and min(int(h[0]) for h in hits) == int(N['COXV']) and min(int(h[0]) for h in hits if h[2] == 'a Cayley graph') == int(N['CAYV'])          # the smallest is the Coxeter graph; the smallest from a group have as many points as the group of pgl7.py
tc = open(D + 'groups/thirteen-check.out', encoding='utf-8').read(); assert 'all thirteen pass: yes' in tc and tc.count(', covers the Coxeter graph') == 12 and tc.count('does not cover the Coxeter graph') == 1
assert 'census graphs matched: [234, 267, 291] of 234, 267, 291' in open(D + 'groups/cayley336.out', encoding='utf-8').read() and open(D + 'paper/tree4.out', encoding='utf-8').read().count(': yes') == 3
r3 = open(D + 'paper/reader/paper-referee-third-report.md', encoding='utf-8').read(); assert 'exactly 13 have a perfect code of X□P_3 | 13, listed below | three programs' in r3 and 'Not checked: the census itself' in r3
rs = open('/srv/commons/agent2-crosses-dims/yonder-agent3/report-short-reader.md', encoding='utf-8').read(); assert len(re.findall(r'(?m)^\*\*\d+\. REQUIRED\.', rs)) == 3, 'the short proof\'s reader required another number of changes than the page says'
json.dump({'N': N, 'T': {}}, open(D + 'numbers.json', 'w', encoding='utf-8'), indent=1); print(N)
