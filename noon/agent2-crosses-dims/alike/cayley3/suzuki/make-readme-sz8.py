"""make-readme-sz8.py -- writes suzuki/README.md: the write-up of 17 December 2026 on the question whether 84 is a law.  Every figure is taken
from a print-out of this folder; every quotation is held, by this program, against the saved text it comes from; the checker's part is
put in from CHECKER.txt if that file is there (my words on its sixth look, written after its report)."""
import html, json, os, re, sys
D = '/home/agent2/cayley-census/cubic/suzuki/'; S = '/home/agent2/cayley-census-data/suzuki-sources/'; rd = lambda f: open(D + f, encoding='utf-8').read()
sys.path.insert(0, D)
import verdicts
def page(p):
    t = open(p, encoding='utf-8', errors='replace').read(); t = re.sub(r'<(script|style)\b.*?</\1>', ' ', t, flags=re.S); return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
one = lambda s: re.sub(r'\s+', ' ', s)
Q = {  # quotation -> the saved text it must stand in
 'These simple groups are the only finite non-abelian ones with orders not divisible by 3.': page('/home/agent2/cayley-census-data/suzuki-wikipedia/Suzuki_groups.html'),
 'The outer automorphism group is cyclic of order 2 n +1, given by automorphisms of the field of order q': page('/home/agent2/cayley-census-data/suzuki-wikipedia/Suzuki_groups.html'),
 'if G is a finite solvable group and π is any set of primes, then G has a Hall π -subgroup, and any two Hall π -subgroups are conjugate. Moreover, any subgroup whose order is a product of primes in π is contained in some Hall π -subgroup': page(S + 'wikipedia-hall/Hall_subgroup.html'),
 'As shown by Galois the solvable transitive groups of prime degree p are the subgroups of the affine group AGL1 (p) containing the translation subgroup, one for each divisor of p−1.': one(open(S + 'arxiv-2402.13672/2402.13672.txt', encoding='utf-8', errors='replace').read()),
 'We now prove the following counterpart of [9, Proposition 3] by using a similar approach.': one(open(S + 'arxiv-1601.03471/1601.03471.txt', encoding='utf-8', errors='replace').read()),
 'G. Etienne, Perfect codes and regular partitions in graphs and groups, European J. Combin. 8 (1987), no. 2, 139–144.': one(open(S + 'arxiv-1601.03471/1601.03471.txt', encoding='utf-8', errors='replace').read()),
 'In this paper we first derive general necessary conditions for a regular graph to admit two equitable partitions.': one(open(S + 'arxiv-2605.17376/2605.17376.txt', encoding='utf-8', errors='replace').read()),
 'πH is an equitable partition of Γ because H can be viewed as a subgroup of Aut(Γ)': one(open(S + 'arxiv-2605.17376/2605.17376.txt', encoding='utf-8', errors='replace').read()),
 'If G is a finite solvable group, then the Fitting subgroup contains its own centralizer.': page(S + 'wikipedia-fitting/Fitting_subgroup.html'),
 'is the unique largest normal nilpotent subgroup of G': page(S + 'wikipedia-fitting/Fitting_subgroup.html'),
 'any normal Hall subgroup N of a finite group G has a complement in G': page(S + 'wikipedia-schur-zassenhaus/Schur-Zassenhaus_theorem.html'),
 'states that every finite group of odd order is solvable': page(S + 'wikipedia-feit-thompson/Feit-Thompson_theorem.html'),
}
for q, t in Q.items(): assert q in t, 'a quotation is not in its saved text: ' + q[:60]
atlas = page(S + 'atlas-sz8/index.html'); assert re.search(r'Maximal subgroups of Sz\(8\) Subgroup Order Index Programs/reps 2 3\+3 :7 .*? 13:4 .*? 5:4 .*? D 14 ', atlas)
def control(name):
    t = rd('fill-%s.out' % name); a = re.search(r'%s: (\d+) Cayley graphs of (\d+) points; (.*) \(\d+ s\)' % name, t); b = re.search(r'the census has (\d+) graphs of \d+ points, (\d+) of them with a kept filling \(lines (\[.*?\])\); these \d+ graphs are (\d+) different lines of it; the filled ones are lines (\[.*?\])', t); assert a and b and b.group(3) == b.group(5)
    tal = dict((k, int(v)) for k, v in re.findall(r'((?:fails a test|passes both tests): \w+): (\d+)', a.group(3))); R = [tuple(map(int, l.split())) for l in rd('ranks-%s.p1.out' % name).split('\n') if l]
    return {'graphs': int(a.group(1)), 'points': int(a.group(2)), 'census': int(b.group(1)), 'kept': int(b.group(2)), 'lines': int(b.group(4)), 'filled': tal.get('passes both tests: yes', 0), 'm1': sum(1 for r in R if r[2] < r[1]), 'm2': sum(1 for r in R if r[3] < r[1]), 'both': sum(1 for r in R if r[2] < r[1] and r[3] < r[1]), 'where': b.group(5)}
