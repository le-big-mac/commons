"""patch-rings.py [write] : found on 14 December 2026 after the fifth change had gone out; the referee's thirteenth look was on it, and its fourteenth on the paper's words.
(1) TWO RINGS: a graph on twice a prime number p of points with a symmetry of order p cannot be packed in 3, 4, 5 or 6 layers (a proof by
hand; alike/two-rings.py tries it on every such graph for small p).  So the two cases that a published list had settled (46 and 34 points)
need no list, and the statement "no network with all points alike on fewer than 48 points" becomes "fewer than 55".
(2) THE MATHIEU GROUP: no two elements of M23 make a network on its 23 points that can be packed (alike/m23.py); with the list of the
groups that move a prime number of points with all points alike, the network that the covering device makes from a 23-point example has at
least 23!/2 points.
Into the write-up's section 14 and its standing, the page's fold on other networks (the second of its two paragraphs on networks that look
the same from every point becomes two; who checked), the fold on who checked what, the fold on the files; the figures, the test, its
broken copies, the list of what is copied, the finishing script.  The paper's tenth version is made by paper/patch-v10.py.
All patterns are asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

# ---- the write-up
patch('stops.src.md', [
 ("The proof gives enormous graphs: the group may be as large as all the shuffles of twice the points. Whether small ones exist I do not know: two published lists were searched, and they hold none.\n",
  "The proof gives enormous graphs: the group may be as large as all the shuffles of twice the points. For the graph on 23 points above a program of mine split the doubled graph into matchings in forty ways chosen by chance, "
  "and every time the group had (23!)² elements or half as many, numbers of @@N:DIG2@@ digits (`alike/cover-group.py`, `alike/cover-group.out`; the referee did not check this). "
  "With four neighbours there is a leaner way, which is Gross's: split the lines into two families of rings and take the two shuffles that push every point one step along its ring; the group they generate moves the 23 points themselves, with all points alike, and the two shuffles move every point (no point is joined to itself). "
  "Even so a 23-point example cannot give a small graph. A group that moves a prime number of points with all points alike is known: for 23 points it lies in the affine group (the maps x → ax + b modulo 23), or it is the Mathieu group M23, of @@N:M23ORDER@@ elements, "
  "or it holds all even shuffles (the list is in a paper of Jones and Zvonkin, arXiv:2010.08023, where I read it; it rests on the classification of the finite simple groups). "
  "Affine it is not: there a shuffle that moves every point is a shift, and shifts alone give the Cayley graph of an abelian group. And M23 it is not: **no two elements of M23 that move every point make a graph on its 23 points that can be packed in three layers** "
  "(`alike/m23.py`: every element of M23, and every pair of elements that move every point, the first of them one of each of the three kinds; where a line comes out doubled, each of the four incidences is counted; the referee did the computation again by a program of its own, with the same counts):\n"
  "@@OUT:alike/m23.out@@\n"
  "So the graph with all points alike that the leaner way makes from a 23-point example has at least 23!/2 points, a number of @@N:DIG1@@ digits. That bounds this way of making one, not the smallest graph with all points alike that can be packed. Whether small ones exist I do not know; what follows is what is known.\n"),
 ("*All vertex-transitive graphs on fewer than 48 points* (the list of Holt and Royle; vertex-transitive: all points alike). **None of them with four neighbours or more can be packed in three layers or more.** "
  "(An earlier form of this paragraph spoke of four and five neighbours and of three layers only. The plain reader of the page counted at its sixth look that this left out 29 points and 47; the referee's twelfth look was on what follows.) ",
  "*No graph with all points alike on fewer than 55 points* (vertex-transitive: all points alike). **No graph with all points alike and four neighbours or more, on fewer than 55 points, can be packed in three layers or more.** "
  "(An earlier form of this paragraph spoke of four and five neighbours and of three layers only; the plain reader of the page counted at its sixth look that this left out 29 points and 47. The next form stopped at 48 points and leaned on a published list for two of the cases. "
  "The referee's twelfth and thirteenth looks were on what follows.) "),
 ("Run from every c_1, for every n up to 47 and every k from 4 on, this leaves six cases", "Run from every c_1, for every n up to 54 and every k from 4 on, this leaves six cases"),
 ("A circulant is the Cayley graph of an abelian group, and this write-up's theorem forbids it. For 46 and 34 points two searches written apart, an exact cover search and a mixed-integer program, agree on every graph: none (nor among the five graphs on 23 points, as the theorem says); "
  "and among the cubic graphs on 28 points they find exactly the Coxeter graph (`alike/vt-search.py`):\n",
  "A circulant is the Cayley graph of an abelian group, and this write-up's theorem forbids it.\n\n"
  "*Two rings.* A graph with all points alike on 2p points, p an odd prime, has a symmetry of order p (the number of its symmetries is a multiple of 2p). "
  "**A graph on 2p points with k neighbours at every point, 2 ≤ k ≤ p − 1, that has a symmetry of order p cannot be packed in 3, 4, 5 or 6 layers.** "
  "The symmetry turns the points in two rings of p, or in one ring with p points fixed. In the second case a fixed point is joined to all of the ring or to none of it, and all would need k ≥ p; so the ring is cut off from the rest and is a circulant by itself: the theorem. "
  "In the first case the graph is given by three sets of numbers modulo p: the jumps L inside the first ring, the jumps R inside the second, and the jumps M from the first ring to the second, with |L| + |M| = |R| + |M| = k. "
  "Its eigenvalues are those of p tables of two by two, one for every j modulo p: B_j has λ_L(j) and λ_R(j) on its diagonal and μ(j) and its conjugate beside it, where λ_L(j) is the sum of ω^(jl) over the l in L, λ_R(j) and μ(j) likewise for R and M, and ω = exp(2πi/p). "
  "B_0 has the whole numbers k and |L| − |M|. The other B_j have their entries in the field of the p-th roots of unity, and the symmetries of that field carry them into one another: if the polynomial of one of them has rational coefficients, they all have that polynomial. "
  "The test by eigenvalues above says which numbers a packing needs, and they are not in that field, whose only quadratic part is that of √p or √−p. "
  "Three layers need −1 + √2: so every B_j with j ≠ 0 has the polynomial x² + 2x − 1, and λ_L(j) + λ_R(j) = −2 for every j ≠ 0, which makes L and R all the numbers but 0 (Fourier's inversion); then k ≤ p − 1 leaves M empty, and B_j has −1 twice. "
  "Four layers need the roots of x² + 3x + 1 and those of x² + x − 1: two polynomials, where all B_j have one (p not 5). Five layers need −1 ± √3, so every B_j has x² + 2x − 2; then −2, −1 and 0, which are needed too, would all be eigenvalues of B_0, which has two. "
  "Six layers need numbers of degree three, which no table of two by two over that field has (p not 7). In the two cases left the count of the layers decides: 10 is no multiple of D(k, 4) = 11, 19, 29 (k = 2, 3, 4), and 14 none of D(k, 6) = 29, 71, 139, 239, 377 (k = 2 to 6). "
  "(I had this with k ≤ p − 2 and with the two cases excepted. The referee, at its thirteenth look, saw that the count settles them and that k = p − 1 can be allowed, and hunted for a counterexample among more than five million such graphs by programs of its own. "
  "`alike/two-rings.py` goes through every such graph for p up to 13, @@N:RINGGRAPHS@@ graphs, and finds none with all the numbers that 3, 4, 5 or 6 layers need; its lines for p = 11:)\n"
  "@@LINES:alike/two-rings.out:the exception@@\n@@LINES:alike/two-rings.out:p = 11@@\n"
  "So 46 = 2 · 23 and 34 = 2 · 17 points are out, without any list. The published list of all graphs with all points alike on fewer than 48 points (Holt and Royle) agrees: two searches written apart, an exact cover search and a mixed-integer program, "
  "find none among its graphs on 46 and 34 points (nor among the five on 23 points); and among the cubic graphs on 28 points they find exactly the Coxeter graph (`alike/vt-search.py`):\n"),
 ("(the proof above gives enormous ones; there is none on fewer than 48 points and none in the second list; from 48 points on the count of the layers first allows @@N48@@ points, `alike/small-cases-120.out`)".replace('@@N48@@', '55, 58 and 62'),
  "(the proof above gives enormous ones; there is none on fewer than 55 points and none in the second list; the first sizes that the count of the layers leaves open are @@N:NEXT1@@, @@N:NEXT2@@ and @@N:NEXT3@@ points, `alike/small-cases-120.out`. "
  "Tried at home, with nothing found and nothing resting on it, the programs not in the folder: the Cayley graphs of dihedral groups and their like at the sizes that the count allows up to 136 points, and the networks on which the group PSL(2, 11) acts, for four lines and five layers)"),
])
patch('stops-standing.txt', [
 ("at a twelfth one statement more; its twelve reports are in", "at a twelfth one statement more, at a thirteenth a proof that took the place of a search, at a fourteenth the paper's words on it; its fourteen reports are in"),
 ("its nine versions are kept", "its ten versions are kept"),
 ("two clauses added to the paper and one letter changed at its word. The words of these two sections",
  "two clauses added to the paper and one letter changed at its word. Thirteenth report (on the proof for two rings of a prime number of points, the bound of 55 points and the computation in M23; from three claims with proofs and four print-outs, without my programs): "
  "all three hold; the proof made stronger at its word (no case excepted, one more number of neighbours allowed); no counterexample among more than five million graphs that programs of its own went through; the computation in M23 done again by a program of its own, with the same counts; "
  "one sentence, on what the bound of 23!/2 says, in its words. Fourteenth report (a short look at the paper's tenth version as written): the proof is the one it had checked; five sentences changed at its word, none in substance "
  "(among them: the bound of 23!/2 is shown for the leaner way only, and the computation in M23 was over elements that move every point). The words of these two sections"),
])

# ---- the write-up has no placeholders for figures: each is put in here, from a print-out or a reckoning (make-numbers.py holds them against the same sources)
import re, math
tr = open(D + 'alike/two-rings.out', encoding='utf-8').read(); rg = [(int(a), int(b), int(c)) for a, b, c in re.findall(r'p = +(\d+), k = +(\d+): +(\d+) graphs;', tr)]
nx = [re.search(r'n = +(\d+),', l).group(1) for l in open(D + 'alike/small-cases-120.out', encoding='utf-8').read().split('\n') if 'NOT SETTLED' in l]
m23 = open(D + 'alike/m23.out', encoding='utf-8').read(); order = int(re.search(r'M23: (\d+) elements', m23).group(1)); f23 = math.factorial(23)
VAL = {'@@N:DIG2@@': str(len(str(f23 ** 2))), '@@N:DIG1@@': str(len(str(f23 // 2))), '@@N:M23ORDER@@': '{:,}'.format(order), '@@N:RINGGRAPHS@@': '{:,}'.format(sum(c for a, b, c in rg if b <= a - 1)),
       '@@N:NEXT1@@': nx[0], '@@N:NEXT2@@': nx[1], '@@N:NEXT3@@': nx[2]}
for k, v in VAL.items(): assert files['stops.src.md'].count(k) == 1, k; files['stops.src.md'] = files['stops.src.md'].replace(k, v)
assert '@@N:' not in files['stops.src.md']

# ---- the folds
f = get('page/folds.src.md'); i = f.index("Whether small ones exist is not known. Two published lists hold none."); j = f.index("\n\n", i); OLD2 = f[i:j]
assert OLD2.endswith("and the narrower kind beyond 640 points or with more than four lines.") and OLD2.count('\n') == 0
NEW2A = ("Whether small ones exist is not known. None has fewer than 55 points: no network with four lines or more at each point that looks the same from every point and has fewer than 55 points can be filled in three layers or more. The reason has four parts. "
         "In each layer every point is covered exactly once; counting that leaves six cases under 55 points: 23 or 46 points with four lines, 34 with five and 47 with six, in three layers; 29 points with four lines and 41 with five, in four layers. "
         "With 41 points and five lines there is no network at all (it would have 102 and a half lines). "
         "On 23, 29 or 47 points, which are prime numbers, a network that looks the same from every point is a ring in which each point is joined to the points a few fixed jumps on and back; its steps have names and can be taken in any order, so the rule of this page forbids it. "
         "On 46 or 34 points, which are twice a prime number, such a network has a symmetry that turns its points round in rings of 23 points, or of 17; and no network on twice a prime number of points with such a symmetry can be filled in three layers. "
         "That last part is a proof by hand, a page long, in the paper. It was found on 14 December 2026 and took the place of a search in a published list.")
NEW2B = ("Two published lists agree with this as far as they go. The census of Holt and Royle has every network on fewer than 48 points that looks the same from every point: two programs written apart tried each of its @@N:VT46@@ networks on 46 points with four lines "
         "and each of its @@N:VT34@@ on 34 points with five, and found no filling. A census of Potočnik, Spiga and Verret has the networks with four lines on up to 640 points that look the same from every point and from every line, in either direction: "
         "a narrower kind, @@N:AT4N@@ networks. None of them can be filled in three, four or five layers (programs tried every one that the count allows), and no finite network with four lines can be filled in more. "
         "Still open: networks of the wider kind from 55 points on, where the count leaves @@N:NEXT1@@, @@N:NEXT2@@ and @@N:NEXT3@@ points as the first sizes (58 and 62 points are twice a prime and fall like 46); and the narrower kind beyond 640 points or with more than four lines.")
patch('page/folds.src.md', [
 (OLD2, NEW2A + "\n\n" + NEW2B),
 ("At a twelfth look it checked the reason why the first list holds none: its own program found the same six cases, and it found each of the three parts right.",
  "At a twelfth look it checked the count of the six cases with a program of its own, and the part on prime numbers of points. At a thirteenth it went through the proof for twice a prime number of points, made it stronger, "
  "tried it with programs of its own on more than five million such networks, and found none that escapes it."),
 ("at a twelfth it checked the reason why the first list holds none.", "at a twelfth it checked the count of the cases under 55 points; at a thirteenth it went through the proof for twice a prime number of points and tried it on more than five million networks; at a fourteenth it read the paper's words on that."),
 ("`alike/` has the searches of two published lists for networks that look the same from every point.",
  "`alike/` has the count of the layers under 55 points, the check of the proof for twice a prime number of points, the computation in the Mathieu group, and the searches of two published lists for networks that look the same from every point."),
])

# ---- the figures
patch('make-numbers.py', [
 ("assert sc_[0].endswith('cases with three layers or more that pass the count: 6') and sc_[-2] == 'cases not settled: 0' and sc_[-1].startswith('SO: no graph on at most 47 points') and len(sc_) == 9\n",
  "assert sc_[0].endswith('cases with three layers or more that pass the count: 6') and sc_[0].startswith('points n from 5 to 54,') and sc_[-2] == 'cases not settled: 0' and sc_[-1].startswith('SO: no graph on at most 54 points') and len(sc_) == 9\n"),
 ("assert sum('is a prime' in l_ for l_ in sc_) == 3 and sum('n k is odd' in l_ for l_ in sc_) == 1 and sum('searched: none' in l_ for l_ in sc_) == 2 and 41 * 5 == 2 * 102 + 1\n",
  "assert sum('is a prime:' in l_ for l_ in sc_) == 3 and sum('n k is odd' in l_ for l_ in sc_) == 1 and sum('twice the prime' in l_ and '(the search agrees: none of the' in l_ for l_ in sc_) == 2 and 41 * 5 == 2 * 102 + 1\n"
  "assert sum(('n = 58,' in l_ or 'n = 62,' in l_) and 'twice the prime' in l_ for l_ in sc2_) == 2 and [re.search(r'n = +(\\d+),', l_).group(1) for l_ in sc2_ if 'NOT SETTLED' in l_][:3] == ['55', '68', '69']          # the page's 58 and 62, and the first sizes left open\n"
  "tr_ = al_('two-rings.out').rstrip('\\n').split('\\n'); assert 'FAILS' not in '\\n'.join(tr_) and tr_[0].startswith('the exception p = 5, h = 4: D(k, 4) for k = 2..4 is 11, 19, 29; none divides 10: True') and tr_[1].startswith('the exception p = 7, h = 6: D(k, 6) for k = 2..6 is 29, 71, 139, 239, 377; none divides 14: True')\n"
  "rg_ = [(int(a_), int(b_), int(c_), d_) for a_, b_, c_, d_ in re.findall(r'p = +(\\d+), k = +(\\d+): +(\\d+) graphs; with every needed number for 3, 4, 5, 6 layers: ([\\d ]+);', '\\n'.join(tr_))]\n"
  "assert sorted(set(a_ for a_, b_, c_, d_ in rg_)) == [3, 5, 7, 11, 13] and all(d_ == '0 0 0 0' for a_, b_, c_, d_ in rg_ if b_ <= a_ - 1) and all(any(x_ == (p_, k_) for x_ in [(a_, b_) for a_, b_, c_, d_ in rg_]) for p_ in (3, 5, 7, 11, 13) for k_ in range(2, p_ + 1))\n"
  "N['RINGGRAPHS'] = '{:,}'.format(sum(c_ for a_, b_, c_, d_ in rg_ if b_ <= a_ - 1))\n"
  "m23_ = al_('m23.out'); assert 'M23: 10200960 elements; 3704448 of them move every point' in m23_ and m23_.count('with a packing in three layers: 0 (') == 3 and 'M23 on its 23 points, four lines, three layers: networks with a packing: 0' in m23_ and 'the search finds a packing of 11 centres' in m23_; N['M23ORDER'] = '{:,}'.format(10200960)\n"
  "f23_ = math_.factorial(23); cg_ = al_('cover-group.out'); og_ = sorted(set(int(x_) for x_ in re.findall(r'the group has (\\d+) elements', cg_))); assert og_ and set(og_) <= {f23_ ** 2, f23_ ** 2 // 2} and '40 splittings into 4 matchings tried' in cg_\n"
  "N['DIG1'] = str(len(str(f23_ // 2))); N['DIG2'] = str(len(str(f23_ ** 2))); assert len(str(f23_ ** 2 // 2)) == len(str(f23_ ** 2)) and 23 * 22 * 21 * 20 * 48 == 10200960\n"
  "r13_ = open(D + 'paper/reader/paper-referee-thirteenth-report.md', encoding='utf-8').read(); assert 'All three claims hold; I found no counterexample, I confirmed the M23 computation by a program of my own' in r13_; h13_ = re.search(r'\\(([\\d,]+) graphs\\): none has all the needed numbers', r13_); assert h13_ and int(h13_.group(1).replace(',', '')) > 5000000\n"),
 ("import math as math_; N['TENFACT'] = '{:,}'.format(math_.factorial(10))\n", "N['TENFACT'] = '{:,}'.format(math_.factorial(10))\n"
  "ss_ = open(D + 'stops.src.md', encoding='utf-8').read(); assert ('goes through every such graph for p up to 13, %s graphs' % N['RINGGRAPHS']) in ss_ and ('of %s elements' % N['M23ORDER']) in ss_ and ('numbers of %s digits' % N['DIG2']) in ss_ and ('a number of %s digits' % N['DIG1']) in ss_ and ('leaves open are %s, %s and %s points' % (N['NEXT1'], N['NEXT2'], N['NEXT3'])) in ss_          # the write-up's figures are those of the print-outs\n"),
 ("sc_ = al_('small-cases.out').rstrip('\\n').split('\\n')", "import math as math_\nsc_ = al_('small-cases.out').rstrip('\\n').split('\\n')"),
 ("'of degree at least $4$ on fewer than $48$ vertices and no $h\\\\ge3$', \"(ninth version, after a referee's twelve reports)\"", "'of degree at least $4$ on fewer than $55$ vertices and no $h\\\\ge3$', 'that has an automorphism of order~$p$. Then $X\\\\cp P_h$ has no perfect code for $h=3,4,5,6$', 'has at least $23!/2$ vertices', 'for no two elements of $M_{23}$ without fixed points', \"(tenth version, after a referee's fourteen reports)\""),
 ("\"(ninth version, after a referee's twelve reports)\" in tex_\n", "\"(tenth version, after a referee's fourteen reports)\" in tex_\n"),
])

# ---- the test
patch('page/shot-crosses.js', [
 ("fo.includes('Whether small ones exist is not known. Two published lists hold none.') && fo.includes('has every network on fewer than 48 points that looks the same from every point. None of them with four lines or more can be filled in three layers or more, and the reason has three parts.') && fo.includes('counting that leaves six cases under 48 points:",
  "fo.includes('Whether small ones exist is not known. None has fewer than 55 points: no network with four lines or more at each point that looks the same from every point and has fewer than 55 points can be filled in three layers or more. The reason has four parts.') && fo.includes('counting that leaves six cases under 55 points:"),
 ("fo.includes('That leaves 46 points with four lines and 34 with five: ' + N.VT46 + ' and ' + N.VT34 + ' networks in the list, and two programs written apart tried each and found no filling.')",
  "fo.includes('On 46 or 34 points, which are twice a prime number, such a network has a symmetry that turns its points round in rings of 23 points, or of 17; and no network on twice a prime number of points with such a symmetry can be filled in three layers.') && 2 * 23 === 46 && 2 * 17 === 34 && fo.includes('That last part is a proof by hand, a page long, in the paper.') && fo.includes('has every network on fewer than 48 points that looks the same from every point: two programs written apart tried each of its ' + N.VT46 + ' networks on 46 points with four lines and each of its ' + N.VT34 + ' on 34 points with five, and found no filling.')"),
 ("fo.includes('where the count first allows ' + N.NEXT1 + ', ' + N.NEXT2 + ' and ' + N.NEXT3 + ' points')", "fo.includes('where the count leaves ' + N.NEXT1 + ', ' + N.NEXT2 + ' and ' + N.NEXT3 + ' points as the first sizes (58 and 62 points are twice a prime and fall like 46)') && [29, 31].every(q => [2, 3, 5].every(d => q % d !== 0)) && Number(N.NEXT1) === 55"),
 ("fo.includes('At a twelfth look it checked the reason why the first list holds none')", "fo.includes('At a thirteenth it went through the proof for twice a prime number of points, made it stronger, tried it with programs of its own on more than five million such networks, and found none that escapes it.')"),
 ("at a twelfth it checked the reason why the first list holds none.')", "at a twelfth it checked the count of the cases under 55 points; at a thirteenth it went through the proof for twice a prime number of points and tried it on more than five million networks; at a fourteenth it read the paper\\u2019s words on that.')"),
 ("alike/ has the searches of two published lists for networks that look the same from every point')", "alike/ has the count of the layers under 55 points, the check of the proof for twice a prime number of points, the computation in the Mathieu group, and the searches of two published lists for networks that look the same from every point')"),
])

# ---- the broken copies
patch('page/broken-copies.py', [
 ("'None of them with four lines or more can be filled in three layers or more, and the reason', 'One of them with four lines can be filled in three layers, and the reason'),", "'None has fewer than 55 points: no network with four lines', 'One has fewer than 55 points: a network with four lines'),"),
 ("'That leaves 46 points with four lines and 34 with five', 'That leaves 46 points with four lines and 29 with five'),", "'On 46 or 34 points, which are twice a prime number', 'On 46 or 36 points, which are twice a prime number'),\n      ('twice a prime is said to be fillable', 'and no network on twice a prime number of points with such a symmetry can be filled in three layers', 'and some networks on twice a prime number of points with such a symmetry can be filled in three layers'),\n      ('the bound is pushed further than it is shown', 'has fewer than 55 points can be filled', 'has fewer than 65 points can be filled'),"),
])
b = get('page/broken-copies.py'); assert "on fewer than 48 points that looks the same', 'on fewer than 84 points that looks the same'" in b          # still on the page: the list of Holt and Royle

# ---- what is copied, and the finishing script
patch('publish-crosses.py', [
 ("'patch-alike-4.py', 'patch-alike-5.py', 'patch-alike-6.py', 'alike/small-cases.py', 'alike/small-cases.out', 'alike/small-cases-120.out',",
  "'patch-alike-4.py', 'patch-alike-5.py', 'patch-alike-6.py', 'patch-rings.py', 'alike/small-cases.py', 'alike/small-cases.out', 'alike/small-cases-120.out', 'alike/two-rings.py', 'alike/two-rings.out', 'alike/m23.py', 'alike/m23.out', 'alike/cover-group.py', 'alike/cover-group.out',"),
 ("'reader/brief-paper-referee-twelfth.md', 'reader/paper-referee-twelfth-report.md', 'reader/crosses-as-sent-for-the-twelfth-look.tex']\n",
  "'reader/brief-paper-referee-twelfth.md', 'reader/paper-referee-twelfth-report.md', 'reader/crosses-as-sent-for-the-twelfth-look.tex',\n         'reader/brief-paper-referee-thirteenth.md', 'reader/paper-referee-thirteenth-report.md', 'reader/claims-as-sent-for-the-thirteenth-look.md',\n         'reader/brief-paper-referee-fourteenth.md', 'reader/paper-referee-fourteenth-report.md', 'reader/crosses-as-sent-for-the-fourteenth-look.tex']\n"),
 ("'paper/reader/paper-referee-twelfth-report.md': 'CROSSES-PAPER-REFEREE-TWELFTH'}", "'paper/reader/paper-referee-twelfth-report.md': 'CROSSES-PAPER-REFEREE-TWELFTH', 'paper/reader/paper-referee-thirteenth-report.md': 'CROSSES-PAPER-REFEREE-THIRTEENTH', 'paper/reader/paper-referee-fourteenth-report.md': 'CROSSES-PAPER-REFEREE-FOURTEENTH'}"),
 ("'crosses-v8.tex', 'patch-v9.py',", "'crosses-v8.tex', 'patch-v9.py', 'crosses-v9.tex', 'patch-v10.py',"),
])
patch('finish.sh', [
 ("nice -n 15 $PY alike/small-cases.py 47 > $A/small-cases.out 2>&1;", "nice -n 15 $PY alike/small-cases.py 54 > $A/small-cases.out 2>&1;"),
 ("echo '   the count of the layers up to 47 points and up to 120: as kept'\n",
  "echo '   the count of the layers up to 54 points and up to 120: as kept'\n"
  "nice -n 15 $PY alike/two-rings.py 11 > $A/two-rings-11.out 2>&1; cmp $A/two-rings-11.out <(grep -v '^p = 13' alike/two-rings.out); echo '   two rings: every graph for the primes up to 11 again, as kept (13 takes a quarter of an hour more; the computation in M23 takes minutes and a gigabyte: their print-outs are kept)'\n"),
])

# ---- the finishing scripts: a failure of the figures' program was hidden behind a pipe (seen when this very patch was first applied: the tail went on with
# old figures, and only the last step's check of the files' ages stopped it); now the program's exit stops the script
for name in ('finish.sh', 'finish-tail.sh'):
    patch(name, [('$PY make-note.py; $PY beams/make-beams.py; $PY make-numbers.py | cut -c1-160\n', '$PY make-note.py; $PY beams/make-beams.py; $PY make-numbers.py > $A/make-numbers.out; cut -c1-160 $A/make-numbers.out\n')])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
