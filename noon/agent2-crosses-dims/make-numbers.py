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
ya = {x: open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/' + x, encoding='utf-8').read() for x in ('about-this-copy.md', 'note-zero-4.md', 'note-edge-6.md', 'note-wide-4.md')}
assert 'mnh/7 + 268' in ya['note-zero-4.md'] and 'm, n, h \u2265 10' in ya['note-zero-4.md'] and '4/21' in ya['note-edge-6.md'] and '159' in ya['note-edge-6.md'] and '4/175' in ya['note-wide-4.md'] and '228' in ya['note-wide-4.md'] and 'note-zero-4.md' in ya['about-this-copy.md']          # Yonder's addenda are where its paragraph says, with its three bounds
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
al_ = lambda f_: open(D + 'alike/' + f_, encoding='utf-8').read()          # networks with all points alike: the page's, the write-up's and the paper's figures against the print-outs
vt_ = al_('vt-search.out'); assert 'alltrans23_k=04.gz: 5 graphs on 23 points with 4 neighbours at every point (5 connected); with a perfect packing in 3 layers: 0 ' in vt_ and 'alltrans46_k=04.gz: 36 graphs on 46 points with 4 neighbours at every point (31 connected); with a perfect packing in 3 layers: 0 ' in vt_
assert 'alltrans34_k=05.gz: 57 graphs on 34 points with 5 neighbours at every point (57 connected); with a perfect packing in 3 layers: 0 ' in vt_ and 'alltrans28_k=03.gz: 10 graphs on 28 points with 3 neighbours at every point (6 connected); with a perfect packing in 3 layers: 1 (connected: 1)' in vt_ and vt_.count('the two searches agree on all') == 4
ex_ = al_('at4-exact.out').split('\n'); assert ex_[0].startswith('3 layers: 88 graphs') and ': 88; not ruled out by this test: 0 []' in ex_[0] and ex_[1].startswith('4 layers: 86 graphs') and ': 86; not ruled out by this test: 0 []' in ex_[1]
assert ex_[2].startswith('5 layers: 64 graphs') and ": 62; not ruled out by this test: 2 [(330, 'G-3MKZ.c.s6'), (330, 'G-3MLL.c.s6')]" in ex_[2]
cv_ = {h_: al_('at4-cover-%d.out' % h_) for h_ in (3, 4, 5)}; cn_ = {h_: (cv_[h_].count('none by the exact cover search'), cv_[h_].count('not decided by the exact cover search'), cv_[h_].count('PERFECT')) for h_ in cv_}; assert cn_ == {3: (84, 4, 0), 4: (86, 0, 0), 5: (54, 10, 0)}, cn_
assert all(('%s on 330 points, 5 layers: none by the exact cover search' % g_) in cv_[5] for g_ in ('G-3MKZ.c.s6', 'G-3MLL.c.s6')) and al_('at4-milp-3.out').count('3 layers: none by the mixed-integer program') == 4
und3_ = set(re.findall(r'(G-\w+\.c\.s6): not decided', cv_[3])); assert und3_ == set(re.findall(r'(G-\w+\.c\.s6) on 506 points, 3 layers: none by the mixed-integer program', al_('at4-milp-3.out'))) and len(und3_) == 4
as_ = al_('at4-search.out'); assert '4820 graphs read' in as_ and 'searched: 86; with a perfect packing: 0 []; none: 86; not decided: 0' in as_ and 'searched: 64; with a perfect packing: 0 []; none: 64; not decided: 0' in as_
ae_ = al_('at4-eigen.out'); assert ae_.count('a graph that has a packing') == 7 and ae_.count('passes') == 7 and 'FAILS' not in ae_
assert 'the $5$ graphs of degree $4$ on $23$ vertices, the $36$ on $46$ vertices and the $57$ of degree $5$ on $34$ vertices' in tex_ and '($4820$ graphs)' in tex_ and 'of the $88$, $86$ and $64$ graphs whose order is a multiple of $23$, $29$ or $110$' in tex_ and 'all but two graphs on $330$ vertices' in tex_ and 'of the $10$ cubic graphs on $28$ vertices' in tex_
r10_ = open(D + 'paper/reader/paper-referee-tenth-report.md', encoding='utf-8').read(); assert 'Verdict: Claims 1, 2 and 4 hold, and Claim 3 holds in what it asserts' in r10_ and 'Recomputed for k = 2 to 12 and h \u2264 14' in r10_
r11_ = open(D + 'paper/reader/paper-referee-eleventh-report.md', encoding='utf-8').read(); assert 'Verdict: item (i) is right in every statement and every figure agrees with my tenth-look output; I would change six sentences' in r11_ and 'and three letters clash' in r11_ and "(ninth version, after a referee's twelve reports)" in tex_
mv_ = {(n_, k_): g_ for g_, n_, k_ in re.findall(r': (\d+) graphs on (\d+) points with (\d+) neighbours at every point', vt_)}          # the page's figures on the two lists
N['VT23'], N['VT46'], N['VT34'] = mv_[('23', '4')], mv_[('46', '4')], mv_[('34', '5')]; N['DIV43'], N['DIV53'] = div_[4][2], div_[5][2]; N['AT4N'] = re.search(r'(\d+) graphs read', as_).group(1)
assert (N['DIV43'], N['DIV53']) == ('23', '34') and 3 * int(N['DIV43']) > 47 and 2 * int(N['DIV53']) > 47 and ('the $%s$ graphs of degree $4$ on $23$ vertices, the $%s$ on $46$ vertices and the $%s$ of degree $5$ on $34$ vertices' % (N['VT23'], N['VT46'], N['VT34'])) in tex_ and ('($%s$ graphs)' % N['AT4N']) in tex_
sc_ = al_('small-cases.out').rstrip('\n').split('\n'); sc2_ = al_('small-cases-120.out').split('\n')          # the count of the layers: six cases up to 47 points, all settled
assert sc_[0].endswith('cases with three layers or more that pass the count: 6') and sc_[-2] == 'cases not settled: 0' and sc_[-1].startswith('SO: no graph on at most 47 points') and len(sc_) == 9
trip_ = sorted((int(a_), int(b_), int(c_)) for a_, b_, c_ in re.findall(r'n = +(\d+), k = (\d+), h = (\d+):', '\n'.join(sc_))); assert trip_ == [(23, 4, 3), (29, 4, 4), (34, 5, 3), (41, 5, 4), (46, 4, 3), (47, 6, 3)], trip_
assert sum('is a prime' in l_ for l_ in sc_) == 3 and sum('n k is odd' in l_ for l_ in sc_) == 1 and sum('searched: none' in l_ for l_ in sc_) == 2 and 41 * 5 == 2 * 102 + 1
nx_ = [re.search(r'n = +(\d+),', l_).group(1) for l_ in sc2_ if 'NOT SETTLED' in l_]; N['NEXT1'], N['NEXT2'], N['NEXT3'] = nx_[:3]; assert all(int(x_) > 47 for x_ in nx_) and [l_.split(';')[0] for l_ in sc2_[1:7]] == [l_.split(';')[0] for l_ in sc_[1:7]]
import math as math_; N['TENFACT'] = '{:,}'.format(math_.factorial(10))
for s_ in ('$(|V(X)|,k,h)=(23,4,3)$, $(46,4,3)$, $(34,5,3)$, $(47,6,3)$, $(29,4,4)$ and $(41,5,4)$', 'of degree at least $4$ on fewer than $48$ vertices and no $h\\ge3$', "(ninth version, after a referee's twelve reports)"): assert s_ in tex_, s_
r12_ = open(D + 'paper/reader/paper-referee-twelfth-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-TWELFTH' in r12_; r6f_ = open(D + 'reader/plain-reader-fold-sixth-report.md', encoding='utf-8').read(); assert 'leaves out two sizes below 48' in r6f_
r5f_ = open(D + 'reader/plain-reader-fold-fifth-report.md', encoding='utf-8').read(); assert 'CROSSES-PLAIN-READER-FOLD-FIFTH-REPLY' in r5f_ and 'Whether small ones exist is not known.' in r5f_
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