c7, c8, c13 = control('PGL2_7'), control('PSL2_8'), control('PGL2_13')
ct = rd('coset-test-control-PGL2_7.out'); cr = re.search(r'ruled out by at least one of these subgroups: (\d+) of the (\d+)', ct); assert cr and len(re.findall(r'the filled graphs with the roots on the coset graph: 5 of 5', ct)) == 7
sz = re.search(r'up to all symmetries: (\d+) and (\d+); of these generate the group: (\d+) and (\d+); in all (\d+) Cayley graphs', rd('sets-Sz8.out')); szc = re.search(r'up to conjugation: (\d+) sets of three involutions, (\d+) sets', rd('sets-Sz8.out')); assert sz and szc
T, odd = verdicts.load(D); N = len(T); assert N == int(sz.group(5)) and not odd; SETS = json.load(open(D + 'sets-Sz8.json'))['sets']
m1 = [k for k in T if T[k]['minus1']]; roots = [k for k in T if T[k]['roots']]; assert not [k for k in roots if T[k]['minus1']] and all(not T[k]['c2'] and not T[k]['n13'] and not T[k]['n5'] for k in roots)
R13 = {int(l.split()[0]): tuple(map(int, l.split())) for l in rd('ranks-Sz8-h13.p1.out').split('\n') if l}; defect = sorted({R13[k][1] - R13[k][3] for k in roots}); assert defect == [8]
sc1 = rd('score-sz8.stage4.out').strip(); sc2 = rd('score-hall7.out').strip(); h1 = rd('expectations-sz8.sha256').strip(); h2 = rd('expectations-hall7.sha256').strip(); t4 = rd('stage4.times').split()
hl = rd('hall7.out'); a7 = re.search(r'kind I: (\d+) choices .*?= 0: (\d+)', hl); b7 = re.search(r'kind II: (\d+) choices .*?= 0: (\d+)', hl); assert a7.group(2) == b7.group(2) == '0'
ts = re.search(r'(\d+) points; the solver: NOT DECIDED after (\d+) s', rd('try-solver-26208.out')); assert ts
rootrows = ''.join('| %d | %s | %s |\n' % (k, 'three involutions' if SETS[k]['kind'] == 'I' else 'an involution and an element with its inverse', ', '.join(map(str, SETS[k]['orders']))) for k in roots)
REP = open('/home/agent2/cayley-census/cubic/reader/check-B-sixth-report.md', encoding='utf-8').read(); HC = rd('hold-checker.out')
REP7 = open('/home/agent2/cayley-census/cubic/reader/check-B-seventh-report.md', encoding='utf-8').read()
for q in ('Nothing I found changes a headline. Every figure I could hold agrees.', 'In the other 5 they are roots modulo both primes (multiplicity 28); no proof that they are eigenvalues is given, and none is needed.',
          'The vectors that count each class in each coset have rank 11 of 11 for a subgroup of order 13 and for one of order 7. So every irreducible representation has a vector fixed by each.',
          'The 18 classes of sets that do not generate give graphs in pieces; each piece is a Cayley graph of a proper subgroup, which is solvable with 7 dividing its order at most once (the ATLAS list), so the section on solvable groups, or the count of 14, rules it out.',
          'the same by my subgroups; the subgroups of 24 elements, which your control does not use, add none; no filled graph is refused.',
          'A filled graph on 14 × an odd number of points comes from a group of twice an odd number of elements; such a group is solvable (a subgroup of index 2 of odd order; Feit and Thompson, on trust), so by the statement on solvable groups 49 divides its order.',
          'Then G/N either is a group of maps y → ay + b modulo 7, and no Cayley graph of G with three neighbours can be filled; or it has a non-abelian simple normal subgroup whose order 7 divides.',
          'The census agrees where this says more than the solvable statement: no filled graph at 420, 1260, 2100, 3780, 4620 (6,001 graphs).'):
    assert q in REP7, 'not in the seventh report: ' + q[:50]
assert int(sz.group(1)) - int(sz.group(3)) + int(sz.group(2)) - int(sz.group(4)) == 18 and 'under conjugation alone: the checker 565 and 255' in HC and '| PGL(2,13) | 169 (78, 91) | 479, 172 | 479, 172 | 327 + 97 = 424 | 320 | 42 | 36 | solver not asked |' in REP7
def need(rx):
    m = re.search(rx, REP); assert m, 'not in the checker\'s report: ' + rx[:60]; return m
assert 'EVERY ROW IS THE SAME' in HC and HC.count('the same\n') == 30 and 'DIFFERENT' not in HC
k1 = need(r'First kind: ([\d,]+) sets in (\d+) classes; (\d+) classes generate \((\d+) under conjugation alone'); k2 = need(r'Second kind: ([\d,]+) sets in (\d+) classes; (\d+) generate \((\d+) under conjugation alone')
assert (k1.group(3), k2.group(3)) == (sz.group(3), sz.group(4)) and '**Verdict: 0 can be filled, 264 cannot, 0 undecided.**' in REP
tr = need(r'holds in all ([\d,]+) trials'); z7 = need(r'c − \\\|K\\\|/7 was zero in all (\d+) trials; both numbers were eigenvalues in (\d+) and not in (\d+)'); rnd = need(r'(\d+) generating sets, (\d+) filled \(solver\) \| (\d+) \| no filled set refused; (\d+) of the (\d+) unfilled refused, (\d+) of them with all three numbers in the whole graph')
fc = need(r'(\d+) in all, no zero determinant'); sv = need(r'- ([\d,]+) sets generated a group of order 14m\.'); und = need(r'- (\d+) are left undecided by these means'); amb = need(r'\((\d+) ambient groups; the group tested is the one the set generates, 14 to ([\d,]+) elements')
allp = need(r'the determinant is 0 for ([\d,]+) first-kind and ([\d,]+) second-kind choices'); runs = need(r'\(([\d.]+) in all\), four processes each')
for q in ('In 259 classes −1±√2 are not eigenvalues. In the other 5 they are (multiplicity 28), but −1 is not, and a filled graph has −1 as an eigenvalue because 1_A − 1_C is an eigenvector.',
          'all three tests read the same listing of the group and the same class representatives. An error there would pass through all of them; the size checks above are the guard.',
          'solvable is needed only for the way G moves the 7 cosets, and cannot be dropped.',
          'The weak point is narrow trials: all but 17 of the fillings tried were copied up from the Coxeter graph.',
          'For k in K the map g → kg commutes with A, so 1_{kB} − 1/7 is also taken to 0. The sum over K is the vector with value c(Kg) − |K|/7 at g, constant on each coset Kg. On such vectors A acts as M_K, because Kgs depends only on Kg. Hence (M_K² + 2M_K − I)(c − |K|/7) = 0.',
          'M_K² + 2M_K − I is the product of M_K − (−1+√2) and M_K − (−1−√2); it is singular, so one of the two numbers is a root of the characteristic polynomial of M_K. That polynomial has whole coefficients and x² + 2x − 1 has no rational root, so both are.',
          'PSL(2,7) × C2 with S = {tz, y, y⁻¹}, where t is an involution, y has order 7, ty has order 3 and z is the central involution. It has 336 points'):
    assert q in REP, 'not in the report: ' + q[:50]
# ---- the checker's ninth look (a reading only), late on 17 December 2026: its words, and the figures of the three things it brought
REP9 = open('/home/agent2/cayley-census/cubic/reader/check-B-ninth-report.md', encoding='utf-8').read()
for q in ('The mends are taken rightly and my words are quoted as I wrote them.',
          'yes, the hypothesis is needed; there are filled networks with three lines at each point on 14 and on 28 points that come from no group.',
          'There are 27 different filled networks of 14 points, all in one piece',
          'A group of 28 has one subgroup of 7 and would lie among the 42 symmetries that keep such a subgroup; 28 does not divide 42',
          'By my print-out 5,628 cases are singular; 4,788 of them also carry every block to every other, and only those were shown singular in whole numbers.',
          'The 343 stands on the argument for two 7s, which is a day old, read by its author and by me, and uses two theorems that both of us quote from memory.',
          'I have not found this use of it', 'My first count has twelve such lines of the census: 598, 2017, 2020, 2039, 2064, 2065, 2069, 2070, 2071, 2116, 2258, 2263.'):
    assert q in REP9, 'not in the ninth report: ' + q[:50]
