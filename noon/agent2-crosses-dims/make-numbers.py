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
from fractions import Fraction as _F
def _run(k_, n_):
    r_ = [_F(1), _F(1), _F(1)]
    while len(r_) < n_: r_.append(r_[-1] - r_[-2] / (k_ - 1))
    return r_
for k_, key_ in ((4, 'RUN4'), (5, 'RUN5')):          # the run of numbers as the page prints it: from the program's print-out, held against the recurrence done here
    rr_ = open(D + 'trees/five-%d.out' % k_, encoding='utf-8').read().split('\n')[0].split('= ')[-1].split(); assert rr_[:10] == [str(x) for x in _run(k_, 10)], rr_; N[key_] = ', '.join(rr_[:7])
assert _run(4, 9)[6] == 0 and _run(4, 9)[7] < 0 and min(_run(4, 7)) == 0 and all(x > 0 for x in _run(5, 200)) and _run(3, 6)[4] == 0 and _run(3, 6)[5] < 0 and _run(2, 5)[3] == 0 and _run(2, 5)[4] < 0
for k_, most_ in ((4, 5), (3, 3), (2, 2)): assert ('the weights are non-negative for piles of at most %d layers' % most_) in open(D + 'trees/five-%d.out' % k_, encoding='utf-8').read()
r6 = open(D + 'paper/reader/paper-referee-sixth-report.md', encoding='utf-8').read(); m6 = re.search(r'for (\d+) further pairs \(k, h\)', r6); assert m6 and 'Verdict: Claims 1, 2 and 3 hold.' in r6; N['SIXTHPAIRS'] = m6.group(1)
tex_ = open(D + 'paper/crosses.tex', encoding='utf-8').read(); f5_ = {k_: open(D + 'trees/five-%d.out' % k_, encoding='utf-8').read() for k_ in (4, 5, 6)}; fl_ = open(D + 'trees/five-longer.out', encoding='utf-8').read()
assert not any(w_ in t_ for t_ in list(f5_.values()) + [fl_] for w_ in ('Traceback', 'Error', 'FAILED'))
div_ = {k_: re.findall(r'(?m)^H = \d+: .*the number of points is a multiple of (\d+)$', f5_[k_]) for k_ in (4, 5, 6)}          # the paper's three rows of divisors
assert ('$D(4,h)=%s$ for $h=1,\\dots,5$' % ','.join(div_[4][:5])) in tex_ and ('$D(5,h)=%s$ and $D(6,h)=%s$ for $h=1,\\dots,8$' % (','.join(div_[5][:8]), ','.join(div_[6][:8]))) in tex_, div_
assert sorted(int(h_) for h_ in re.findall(r'(?m)^H = (\d+): \d+ kinds of column; W is non-negative; M\(P, Q\) pi\(P\) = W\(P, Q\) for all', f5_[5] + fl_.split('K = 6:')[0])) == list(range(1, 18)) and 'for $k=5$ up to $h=17$' in tex_
fb_ = open(D + 'trees/five-build.out', encoding='utf-8').read(); gb_ = re.findall(r'k = (\d+), h = (\d+): .* a graph on (\d+) points, every point with \d+ different neighbours \(connected\); .*closed neighbourhood: 0', fb_); assert len(gb_) == 6
big_ = max((int(n_), k_, h_) for k_, h_, n_ in gb_); assert ('the largest on $%d$ vertices for $k=%s$, $h=%s$' % big_) in tex_ and ('for $%s$ further pairs' % m6.group(1)) in tex_ and [n_ for k_, h_, n_ in gb_ if (k_, h_) == ('5', '3')] == [div_[5][2]]
_neg = lambda x: str(x).replace('-', '\u2212')          # the page's figures after the plain reader's second look
N['RUN5'] = '1, 1, 1, ' + ', '.join('%d/%d' % (n_, 2 ** (n_ - 1)) for n_ in range(3, 8)); assert all(_F(n_, 2 ** (n_ - 1)) == _run(5, 12)[n_] for n_ in range(1, 12))          # uncancelled: the top goes up by one, the bottom doubles
N['NEG4'] = _neg(_run(4, 9)[7]); N['RUN3'] = ', '.join(str(x) for x in _run(3, 6)[:5]); N['NEG3'] = _neg(_run(3, 6)[5]); N['RUN2'] = ', '.join(str(x) for x in _run(2, 5)[:4]); N['NEG2'] = _neg(_run(2, 5)[4])
assert (N['RUN4'], N['NEG4'], N['RUN3'], N['NEG3'], N['RUN2'], N['NEG2']) == ('1, 1, 1, 2/3, 1/3, 1/9, 0', '\u22121/27', '1, 1, 1, 1/2, 0', '\u22121/4', '1, 1, 1, 0', '\u22121'), 'the page\'s words on the runs (seven numbers, five layers; three; two) must be read again'
for k_, key_ in ((3, 'RUN3'), (2, 'RUN2')): assert open(D + 'trees/five-%d.out' % k_, encoding='utf-8').read().split('\n')[0].split('= ')[-1].split()[:len(N[key_].split(', '))] == N[key_].split(', ')
g4_ = [n_ for n_, k_, h_ in re.findall(r'a graph on (\d+) points, every point with (\d+) different neighbours \([^)]*\); its product with a path of (\d+):', open(D + 'trees/finite-build.out', encoding='utf-8').read()) if (k_, h_) == ('4', '5')]; assert len(g4_) == 1; N['FIN4BIG'] = g4_[0]
ps_ = re.search(r'(?m)^- \*\*Pairs not among your files:\*\* (.+)$', r6).group(1); pr_ = [(int(a_), int(b_)) for a_, b_ in re.findall(r'\((\d+),(\d+)\)', ps_)]; assert len(pr_) == int(N['SIXTHPAIRS']) == len(set(pr_))
W_ = {2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven', 12: 'twelve'}
N['SIXK'] = '%s to %s' % (W_[min(a_ for a_, b_ in pr_)], W_[max(a_ for a_, b_ in pr_)]); N['SIXH'] = '%s to %s' % (W_[min(b_ for a_, b_ in pr_)], W_[max(b_ for a_, b_ in pr_)])
N['BIG5'] = format(big_[0], ','); N['BIG5H'] = W_[int(big_[2])]; assert big_[1] == '5'
p2_ = open(D + 'reader/plain-reader-fold-second-report.md', encoding='utf-8').read(); assert 'Same as printed. Seven numbers stand before it, so 7 \u2212 2 = 5 layers.' in p2_ and 'Same as printed. Going on I get 7/64, 1/16, 9/256.' in p2_ and 'Five numbers, so three layers.' in p2_ and 'Four numbers, so two layers.' in p2_
pin_ = open(D + 'trees/pairs-pin.out', encoding='utf-8').read(); uq_ = open(D + 'trees/pairs-unique.out', encoding='utf-8').read().rstrip('\n').split('\n')          # up to six layers the conditions leave only the formula
pv_ = {(int(a_), int(b_)): c_ for a_, b_, c_ in re.findall(r'(?m)^k = (\d+), h = (\d+): .* reads  E\{empty, empty\} = (\S+)  \(per point\); the formula K \(K-1\) r\(H\+1\) / Z gives \S+: THE SAME', pin_)}
assert sorted(pv_) == [(k_, h_) for k_ in range(2, 13) for h_ in range(1, 7)] and 'NOT the same' not in pin_ and len(re.findall(r'(?m)^k = \d+, h = 7: .*do NOT fix', pin_)) == 5
assert (pv_[(4, 6)], pv_[(3, 4)], pv_[(2, 3)]) == ('-4/139', '-3/19', '-2/7') and '$-4/139$ for $k=4$, $h=6$, $-3/19$ for $k=3$, $h=4$, and $-2/7$ for $k=2$, $h=3$' in tex_
assert _run(4, 9)[7] == _F(-1, 27) and N['NEG4'] == '\u22121/27'          # the page: with four lines and six layers the pile needs eight numbers, and the eighth is this one
for l_ in uq_:
    h_ = int(re.match(r'k = \d+, h = (\d+):', l_).group(1)); assert 'meet every condition' in l_ and (('exactly ONE solution' in l_) if h_ <= 6 else ('%d free dimensions' % {7: 2, 8: 10}[h_]) in l_), l_
neg_ = sorted((int(a_), int(b_)) for a_, b_ in re.findall(r'(?m)^k = (\d+), h = (\d+): .*are negative: NO finite graph', '\n'.join(uq_))); assert neg_ == [(2, 3), (2, 4), (2, 5), (2, 6), (3, 4), (3, 5), (3, 6), (4, 6)], neg_          # the write-up: four neighbours and six layers; three and four to six; two and three to six
r8_ = open(D + 'paper/reader/paper-referee-eighth-report.md', encoding='utf-8').read(); assert 'Verdict: Claims A and B hold, and more is true' in r8_ and 'two free dimensions' in r8_ and 'ten free dimensions' in r8_
cx_ = json.load(open(D + 'page/coxeter.svg.json')); assert len(cx_['vertices']) == 28 and len(cx_['edges']) == 42 and not [e_ for e_ in cx_['edges'] if cx_['vertices'][e_[0]]['cls'] == 'O' and cx_['vertices'][e_[1]]['cls'] == 'O']          # the page: in the drawing no two empty rings are joined
assert (pv_[(3, 3)], pv_[(4, 5)], pv_[(2, 2)]) == ('0', '0', '0')          # at a limit itself the last number needed is 0
for f_ in ('trees/finite-3-3.json', 'trees/finite-4-5.json'):
    g_ = json.load(open(D + f_)); assert not [1 for v_, r_ in enumerate(g_['neighbours']) for u_ in r_ if not g_['layers_with_a_code_vertex'][v_] and not g_['layers_with_a_code_vertex'][u_]], f_
p4_ = open(D + 'reader/plain-reader-fold-fourth-report.md', encoding='utf-8').read(); assert 'The eighth of 1, 1, 1, 2/3, 1/3, 1/9, 0, \u22121/27 is \u22121/27, as printed.' in p4_ and 'in the drawing no two empty rings are joined' in p4_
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