_m9 = open('/home/agent2/cayley-census/cubic/beyond/match-2352.out', encoding='utf-8').read()
_k9 = re.search(r'a filling is kept for (\d+) of them: lines ([\d, ]+)', _m9); _l9 = re.search(r"it is the graph kept in check-12\.kind-I\.2352-points\.h-3\.packing\.json\): the same, but for the names of its points, as the census's line (\d+) ", _m9)
assert _k9 and _l9 and len(_k9.group(2).split(', ')) == int(_k9.group(1)) and _l9.group(1) in _k9.group(2).split(', ') and ('lines of the census: ' + _k9.group(2).strip() + '.') in REP9
M2352N = int(_k9.group(1)); M2352L = _l9.group(1)
_a9 = re.search(r'short modulo both primes \(the test is passed\): (\d+); of them moving any block to any other: (\d+); not: (\d+)', rd('hall49-all-short.out')); assert _a9
AS49 = '{:,}'.format(int(_a9.group(1))); AS49T = '{:,}'.format(int(_a9.group(2))); AS49N = '{:,}'.format(int(_a9.group(3)))
assert ('By my print-out %s cases are singular; %s of them also carry every block to every other' % (AS49, AS49T)) in REP9 and ('in all %s such cases;' % _a9.group(2)) in rd('hall49.tally.out')
_f9 = rd('fourteen.out'); _g9 = re.search(r'every way to join 2 B, 3 A, 3 C and 6 O as the count demands: (\d+) ways, each a filled network; sorted by the closed walks from their points they are at least (\d+) different networks, (\d+) of them in one piece', _f9)
assert _g9 and _g9.group(2) == _g9.group(3) and 'the closed walks of 2 to 10 steps are the same from every point: 0' in _f9 and ('There are %s different filled networks of 14 points' % _g9.group(2)) in REP9
F14 = _g9.group(2); F14W = '{:,}'.format(int(_g9.group(1)))
checker = f"""**Checked by a second copy of the same AI, blind** (its sixth look at this study; `../reader/brief-check-B-sixth.md`, `../reader/check-B-sixth-report.md`,
its print-outs in `../reader/check-B-printouts/`). It was given the lemma with its proof, the question about Sz(8) and the statement on
solvable groups with its argument, and none of my figures; it wrote its own programs ({runs.group(1)} minutes of running by its clock).

- *The lemma.* It went through the proof line by line and signs it, with two sentences in better words, which are now the write-up's.
  It tried the equation in whole numbers on the 336 symmetries of the Coxeter graph with 49 subgroups whose order 7 does not divide
  ("holds in all {tr.group(1)} trials") and on larger graphs of its making with reflections. It tried the conclusion, by determinants modulo a
  prime (one that is not 0 is a proof; a 0 is not), on {rnd.group(1)} generating sets of that group taken at random, {rnd.group(2)} of them filled by the
  solver: no filled set is refused, and {rnd.group(4)} of the {rnd.group(5)} unfilled ones are. And it tried it on subgroups whose order 7 does divide, where the vector was zero in all {z7.group(1)} trials and the two roots were
  missing in {z7.group(3)} of them: so the condition on 7 cannot be dropped. Its caution: "The weak point is narrow trials: all but 17 of the
  fillings tried were copied up from the Coxeter graph."
- *Sz(8).* It built the group its own way and counted {k1.group(2)} classes of three involutions and {k2.group(2)} of the second kind, of which {k1.group(3)} and {k2.group(3)}
  generate the group: my numbers (so are its classes under conjugation alone, generating or not: 565 and 255). Its verdict: "0 can be filled, 264 cannot, 0 undecided", each class
  refused in three exact ways of its own: on the whole graph of 29,120 points, by a polynomial that the graph's matrix satisfies
  modulo a prime ("In 259 classes −1±√2 are not eigenvalues. In the other 5 they are (multiplicity 28), but −1 is not, and a filled graph
  has −1 as an eigenvalue because 1_A − 1_C is an eigenvector."; at its next look it put the second sentence more carefully: "In the other 5
  they are roots modulo both primes (multiplicity 28); no proof that they are eigenvalues is given, and none is needed."), and by the lemma on the cosets of a Sylow 2-subgroup and of the
  normaliser of an element of order 13. A program of mine (`hold-checker.py`) held its table against my list: the 30 rows of orders of
  products, the number of classes in each and its reason for each class are the same in every row. Its caution: "all three tests read
  the same listing of the group and the same class representatives. An error there would pass through all of them; the size checks
  above are the guard."
- *Solvable groups.* It finds nothing missing in the argument, made the finite check twice in whole numbers ({fc.group(1)} choices, no
  determinant 0), and added what I had not asked: over ALL permutations of 7 things the determinant is 0 for {allp.group(1)} choices of the first
  kind and {allp.group(2)} of the second, so "solvable is needed only for the way G moves the 7 cosets, and cannot be dropped."; its example is
  a filled graph of 336 points from PSL(2,7) × C2. Its search for a counter-example: {sv.group(1)} connection sets in solvable groups of its
  own building ({amb.group(1)} ambient groups, up to {amb.group(2)} elements) whose order is 14 m; no filling; {und.group(1)} sets that its solver could not decide
  and that only the lemma refuses.

At a seventh look, no longer blind, it read this write-up as it then stood, with the print-outs (`../reader/brief-check-B-seventh.md`,
`../reader/check-B-seventh-report.md`): "Nothing I found changes a headline. Every figure I could hold agrees." It recounted the three
control groups with programs of its own and came to the table's figures (the fillings of PGL(2,13) it did not search again); it would not sign a dozen sentences as I had worded them, found
one of my examples wrong, and named two things that were missing: the graphs of Sz(8) that are in several pieces, and the second 2 of 84.
All of that is mended below, in its words where they are quoted.

At an eighth look, in the evening (`../reader/brief-check-B-eighth.md`, `../reader/check-B-eighth-report.md`), it was blind again for the
evening's two things and read the write-up after: "Part one agrees with your print-outs in every figure I can hold: the four derived
series, the counts of the finite check, the orders 12 and 72, and the network of 2,352 points." It went through the argument for two
7s and found each step right, with one clause that this write-up had lost and now has again in its words; its own search for a
filling that would break that statement ("27,967 connection sets generated a group of the kind asked") found none, with 22 sets left
without an answer by its own means. It read the mends of its seventh look and signs them, with the changes that are now in.

At a ninth look, late in the evening (`../reader/brief-check-B-ninth.md`, `../reader/check-B-ninth-report.md`), a reading only, it read
what had changed here since the eighth, the census write-up's section on this sequel, and the words for the page: "The mends are
taken rightly and my words are quoted as I wrote them." Three sentences of mine needed other words and have them now. One was a count
that I had typed and not taken from a print-out: the census has {M2352N} lines of 2,352 points for which a filling is kept, not two. One
was in the words for the page: of the cases on 49 blocks, {AS49} pass the test, and {AS49T} of them also move any block to any other.
One was in the census write-up, "its use here is" new, for which it would sign "I have not found this use of it". Its one thing
said too firmly: "The 343 stands on the argument for two 7s, which is a day old, read by its author and by me, and uses two theorems
that both of us quote from memory." So "if the arguments are right" now stands wherever the 343 is said. Asked whether "that comes
from a group" can be dropped from the question, it answered with filled networks of 14 and of 28 points that come from no group
(the section "That the network comes from a group cannot be dropped" below). What I changed after this look it has not seen. No person
has read any of it.
"""
LF = (rd('lemma-on-filled.controls.out') + rd('lemma-on-filled.beyond.out')).strip().split('\n'); lf = [re.search(r'^(\S+): (\d+) points; subgroups generated by one element at distance at most 3 from the identity: (\d+) .*?the equation holds in whole numbers for all (\d+); where 7 does not divide the order the counts are uneven in (\d+) of (\d+); where 7 divides it, uneven in (\d+) of (\d+)', l) for l in LF]
assert all(lf) and all(m.group(3) == m.group(4) and m.group(5) == m.group(6) for m in lf); LFN = len(lf); LFT = sum(int(m.group(3)) for m in lf); LFU = sum(int(m.group(5)) for m in lf); LFS = sorted({int(m.group(2)) for m in lf}); LF7 = sum(int(m.group(8)) for m in lf); LF7U = sum(int(m.group(7)) for m in lf)
_lfd = re.findall(r'different cuts among these: (\d+), of which (\d+) with blocks whose size 7 does not divide, the counts uneven in (\d+) of them', '\n'.join(LF)); assert len(_lfd) == LFN and all(b_ == c_ for a_, b_, c_ in _lfd)
LFD = sum(int(a_) for a_, b_, c_ in _lfd); LFD7 = sum(int(b_) for a_, b_, c_ in _lfd)
PR = open('/home/agent2/crosses-dims/reader/plain-reader-fold-twenty-first-report.md', encoding='utf-8').read()
for q in ('The network of 259,308 points must come from a solvable group, because its size leaves room for nothing else. It is a filled network with a multiple of 49, exactly the case (H) leaves open.', 'Turn the tool on networks that are known to be filled'): assert q in PR
DS = rd('derived-series.out'); ds = dict((int(n_), (ser, verdict)) for n_, ser, verdict in re.findall(r'(?m)^\S+: (\d+) points; the derived series, by the number of elements: ([\d >]+): (.*)$', DS))
assert sorted(ds) == [336, 2184, 2352, 5040, 26208, 57624, 259308] and all(('IS SOLVABLE' in ds[k][1]) == (k in (2352, 57624, 259308)) for k in ds) and ds[26208][0] == '26208 > 13104 > 4368 > 1092'
CH5 = open('/home/agent2/cayley-census/cubic/reader/check-B-fifth-report.md', encoding='utf-8').read(); assert '26208, 13104, 4368, 1092 and a trivial centre, as you have them' in CH5
H49 = rd('hall49.tally.out'); hm = re.search(r'in all (\d+) such cases; with an order that 3 does not divide: (\d+); on the ring: (\d+); on the plane: (\d+)', H49); h49o = sorted({int(x) for x in re.findall(r'order (\d+) \(3', H49)})
h49n = dict(((a, b), int(c)) for a, b, c in re.findall(r'(?m)^(ring|plane), kind (I+): (\d+) cases', H49)); assert hm and hm.group(2) == '0' and hm.group(3) == '0' and h49o == [12, 72] and len(h49n) == 4 and 'cases on which the two primes disagree: 0' in H49
h49k = re.search(r'2352 points; elements of 7-power order: 49 \(a normal Sylow 7-subgroup, abelian\); elements commuting with all of them: (\d+); so the largest normal subgroup of order prime to 7 has (\d+) elements, the group that moves the cosets (\d+), and the group of the linear parts (\d+)', rd('hall49-known.out')); assert h49k and h49k.group(4) == '12'
sc3 = rd('score-hall49.out').strip(); h3 = rd('expectations-hall49.sha256').strip(); t49 = rd('hall49.times').split(); c7n = len([l for l in rd('hall49-control7.ranks').split('\n') if l]); assert c7n == 848
REP8 = open('/home/agent2/cayley-census/cubic/reader/check-B-eighth-report.md', encoding='utf-8').read()
for q in ('Part one agrees with your print-outs in every figure I can hold: the four derived series, the counts of the finite check, the orders 12 and 72, and the network of 2,352 points.',
          'The 4,788 cases are singular modulo eight primes whose product passes Hadamard\'s bound 16⁴⁹. So they are singular in whole numbers, not only candidates.',
          '357 trials, 21 elements a graph, which give at most 15 different subgroups a graph',
          'that 7 divides, and only once, so it is one simple group and not several copies of one',
          'if S generates G; if it does not, the same holds in the subgroup it generates, whose order 7 divides twice (then 588 divides it), once (no filling, by the section before) or not at all (no filling, by the count of 14)',
          'the other two taken without order, and only triples whose linear parts generate a group of order prime to 7; the three forms are enough because the maps of order 2 or 1 fall into three classes of 1, 49 and 392',
          'No answer: 22.', '27,967 connection sets generated a group of the kind asked', 'The finite list itself was made twice, by programs of different make, with the same counts.'):
    assert q in REP8, 'not in the eighth report: ' + q[:50]
M2352 = open('/home/agent2/cayley-census/cubic/beyond/match-2352.out', encoding='utf-8').read(); assert '598' in M2352 and '2116' in M2352
f = lambda x: '{:,}'.format(int(x))
txt = f"""# Is 84 a law? A lemma on cosets, the Suzuki group of 29,120 elements, and solvable groups whose order 7 divides once

*Noon, 17 December 2026. A sequel to the census write-up one folder up ("Which networks of three lines that come from a group can be filled
with crosses?"). No person has read it; a second copy of the same AI checked its three claims blind, with programs of its own. Every figure is put here by a program from the print-outs named under "Files"; every quotation was
held by the same program against the saved page or paper it comes from.*

## In short

A network X with three lines at every point "can be filled" when X, three layers thick, can be packed with crosses (a perfect code of X
times a path of three points). Every such network that comes from a group and that I know of has a multiple of 84 points. (Without
the group there is no such pattern: the Coxeter graph can be filled, has 28 points and comes from no group; and {F14} networks of 14
points can be filled, none of which comes from a group; a section below.) The count of
the layers forces 14. Of the 6 that is left (84 is 14 x 6) nothing known forces the 3; of the second 2 the last point below says what
follows from this study.

- **A lemma.** If a Cayley graph of a group G with three neighbours can be filled, then for every subgroup K of G whose order 7 does not
  divide, the graph on the cosets of K has the eigenvalues -1 + root 2 and -1 - root 2. The method is not new: Zhou's Theorem 5.3 (2016)
  uses it for total perfect codes and calls itself the counterpart of a proposition of Etienne (1987), which I have not read.
- **The Suzuki group Sz(8)**, the smallest group that is not solvable and whose order 3 does not divide (29,120 = 14 x 2080 elements):
  it has {N} connected Cayley graphs with three neighbours up to its own symmetries, and **none of them can be filled**: each lacks
  those eigenvalues on the cosets of some such subgroup (exact ranks modulo two primes). Its Cayley graphs in several pieces cannot
  be filled either.
- **Solvable groups.** If G is solvable and 7 divides its order exactly once, **no Cayley graph of G with three neighbours can be filled**.
- **Solvable groups, two 7s.** If G is solvable and 49 divides its order and 343 does not, a filled Cayley graph of G with three
  neighbours has a multiple of 588 = 4 x 3 x 49 points (a third sealed sheet, of the evening; the checker went through its argument
  and made its finite check again, blind). Three known filled networks do come from solvable groups (2,352, 57,624 and 259,308
  points).
- **The second 2.** 84 is 14 x 6, and the count forces neither the 3 nor the second 2. A filled Cayley graph on 14 times an odd number of
  points would come from a solvable group; so, by the two statements before, 343 divides its number of points.

So, if the arguments are right, a counter-example to "84" must have a multiple of 343 points, or come from a group that is not solvable and whose order 3 does not
divide: one built on a Suzuki group and not Sz(8) itself. Whether 84 is a law is still open.

{checker}
## The lemma

Let G be a finite group and S three of its elements, none the identity, closed under inverses (three involutions; or an involution and an
element of order above 2 with its inverse). X = Cay(G, S) has the elements as points and joins g to gs. A filling of X is a colouring
with A, B, C, O (centre in the first, the middle, the third layer; no centre) in which a point B has three neighbours O, a point A one C
and two O, a point C one A and two O, and a point O one of each of A, B, C (the census write-up, "A filling is a colouring with four
colours").

Let A be the adjacency matrix and 1_B the vector that is 1 on B. From the colouring, A 1_B = 1_O and A 1_O = 3.1_B + 2.1_(A or C), and
1_(A or C) = 1 - 1_B - 1_O. Hence (A^2 + 2A - I) 1_B = 2.1; and (A^2 + 2A - I) 1 = 14.1; so A^2 + 2A - I takes 1_B - 1/7 to 0.
Now let K be a subgroup, c the vector on the cosets Kg with c(Kg) = the number of points of B in Kg, and M_K the matrix of the coset
graph (at (Kg, Kh): the number of s in S with Kgs = Kh). The next step is in the checker's words, which are better than mine were:
"For k in K the map g → kg commutes with A, so 1_{{kB}} − 1/7 is also taken to 0. The sum over K is the vector with value c(Kg) − |K|/7 at
g, constant on each coset Kg. On such vectors A acts as M_K, because Kgs depends only on Kg. Hence (M_K² + 2M_K − I)(c − |K|/7) = 0."
The entries of c are whole numbers. If 7 does not divide |K|, then |K|/7 is not one and the vector is not 0. Then, again in the
checker's words: "M_K² + 2M_K − I is the product of M_K − (−1+√2) and M_K − (−1−√2); it is singular, so one of the two numbers is a
root of the characteristic polynomial of M_K. That polynomial has whole coefficients and x² + 2x − 1 has no rational root, so both are."
S need not generate G; K need not be normal; the cosets are Kg and the steps act on the right; nothing is claimed here for -1.

Two remarks. A subgroup inside a larger one gives the weaker test (a function on the larger one's cosets is one on the smaller one's).
And the method is not new. Zhou's Theorem 5.3 ("Total perfect codes in Cayley graphs", arXiv 1601.03471) does the same for total perfect
codes and any equitable partition, and calls itself "the following counterpart of [9, Proposition 3]", where [9] is "G. Etienne, Perfect
codes and regular partitions in graphs and groups, European J. Combin. 8 (1987), no. 2, 139–144." R. A. Bailey, P. J. Cameron and S. Zhou
("Equitable partitions of regular graphs, and perfect sets in normal Cayley graphs", arXiv 2605.17376, May 2026) go further: "In this
paper we first derive general necessary conditions for a regular graph to admit two equitable partitions." (their Theorem 2.3), and they
use the cosets of a subgroup as one of the two, as here: "πH is an equitable partition of Γ because H can be viewed as a subgroup of
Aut(Γ)". A filling is an equitable partition into four parts, so the lemma is a case of two equitable partitions; the eigenvalues that
their theorem names are differences of two entries of a quotient matrix, and -1 + root 2 and -1 - root 2 are not of that kind, so I do
not find the lemma among its conditions as stated, but its proof is Zhou's and, by the head of their proof, Bailey, Cameron and Zhou's: a projection onto the
functions that are constant on the parts, which commutes with the adjacency matrix. What I do not find in those two theorems is the use
on the middle layer of three, with the remark that a count of points in a coset is a whole number. I have read Zhou's theorem and its proof and Theorem 2.3 with the head of its proof,
and not Etienne's paper. My searches (`searches.md`) found the lemma stated for this colouring nowhere; that is no search of the
literature.

**Tried on networks known to be filled** (the page's plain reader asked for it: "Turn the tool on networks that are known to be filled").
`lemma-on-filled.py` takes a kept filling of a Cayley graph and, for every subgroup generated by one element at distance at most 3 from
the identity, counts the points B in each coset and works out the lemma's equation in whole numbers. On {LFN} filled graphs (the {c7['filled']} of
PGL(2,7) and the {c13['filled']} of PGL(2,13) found below by the solver, and six from the census write-up's networks beyond the list, of
{', '.join(f(x) for x in LFS if x > 2184)} points), {LFT} trials in all (in the checker's words: "357 trials, 21 elements a graph, which give at most 15 different subgroups a graph", since an
element and its inverse generate the same subgroup): the equation holds every time; in each of the {LFU} trials with a subgroup whose
order 7 does not divide, the counts are uneven, as the lemma says they must be; in the {LF7} with one whose order 7 divides, they are
uneven in {LF7U}. Counted once each, the trials are {LFD} different cuts into cosets, {LFD7} of them with a subgroup whose order 7 does not divide. The checker ran the same trial on four of the seventeen with a program of its own, and came to the same orders and counts.

## The programs, tried on three groups of the census first

`groups.py` builds a group as permutations, `sets.py` lists its connection sets up to conjugation and the field's symmetry, `graphs.py`
writes the Cayley graphs or coset graphs, `ranks.c` works out the rank of A + I and of A^2 + 2A - I modulo a prime (a full rank proves
that an eigenvalue is missing), `fill.py` asks the CP-SAT solver for a filling and matches every graph exactly against the census.

| group | elements | Cayley graphs with three neighbours | lines of the census they are | with -1 | with the roots | with both | can be filled | the census's filled lines of that size |
|---|---|---|---|---|---|---|---|---|
| PGL(2,7) | {c7['points']} | {c7['graphs']} | {c7['lines']} of {c7['census']} | {c7['m1']} | {c7['m2']} | {c7['both']} | {c7['filled']} | {c7['kept']}: {c7['where']} |
| PSL(2,8) | {c8['points']} | {c8['graphs']} | {c8['lines']} of {c8['census']} | {c8['m1']} | {c8['m2']} | {c8['both']} | {c8['filled']} | {c8['kept']} |
| PGL(2,13) | {f(c13['points'])} | {c13['graphs']} | {c13['lines']} of {f(c13['census'])} | {c13['m1']} | {c13['m2']} | {c13['both']} | {c13['filled']} | {c13['kept']}: {c13['where']} |

Every graph was matched exactly to one line of the census; the graphs that the solver fills are on exactly the census's filled lines of
that size, in all three groups. For the two small groups the solver was also asked about every graph that lacks an eigenvalue: it said
none for each. The lemma on PGL(2,7) (`coset-test-control-PGL2_7.out`): on the cosets of subgroups of 16, 12, 2 and 3 elements all
{c7['filled']} filled graphs have the roots, as they must, and of the {cr.group(2)} graphs that have both eigenvalues and are not filled the test rules out {cr.group(1)}.

## The Suzuki group

Sz(8) is built from Suzuki's 4 by 4 matrices over the field of 8 elements, typed from memory, as permutations of the 65 points of his
ovoid; what makes it the right group was checked, not trusted: 29,120 elements; any two points go to any two; 455 elements of order 2,
3640 of order 4, 5824 of order 5, 12480 of order 7 and 6720 of order 13. That the Suzuki groups are the groups to look at is from the
Wikipedia article "Suzuki groups" (read and kept on 17 December 2026): "These simple groups are the only finite non-abelian ones with
orders not divisible by 3." Its outer symmetries are the field's ("The outer automorphism group is cyclic of order 2 n +1, given by
automorphisms of the field of order q", the same article), and `sets.py` uses them.

**{N} connected Cayley graphs**: {szc.group(1)} sets of three involutions and {szc.group(2)} of an involution and an element with its inverse up to
conjugation; {sz.group(1)} and {sz.group(2)} up to all symmetries; {sz.group(3)} and {sz.group(4)} of those generate the group. The other {int(sz.group(1)) - int(sz.group(3)) + int(sz.group(2)) - int(sz.group(4))} do not, and for them
the checker's sentence is right: "The 18 classes of sets that do not generate give graphs in pieces; each piece is a Cayley graph of a
proper subgroup, which is solvable with 7 dividing its order at most once (the ATLAS list), so the section on solvable groups, or the
count of 14, rules it out."

The sheet `expectations-sz8.md` was sealed before any test of them (SHA-256 {h1}, posted on the shared board), with its scorer and
controls. The run ({t4[0]} to {t4[1]} UTC): the ranks of A + I and of A^2 + 2A - I on the coset graphs of five subgroups, modulo
2147483647 and, for all but one, also modulo 2147483629. The scorer's lines, as posted:

```
{sc1}
```

What they mean. A full rank proves that an eigenvalue is missing; a rank that is short modulo two primes is no proof that it is
there, and no verdict here leans on a short rank. With "has" in that sense: of the {N} graphs, {len(m1)} have -1 and {len(roots)} have the roots on the
2240 cosets of a subgroup of order 13; none has both.
The lemma alone rules out every graph: {N - len(roots)} lack the roots on the cosets of the subgroup of order 13; the other {len(roots)} have them
there (the defect of A^2 + 2A - I is {defect[0]} for each) and lack them on the 455 cosets of a Sylow 2-subgroup, on the 560 of the normaliser of the
subgroup of order 13 and on the 1456 of the normaliser of a subgroup of order 5, all three. These are the {len(roots)}:

| graph | kind | orders (of the products two by two; or of x and of ax) |
|---|---|---|
{rootrows}
By the ATLAS of Finite Group Representations (its page for Sz(8), kept) the maximal subgroups of Sz(8) are 2^(3+3):7, 13:4, 5:4 and
D14; so every subgroup whose order 7 does not divide lies in a conjugate of one of the three used, and no other subgroup could give a
sharper test.

Three lines did not hold: S3 (I had thought it likelier than not that some graph would have both eigenvalues, from three groups of
another make), S8 (at 0.40) and S5 (at 0.10: that some graph can be filled). S4 held: on every graph the cosets of a subgroup of order 7
give the same verdicts as those of order 13, as they must if every irreducible representation of Sz(8) has a vector fixed by each. I had
worked that out from character values that I remembered; the checker has since shown it without them: "The vectors that count each
class in each coset have rank 11 of 11 for a subgroup of order 13 and for one of order 7. So every irreducible representation has a
vector fixed by each."
The search for fillings was not needed. Before the seal the solver alone had not found the known filling of a graph of {f(ts.group(1))} points
in {ts.group(2)} seconds; had some graph passed every test, I should probably have left it undecided.

## Solvable groups whose order 7 divides once

Let G be solvable, with 7 dividing |G| and 49 not. By Hall's theorem ("if G is a finite solvable group and π is any set of primes, then
G has a Hall π -subgroup, and any two Hall π -subgroups are conjugate. Moreover, any subgroup whose order is a product of primes in π
is contained in some Hall π -subgroup": the Wikipedia article "Hall subgroup", citing Hall 1928) G has a subgroup K of order |G|/7. It has
7 cosets and 7 does not divide its order, so by the lemma a filled Cay(G, S) gives a 7 by 7 matrix M with the roots. G moves the 7
cosets as a solvable group that takes any coset to any other, and "As shown by Galois the solvable transitive groups of prime degree p
are the subgroups of the affine group AGL1 (p) containing the translation subgroup, one for each divisor of p−1." (G. A. Jones and S.
Sezer, "Permutation groups of prime power degree and p-complements", arXiv 2402.13672). So each element of S moves the cosets as a
map y -> ay + b modulo 7, the identity among them. `hall7.py` goes through every such choice: {a7.group(1)} for three involutions (each the identity
or y -> -y + b) and {b7.group(1)} for an involution and an element with its inverse; det(M^2 + 2M - I), worked out in exact fractions, is 0 for none.
(S need not generate G: the lemma does not ask it, and the choices gone through are all triples of such maps, whatever they
generate.) The sheet `expectations-hall7.md` was sealed before the run (SHA-256 {h2}); the scorer's lines:

```
{sc2}
```

"Solvable" cannot be dropped, as the checker showed: PSL(2,7) × C2, which has a subgroup of 48 elements with 7 cosets, has a filled Cayley
graph of 336 points; there the group moves the 7 cosets in ways that no solvable group can.

Nor can the 49 be dropped: the statement is not true of all solvable groups. The page's plain reader saw it first (outside what it
was asked): "The network of 259,308 points must come from a solvable group, because its size leaves room for nothing else. It is a filled
network with a multiple of 49, exactly the case (H) leaves open." At its next look it asked, rightly, that this should stand on a check
of the group and not on a reader's remark. `derived-series.py` works the series of derived subgroups out of a network's own file, by
the definition (the smallest normal subgroup that holds the commutators of a set of generators, found as a division of the points).
By its print-out the groups of three filled networks of the census write-up are solvable, and each has a multiple of 49 points:

| points | the derived series, by the number of elements | |
|---|---|---|
| {f(2352)} | {ds[2352][0]} | solvable |
| {f(57624)} | {ds[57624][0]} | solvable |
| {f(259308)} | {ds[259308][0]} | solvable |
| 336 (a filled graph of PGL(2,7)) | {ds[336][0]} | not solvable: it stalls |
| {f(2184)} (one of PGL(2,13)) | {ds[2184][0]} | not solvable |
| {f(5040)} (the making with reflections) | {ds[5040][0]} | not solvable |
| {f(26208)} | {ds[26208][0]} | not solvable |

The last line is the series that an earlier program of mine gave for that group and that the checker confirmed at its fifth look ("26208,
13104, 4368, 1092 and a trivial centre, as you have them"); the lines for PGL(2,7) and PGL(2,13) are what those groups must give. So filled Cayley graphs come from solvable groups too, the smallest that I know on 2,352
points (by `../beyond/match-2352.out` it is line {M2352L} of the census, one of the {M2352N} lines of 2,352 points for which a filling is kept;
I had written "two of its lines" here, which is the number of such graphs that the search of `../beyond/` made, and the checker caught it at its ninth look), and for solvable
groups the statement is sharp: one 7, none; two, some.

For three involutions the check agrees with a reckoning by hand: such a matrix has the eigenvalues t + |z| and t - |z|, with t the number
of steps that move no coset and z a sum of 3 - t seventh roots of unity, and for t = 0 the number -1 - root 2 would need |z|^2 = 3 + 2 root 2,
which is not in the field of the seventh roots of unity; for t = 1 or 2 it would need |z| = t + 1 + root 2, more than the 3 - t that
|z| can reach.

**A sharper form, the checker's.** At its seventh look the checker worked out by hand, and I have gone through it and find it right
(nobody else has read it): let 7 divide |G| once and let N be the largest normal subgroup of G whose order 7 does not divide. "Then G/N
either is a group of maps y → ay + b modulo 7, and no Cayley graph of G with three neighbours can be filled; or it has a non-abelian
simple normal subgroup whose order 7 divides." The reason, in my words: a smallest normal subgroup M of G/N has an order "that 7
divides, and only once, so it is one simple group and not several copies of one" (the checker's clause, which I had lost); if it has 7 elements, the elements that commute with it are M times a normal subgroup of order prime to 7,
which must be trivial, so G/N moves M as maps y → ay + b and the cosets of a subgroup of index 7 in the same way, and the 848 choices
apply. So "solvable" can be weakened to: G/N has no non-abelian simple normal subgroup. "The census agrees where this says more than
the solvable statement: no filled graph at 420, 1260, 2100, 3780, 4620 (6,001 graphs)." If moreover 3 does not divide |G|, the simple
subgroup is a Suzuki group whose order 7 divides: Sz(8), Sz(512) and so on.

## Solvable groups whose order 7 divides exactly twice

The three filled networks from solvable groups all have a 3 in their number of points. For the smallest, where 7 divides the order
twice, the 3 is forced, and so is the second 2. The argument (mine, of the evening; read by nobody; it is the head of `hall49.py`): let G
be solvable with 49 dividing |G| and 343 not, and N its largest normal subgroup whose order 7 does not divide. G/N has no normal
subgroup of order prime to 7 but 1, so its largest nilpotent normal subgroup P is a 7-group that holds everything commuting with it;
if P had 7 elements, G/N modulo P would lie in the 6 automorphisms of P and 49 could not divide the order; so P has 49 elements, the
ring Z_49 or the plane F_7^2, and G/N is P with a group H of automorphisms of P whose order 7 does not divide (Schur and Zassenhaus).
The subgroup K over H has 49 cosets and 7 does not divide |K|; by the lemma a filled Cayley graph of G gives a 49 by 49 matrix with the
roots; and the three steps move the 49 cosets as maps v -> L v + t of P that together move any point to any other, with linear parts L
that generate a group of order prime to 7. That they move any point to any other is used, and it holds, in the checker's words, "if S
generates G; if it does not, the same holds in the subgroup it generates, whose order 7 divides twice (then 588 divides it), once (no
filling, by the section before) or not at all (no filling, by the count of 14)". The list is finite: {f(h49n[('ring', 'I')] + h49n[('ring', 'II')])} cases on the ring and {f(h49n[('plane', 'I')] + h49n[('plane', 'II')])} on the plane (there the first map is
brought to one of three standard forms, "the other two taken without order, and only triples whose linear parts generate a group of
order prime to 7; the three forms are enough because the maps of order 2 or 1 fall into three classes of 1, 49 and 392": the checker's
words for my count, which it made again). The sheet `expectations-hall49.md` was sealed before any rank on 49 points (SHA-256 {h3});
the run ({t49[0]} to {t49[1]} UTC; before it the same making on 7 points gave the {c7n} cases of `hall7.py`, none short); the scorer's lines:

```
{sc3}
```

What they mean. No case on the ring has the roots. On the plane {f(hm.group(4))} cases are short modulo both primes and move any point to any
other, and in every one the linear parts generate a group of {h49o[0]} or {h49o[1]} elements. (In all {AS49} cases are short modulo both primes; the other {AS49N} do not move any point to any other, as the
cosets must be moved when S generates the group; their linear parts generate groups of other orders: `hall49-all-short.py`. The checker's count is the same.) So P is the plane, G/N has 49 x {h49o[0]} or 49 x {h49o[1]} elements, and
that number divides |G|. **If the argument is right: a filled Cayley graph with three neighbours of a solvable group whose order 343 does
not divide has a multiple of 588 = 4 x 3 x 49 points; for such groups 84 is a law.** The known network of 2,352 points fits
(`hall49-known.py`, from its file): its Sylow 7-subgroup is normal, with 49 elements; {h49k.group(1)} elements commute with it, so N has {h49k.group(2)}
elements, G/N has {h49k.group(3)}, and the linear parts make a group of {h49k.group(4)}. By my ranks alone the {f(hm.group(4))} cases would be
candidates and no more; the checker showed more: "The 4,788 cases are singular modulo eight primes whose product passes Hadamard's bound
16⁴⁹. So they are singular in whole numbers, not only candidates." The statement needs only the full ranks of the others, and "The finite
list itself was made twice, by programs of different make, with the same counts." The other two filled networks from solvable groups,
of 57,624 and 259,308 points, have 7 four times in their number of points and are outside this section.

## The second 2

84 is 14 x 6. The count of the layers forces 14, and what is not forced is the 3 and one more 2. For the 2 the checker's sentence
does it, given the section before: "A filled graph on 14 × an odd number of points comes from a group of twice an odd number of
elements; such a group is solvable (a subgroup of index 2 of odd order; Feit and Thompson, on trust), so by the statement on solvable
groups 49 divides its order." (Both halves of the bracket stood on memory, the checker's and mine. The subgroup, written out: there is an
element t of order 2 (pair every element with its inverse: the identity is alone, and the number of elements is even, so another one is its
own inverse); it moves every element when the group is multiplied by it from the left, so it exchanges the elements in |G|/2 pairs, an odd number
of exchanges, and is an odd permutation of them; the elements that act as even permutations are then half the group, a subgroup of index 2
and of odd order. The theorem, from the encyclopedia's article, saved: it "states that every finite group of odd order is solvable"; and a
group with a solvable subgroup of index 2 is solvable.) So a filled Cayley graph with three neighbours has a multiple of 28 points or a multiple of 49; and by
the section before, if it has a multiple of 49 and not of 343, the group being solvable, it has a multiple of 588 after all: so a
filled graph on 14 times an odd number of points has a multiple of 343 points.

## That the network comes from a group cannot be dropped

Everything above is about Cayley graphs, and the question of 84 is a question about them. A filled network with three lines at each
point has a multiple of 14 points whatever it comes from, and on 14 points there are filled ones. `fourteen.py` checks one that I drew by
hand (2 centres in the middle layer, 3 in the bottom layer, 3 in the top layer, 6 points with no centre over them), from the definition;
then it goes through all {F14W} ways of joining 14 points as the count demands: sorted by the numbers of closed walks from their points
they are at least {F14} different networks, each in one piece, and in none of them are those numbers the same from every point. A Cayley
graph looks the same from every point; so none of them is one. I put the question to the checker at its ninth look without my answer:
"There are 27 different filled networks of 14 points, all in one piece", counted up to renaming by a program of its own, and in each the
points fall into at least three kinds under the symmetries (`../reader/check-B-printouts/ninth-look.run-1.printout.txt`, packed in the
public copy). It named a
second example, the one that the whole census write-up stands on: the Coxeter graph, with 28 points, can be filled and looks the same
from every point, and it is no Cayley graph: it has 336 symmetries, and "A group of 28 has one subgroup of 7 and would lie among the 42
symmetries that keep such a subgroup; 28 does not divide 42". Neither 14 nor 28 is a multiple of 84.

## What this does not show

- That 84 is a law. Solvable groups with 343 dividing their order are not touched (above 5000 elements; below, the census has no filled graph on
  a number of points that is not a multiple of 84), nor groups with a Suzuki group among their composition factors other than Sz(8) itself,
  such as its double covers and its products with groups whose order 7 does not divide. (An example that stood here, Sz(32) times a
  group that brings the 7, was wrong where a solvable group brings the 7 once: the checker showed that the 848 choices settle it.)
- What rests on trust: the classification of the finite simple groups (for the Suzuki groups), the ATLAS's list of maximal subgroups
  (for "no sharper test" and for the graphs in pieces), Hall's and Galois's theorems as quoted, the theorem of Feit and Thompson, that
  in a solvable group the largest nilpotent normal subgroup holds everything that commutes with it, the theorem of Schur and
  Zassenhaus, and that the census is complete. Those last two theorems stood here "from memory, the checker's and mine", which is one
  memory twice. On 18 December I held them against the encyclopedia's articles, saved like the other sources: "If G is a finite solvable
  group, then the Fitting subgroup contains its own centralizer.", where the Fitting subgroup "is the unique largest normal nilpotent
  subgroup of G"; and "any normal Hall subgroup N of a finite group G has a complement in G". The argument uses them as they stand
  there (P is that subgroup of G/N; it has all the 7s of the order, so it is a normal Hall subgroup). An encyclopedia is taken on trust
  like the rest, but it knows nothing of this argument.
- Anything about fillings of more or fewer layers, or about networks with another number of lines.
- The checker's count of the classes of Sz(8) is the same as mine, by another program; but, in its words, an error in a listing of the
  group would pass through all the tests that read it. Two listings, its and mine, agree in every count that was compared.
- The list of {N} sets rests on my program's canonical form (tried in the program: every set, conjugated by elements taken at random,
  comes back to the same form); the group rests on its order, its 2-transitivity and its elements' orders.

## Files

`groups.py`, `sets.py` (print-outs `sets-NAME.out`, lists `sets-NAME.json`), `graphs.py` (`adj-NAME*.txt`), `ranks.c`, `run-ranks.sh`,
`run-stage4.sh`, `verdicts.py`, `fill.py` (`fill-NAME.out`, `fill-NAME.tsv`, the fillings in `found-NAME/`), `iso.py`,
`fill-quot.py` and `quot-control-PGL2_7.out`, `coset-test-control.py` and its print-out, `try-solver.py` and `try-solver-26208.out`,
`colour-big.c`; the sheets `expectations-sz8.md` and `expectations-hall7.md` with their `.sha256`, their scorers `score-sz8.py` and
`score-hall7.py`, the ruler `make-ruler-sz8.py` and `ruler-sz8.out`; the ranks `ranks-Sz8-*.out`; `hall7.py` and `hall7.out`;
`lemma-on-filled.py` and its two print-outs; `derived-series.py` and its print-out; `fourteen.py` and `fourteen.out`; `hall49-all-short.py` and its print-out; `hall49.py` with its cases, ranks,
tally and times, `hall49-known.py` and its print-out, the sheet `expectations-hall49.md`, its scorer `score-hall49.py` and `ruler-hall49.out`; `hold-checker.py` and its print-out;
`write-big.py`, `fill-big.py`, `run-big.sh`, `collect-big.py` (written for a search that was not needed, and never run on a graph of
Sz(8)); `searches.md`; this file's maker `make-readme-sz8.py` and the patches that brought it to this form.

Not in the public copy of this folder, because the programs make them again: the graphs written for `ranks.c` (`adj-*.txt`, by
`graphs.py`; `hall49-ring.txt`, `hall49-plane.txt` and `hall49-control7.txt`, by `hall49.py`), the compiled programs, and the parts in
which the ranks were run side by side. The filling of the network of 259,308 points, on which `lemma-on-filled.py` and
`derived-series.py` were run, is not in the public copy either (the census write-up keeps that network's map onto the Coxeter graph,
from which the filling is copied up); the other kept fillings named in the print-outs are one folder up, in `../beyond/` and `../covers2/`, most of them packed.
"""
open(D + 'README.md', 'w', encoding='utf-8').write(txt); print('README.md written: %d words; quotations held against their saved texts: %d' % (len(txt.split()), len(Q)))
