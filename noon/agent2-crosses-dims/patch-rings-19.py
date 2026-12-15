"""patch-rings-19.py [write] : 98 POINTS, THE WORDS (after the referee's eighteenth look; the programs' part is patch-rings-18.py).
No graph on 98 points with nine neighbours and all points alike can be packed in three layers: by hand (two halves of 49 points; twins,
or an abelian group of order 49 with two orbits; the characters of that group), with a search beside it (alike/two-orbits-98.py).  So the
bound is 102 points, on the page, in the write-up and in their tests:
  page/folds.src.md   the head; the list's item on 98 points, with its reason, and 102 as the first size that is open; the narrower kind;
                      who checked (the eighteenth look); the fold on the checking; the fold on the files
  stops.src.md        a part "98 points, by hand" after the part on 55 points; what this does not show
  stops-standing.txt  the eighteenth report; eighteen reports
  make-numbers.py     T98A, T98B, T98SUM from the two print-outs, held against the referee's own counts; the first open sizes; the
                      write-up's and the paper's words as they now stand
  page/shot-crosses.js, page/broken-copies.py, finish.sh, publish-crosses.py   follow
The sentences on the referee's look are read from page/eighteenth-look-sentences.txt and eighteenth-look-writeup.txt (made by
make-eighteenth-sentences.py from its report); the proof's text for the write-up is taken from the claims file as the referee read it
(paper/reader/claims-as-sent-for-the-eighteenth-look.md), with the degree that it found missing put in.  All patterns are asserted
first; files are written at the end, and only with "write"."""
import sys, re, os
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
JS = lambda x: x.replace("'", '’')
ITEM18, WHO18 = [x for x in open(D + 'page/eighteenth-look-sentences.txt', encoding='utf-8').read().split('\n') if x.strip()]
WRITE18, STAND18 = [x for x in open(D + 'eighteenth-look-writeup.txt', encoding='utf-8').read().split('\n') if x.strip()]
assert ITEM18.startswith("The paper's referee went through the proof line by line") and WHO18.startswith('At an eighteenth it went through the proof for 98 points') and STAND18.startswith('Eighteenth report (')
assert '"' not in ITEM18 + WHO18
sc = open(D + 'alike/small-cases-120.out', encoding='utf-8').read().split('\n'); opn = [int(re.search(r'n = +(\d+),', l).group(1)) for l in sc if 'NOT SETTLED' in l]; assert opn[:3] == [102, 110, 110], opn
l98 = [l for l in sc if re.search(r'n = +98, k = 9, h = 3', l)]; assert len(l98) == 1 and 'twice the square of the prime 7' in l98[0] and 'two-orbits-98.py' in l98[0]
l101 = open(D + 'alike/small-cases-101.out', encoding='utf-8').read().rstrip('\n').split('\n'); assert l101[-2] == 'cases not settled: 0' and l101[-1] == 'SO: no graph on at most 101 points with all points alike and four neighbours or more has a perfect packing in three layers or more.'
C18 = open(D + 'paper/reader/claims-as-sent-for-the-eighteenth-look.md', encoding='utf-8').read(); i = C18.index('*Step 0.*'); j = C18.index('So one of the three numbers is always missing.') + len('So one of the three numbers is always missing.'); PROOF = C18[i:j]
assert PROOF.count('*Step') == 3 and '## ' not in PROOF

# ---- the page
ITEM98 = ("- 98 points (nine lines, three layers): twice 49. This size fell to a proof by hand, found on the evening of 14 December 2026. A network of 98 points that looks the same from every point has a family of moves onto itself, each of which puts every point back after 49 repeats at most, "
          "and which together split the points into two halves of 49: within a half they carry any point to any other, and none of them carries a point across. Either some move of the family, other than the one that leaves everything in place, leaves one half in place point for point. "
          "Then the lines between the halves fall into seven separate blocks, each joining 7 points of one half to 7 of the other in every way (or there are no lines between the halves at all, which the count forbids); that leaves two lines at a point inside its half, "
          "and the test asks for a number near −2.41 where such a network has none between −5 and −2. Or 49 of the moves go together like the shifts of a ring of 49 points, or of a board of 7 by 7 with its edges joined, each half being shifted over itself. "
          "Then the network is written down by three sets of shifts, and the proof shows that one of the three numbers that the test asks for is always missing. A program went through all @@N:T98SUM@@ ways of writing such a network down and found none with the three numbers either. " + ITEM18)
OLDOPEN = "- 98 points (nine lines, three layers) and 102 (five lines, three layers): not settled. They are the first sizes that are open."
NEWOPEN = "- 102 points (five lines, three layers): not settled. It is the first size that is open."
OLDHEAD = "None has fewer than 98 points: no network with four lines or more at each point that looks the same from every point and has fewer than 98 points can be filled in three layers or more."
NEWHEAD = "None has fewer than 102 points: no network with four lines or more at each point that looks the same from every point and has fewer than 102 points can be filled in three layers or more."
OLD17 = "At a seventeenth it read the paper's words on all this and had words added to five sentences and six letters changed."
OLD17C = "at a seventeenth it read the paper's words on that. The words of the fold"
NEW17C = "at a seventeenth it read the paper's words on that; at an eighteenth it went through the proof for 98 points and ran the search beside it by a program of its own. The words of the fold"
OLDFILES = "(`rings.py`; for 55 points `rings2.py`, with the tests of its two savings in `rings2-tests/` and a network of 55 points that can be filled, `hinge-55.py`), and the searches"
NEWFILES_ = "(`rings.py`; for 55 points `rings2.py`, with the tests of its two savings in `rings2-tests/` and a network of 55 points that can be filled, `hinge-55.py`), the search that stands beside the proof for 98 points (`two-orbits-98.py`), and the searches"
patch('page/folds.src.md', [(OLDOPEN, ITEM98 + "\n" + NEWOPEN), (OLDHEAD, NEWHEAD),
                            ("with more than four lines it stands where the wider kind stands: 98 points is the first size not settled.", "with more than four lines it stands where the wider kind stands: 102 points is the first size not settled."),
                            (OLD17, OLD17 + " " + WHO18), (OLD17C, NEW17C), (OLDFILES, NEWFILES_)])
g = files['page/folds.src.md']; assert 'fewer than 98 points' not in g and g.count('\n- ') >= 13

# ---- the write-up
PARA98 = ("\n*98 points, by hand* (found on the evening of 14 December; the referee's eighteenth look was on it). The count allows 98 points only with nine neighbours and three layers, and three layers need −1, −1 + √2 and −1 − √2 among the eigenvalues. "
          "Let X be a graph on 98 points with nine neighbours at every point and all points alike, G the group of its symmetries, and P a Sylow 7-subgroup of G (a group of symmetries whose order is the largest power of 7 that divides the order of G). "
          "*Two halves.* For a point α, the number of points that P carries α to is |P| divided by the number of symmetries in P that fix α, and that number is at most the 7-part of the number of symmetries in G that fix α; as G carries α to all 98 points, P carries it to at least 49. So P has two orbits Δ_1 and Δ_2 of 49 points. "
          "*Twins.* Suppose a symmetry in P other than the identity fixes every point of Δ_2, and let K be the group of all such. K is normal in P, so its orbits in Δ_1 are blocks of P, of 7 or of 49 points, and two points of one block have the same neighbours in Δ_2. "
          "Every point of Δ_1 has the same number t of neighbours in Δ_2, every point of Δ_2 has t neighbours in Δ_1 (count the edges), and these are whole blocks: t is 0 or 7. With t = 0 a part of X that hangs together has at most 49 points, and by the count of the layers its number of points is a multiple of 98. "
          "With t = 7 the neighbours in Δ_1 of a point of Δ_2 are exactly one block, so the edges between Δ_1 and Δ_2 are seven separate complete bipartite graphs with 7 points on each side, whose eigenvalues are 7, −7 and 0; the other edges are a graph with two neighbours at every point, of norm 2. "
          "By Weyl's inequalities every eigenvalue of X lies within 2 of one of 7, 0, −7: in [5, 9], [−2, 2] or [−9, −5]. And −1 − √2 does not. "
          "*Otherwise* P acts faithfully on Δ_1 and on Δ_2. A symmetry z of order 7 in the centre of P fixes no point (the points it fixes in Δ_i are a set that P preserves, and not all of Δ_i); P permutes the seven orbits of z in each Δ_i transitively, so as a group of order 7 on each side; "
          "the image of P in Z_7 × Z_7 maps onto both factors and so has an element with both entries not 0: let x in P lie above it. The group Q of z and x is abelian, and transitive and faithful on each Δ_i, hence regular on each: "
          "**an abelian group A = Q of order 49 acts on X with two orbits of 49 points and no fixed point.** Vertex-transitivity was used for the two halves only.\n\n"
          "*Two orbits of an abelian group of order 49.* Name the points (x, e), x in A, e = 0, 1, so that a in A carries (x, e) to (x + a, e). There are sets U_0 = −U_0 and U_1 = −U_1 in A without 0, and T in A, with (x,0) ~ (x+u,0) for u in U_0, (x,1) ~ (x+u,1) for u in U_1, (x,0) ~ (x+u,1) for u in T; |U_0| = |U_1| = a, |T| = t, a + t = 9. "
          "For a character χ of A and a subset S write Ŝ(χ) for the sum of χ(x) over x in S. The eigenvalues of X are those of the 49 Hermitian tables Θ_χ = [[Û_0(χ), conj T̂(χ)], [T̂(χ), Û_1(χ)]] (Û_0 and Û_1 are real); Θ_1 has the eigenvalues 9 and a − t. "
          "**−1, −1 + √2 and −1 − √2 are not all eigenvalues of X.** (The steps are those the referee read, word for word.)\n\n" + PROOF + "\n\n"
          "*The same by a program.* `alike/two-orbits-98.py` goes through every such graph without the proof: for each a every pair of symmetric sets U_0, U_1 for which some table has trace −2 (one pair of each two that differ by exchanging the orbits), for each such pair every T with 0 in it (a shift of the second orbit puts it there), then all 98 eigenvalues. "
          "For Z_49 and for Z_7 × Z_7:\n@@LINES:alike/two-orbits-98-49.out:pairs (U0, U1) from step 1@@\n@@LINES:alike/two-orbits-98-7x7.out:pairs (U0, U1) from step 1@@\n"
          "Only six inner neighbours occur, as Step 1 says, and no graph has the three numbers. " + WRITE18 + " "
          "**So no graph with all points alike and four neighbours or more, on fewer than 102 points, can be packed in three layers or more** (`alike/small-cases-101.out`):\n@@LAST:alike/small-cases-101.out@@\n"
          "The first sizes left open are 102 points (five neighbours, three layers) and 110 (four neighbours with five layers, six with four).\n")
patch('stops.src.md', [
 ("The first sizes left open are 98 points (nine neighbours, three layers) and 102 (five neighbours, three layers).\n", "That left 98 points (nine neighbours, three layers) and 102 (five neighbours, three layers) as the first sizes open.\n" + PARA98),
 ("there is none on fewer than 98 points and none in the second list; the first sizes left open are 98 and 102, `alike/small-cases-120.out`.", "there is none on fewer than 102 points and none in the second list; the first sizes left open are 102 and 110, `alike/small-cases-120.out`."),
])
s = get('stops-standing.txt'); i = s.index('Seventeenth report ('); j = s.index(' The words of these two sections', i); assert 'Eighteenth report' not in s
files['stops-standing.txt'] = s[:j] + ' ' + STAND18 + s[j:]
patch('stops-standing.txt', [("at a seventeenth the paper's words on that; its seventeen reports are in", "at a seventeenth the paper's words on that, at an eighteenth a proof by hand with a search beside it; its eighteen reports are in")])

# ---- the figures' program
patch('make-numbers.py', [
 ("[re.search(r'n = +(\\d+),', l_).group(1) for l_ in sc2_ if 'NOT SETTLED' in l_][:2] == ['98', '102']", "[re.search(r'n = +(\\d+),', l_).group(1) for l_ in sc2_ if 'NOT SETTLED' in l_][:3] == ['102', '110', '110'] and sum('n = 98,' in l_ and 'two-orbits-98.py' in l_ for l_ in sc2_) == 1"),
 ("('the first sizes left open are %s and %s,' % (N['NEXT1'], N['NEXT2'])) in ss_ and N['NEXT1'] == '98'", "('the first sizes left open are %s and %s,' % (N['NEXT1'], N['NEXT2'])) in ss_ and N['NEXT1'] == '102' and N['NEXT2'] == '110'"),
 ("for n_ in (55, 58, 79, 71, 68, 98): assert", "for n_ in (55, 58, 79, 71, 68, 98, 102): assert"),
 ("for n_ in (62, 82, 94, 89, 69, 87, 92, 102): assert", "for n_ in (62, 82, 94, 89, 69, 87, 92): assert"),
 ("tx_ = lambda x_: '$' + '{:,}'.format(int(x_)).replace(',', '{,}') + '$'\n",
  "t98_ = {}\n"
  "for g_ in ('49', '7x7'):\n"
  "    l98_ = al_('two-orbits-98-%s.out' % g_).rstrip('\\n').split('\\n'); m98_ = re.search(r'pairs \\(U0, U1\\) from step 1: (\\d+); graphs \\(with 0 in T\\) looked at: (\\d+); with a table of trace -2 and determinant -1: (\\d+); with -1 and -1 \\+- sqrt 2 among their eigenvalues: 0 ', l98_[-2]); assert m98_ and 'graphs that have the needed eigenvalues: 0; with a packing: 0; none: 0; not decided: 0' in l98_[-1], g_; t98_[g_] = m98_.groups()\n"
  "    assert sum(1 for x_ in l98_ if re.search(r'a = [0248] inner neighbours, \\d outer: \\d+ symmetric sets, 0 pairs', x_)) == 4          # only six inner neighbours occur\n"
  "N['T98A'] = cm_(t98_['49'][1]); N['T98B'] = cm_(t98_['7x7'][1]); N['T98SUM'] = cm_(int(t98_['49'][1]) + int(t98_['7x7'][1]))\n"
  "r18_ = open(D + 'paper/reader/paper-referee-eighteenth-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-EIGHTEENTH' in r18_ and 'Claims A, B and C hold and I could not break them' in r18_ and ('| Z_49 | 6 only | %s | %s | %s | 0 | 0 |' % tuple(cm_(x_) for x_ in t98_['49'])) in r18_ and ('| Z_7 × Z_7 | 6 only | %s | %s | %s | 0 | 0 |' % tuple(cm_(x_) for x_ in t98_['7x7'])) in r18_          # the referee's own counts are those of the print-outs\n"
  "assert ('the same %s and %s ways of writing such a network down' % (N['T98A'], N['T98B'])) in fs_ and abs(-1 - 2 ** 0.5 + 2.41) < 0.005 and -5 < -1 - 2 ** 0.5 < -2          # the page's \"near -2.41\" and \"none between -5 and -2\"\n"
  "s101_ = al_('small-cases-101.out').rstrip('\\n').split('\\n'); assert s101_[-2] == 'cases not settled: 0' and s101_[-1] == 'SO: no graph on at most 101 points with all points alike and four neighbours or more has a perfect packing in three layers or more.'\n"
  "tx_ = lambda x_: '$' + '{:,}'.format(int(x_)).replace(',', '{,}') + '$'\n"),
 ("'\\\\emph{for no vertex-transitive graph $X$ of degree at least $4$ on fewer than $98$ vertices does $X\\\\cp P_h$ have a perfect code, for any $h\\\\ge3$.} The smallest sizes not decided are $98$ (degree $9$, three layers) and $102$ (degree $5$, three layers).',",
  "'\\\\emph{for no vertex-transitive graph $X$ of degree at least $4$ on fewer than $102$ vertices does $X\\\\cp P_h$ have a perfect code, for any $h\\\\ge3$.} The smallest sizes not decided are $102$ (degree $5$, three layers) and $110$ (degree $4$ with five layers, degree $6$ with four).', 'Lastly $98=2\\\\cdot7^2$ vertices, where only degree $9$ with three layers is left.', 'with the same counts ($%s$ and $%s$ graphs); none has the three numbers.' % (N['T98A'].replace(',', '{,}'), N['T98B'].replace(',', '{,}')), 'At an eighteenth look the referee went through it by hand, line by line',"),
 ("'on fewer than $98$ vertices (Remark~\\\\ref{R14}(i): by argument below $55$; from $55$ on with computer searches for $55$, $68$, $69$, $87$ and $92$ vertices)'", "'on fewer than $102$ vertices (Remark~\\\\ref{R14}(i): by argument below $55$ and on $98$ vertices; with computer searches for $55$, $68$, $69$, $87$ and $92$ vertices)'"),
])
h = get('make-numbers.py'); old = "(tenth version, after a referee's seventeen reports)"; assert h.count(old) == 3; files['make-numbers.py'] = h.replace(old, "(tenth version, after a referee's eighteen reports)")
h = files['make-numbers.py']; assert h.index("N['T98A'] = cm_(") < h.index("'with the same counts ($%s$ and $%s$ graphs)") and h.index("cm_ = lambda x_:") < h.index("N['T98A'] = cm_("), 'a check stands before the figures it uses'

# ---- the page's test and its broken copies
patch('page/shot-crosses.js', [
 ("fo.includes('Whether small ones exist is not known. " + OLDHEAD, "fo.includes('Whether small ones exist is not known. " + NEWHEAD),
 ("&& Number(N.NEXT1) === 98 && Number(N.NEXT2) === 102 && 55 === 5 * 11 && ",
  "&& Number(N.NEXT1) === 102 && Number(N.NEXT2) === 110 && 55 === 5 * 11 && 98 === 2 * 49 && fo.includes('98 points (nine lines, three layers): twice 49. This size fell to a proof by hand, found on the evening of 14 December 2026.') "
  "&& fo.includes('and the test asks for a number near −2.41 where such a network has none between −5 and −2.') && fo.includes('Or 49 of the moves go together like the shifts of a ring of 49 points, or of a board of 7 by 7 with its edges joined') "
  "&& fo.includes('A program went through all ' + N.T98SUM + ' ways of writing such a network down and found none with the three numbers either. " + JS(ITEM18).replace(' the same ' + ITEM18.split(' the same ')[1].split(' ways of writing')[0] + ' ways', " the same ' + N.T98A + ' and ' + N.T98B + ' ways") + "') "
  "&& Number(N.T98A.replace(/,/g, '')) + Number(N.T98B.replace(/,/g, '')) === Number(N.T98SUM.replace(/,/g, '')) && "),
 ("&& [29, 31].every(q => [2, 3, 5].every(d => q % d !== 0)) && Number(N.NEXT1) === 98 && ", "&& [29, 31].every(q => [2, 3, 5].every(d => q % d !== 0)) && Number(N.NEXT1) === 102 && "),
 ("fo.includes('98 points (nine lines, three layers) and 102 (five lines, three layers): not settled. They are the first sizes that are open.')", "fo.includes('102 points (five lines, three layers): not settled. It is the first size that is open.') && !fo.includes('98 points (nine lines, three layers) and 102')"),
 ("with more than four lines it stands where the wider kind stands: 98 points is the first size not settled.')", "with more than four lines it stands where the wider kind stands: 102 points is the first size not settled.')"),
 ("(await p.$$eval('#f-other li', x => x.length)) === 12", "(await p.$$eval('#f-other li', x => x.length)) === 13"),
 ("At a seventeenth it read the paper’s words on all this and had words added to five sentences and six letters changed.')", "At a seventeenth it read the paper’s words on all this and had words added to five sentences and six letters changed.') && fo.includes('" + JS(WHO18) + "')"),
 ("at a seventeenth it read the paper’s words on that.')", "at a seventeenth it read the paper’s words on that; at an eighteenth it went through the proof for 98 points and ran the search beside it by a program of its own.')"),
 ("a network of 55 points that can be filled, hinge-55.py), and the searches of two published lists", "a network of 55 points that can be filled, hinge-55.py), the search that stands beside the proof for 98 points (two-orbits-98.py), and the searches of two published lists"),
])
patch('page/broken-copies.py', [
 ("('the bound is pushed further than it is shown', 'has fewer than 98 points can be filled', 'has fewer than 108 points can be filled'),", "('the bound is pushed further than it is shown', 'has fewer than 102 points can be filled', 'has fewer than 112 points can be filled'),"),
 ("('the first list is said to hold one', 'None has fewer than 98 points: no network with four lines', 'One has fewer than 98 points: a network with four lines'),", "('the first list is said to hold one', 'None has fewer than 102 points: no network with four lines', 'One has fewer than 102 points: a network with four lines'),"),
 ("('the head says less than the fold', 'None has fewer than 98 points: no network', 'None has fewer than 55 points: no network'),", "('the head says less than the fold', 'None has fewer than 102 points: no network', 'None has fewer than 98 points: no network'),"),
 ("('the old exception is back', 'None has fewer than 98 points: no network', 'None has fewer than 98 points, unless it has 55: no network'),", "('the old exception is back', 'None has fewer than 102 points: no network', 'None has fewer than 102 points, unless it has 55: no network'),"),
 ("('an open size is called settled', '98 points (nine lines, three layers) and 102 (five lines, three layers): not settled. They are the first sizes that are open.', '98 points (nine lines, three layers) and 102 (five lines, three layers): settled.'),",
  "('an open size is called settled', '102 points (five lines, three layers): not settled. It is the first size that is open.', '102 points (five lines, three layers): settled.'),\n"
  "      ('98 points are called open again', '98 points (nine lines, three layers): twice 49. This size fell to a proof by hand', '98 points (nine lines, three layers): not settled. This size fell to a proof by hand'),\n"
  "      ('the number that the test asks for is moved into reach', 'near −2.41 where such a network has none between −5 and −2', 'near −2.41 where such a network has none between −2 and −1'),\n"
  "      ('the search beside the proof is said to have found one', 'found none with the three numbers either', 'found one with the three numbers'),"),
])

# ---- the finishing script and the list of what is copied
patch('finish.sh', [
 ("nice -n 15 $PY alike/small-cases.py 97 > $A/small-cases-97.out 2>&1; cmp $A/small-cases-97.out alike/small-cases-97.out; echo '   the count of the layers up to 54 points, up to 97 and up to 120: as kept'",
  "nice -n 15 $PY alike/small-cases.py 97 > $A/small-cases-97.out 2>&1; cmp $A/small-cases-97.out alike/small-cases-97.out; nice -n 15 $PY alike/small-cases.py 101 > $A/small-cases-101.out 2>&1; cmp $A/small-cases-101.out alike/small-cases-101.out; "
  "echo '   the count of the layers up to 54 points, up to 97, up to 101 and up to 120: as kept (the search beside the proof for 98 points, alike/two-orbits-98.py, takes six minutes for the one group and three quarters of an hour for the other: its print-outs are kept)'"),
])
NEW = (['patch-rings-18.py', 'patch-rings-19.py', 'make-eighteenth-sentences.py', 'eighteenth-look-writeup.txt', 'page/eighteenth-look-sentences.txt', 'alike/two-orbits-98.py', 'alike/two-orbits-98-49.out', 'alike/two-orbits-98-7x7.out', 'alike/small-cases-101.out'])
PRINTOUTS = sorted(os.listdir(D + 'paper/reader/referee-eighteenth-printouts')); assert len(PRINTOUTS) == 2 and all(x.endswith('.output') for x in PRINTOUTS)
for x in NEW + ['paper/reader/brief-paper-referee-eighteenth.md', 'paper/reader/paper-referee-eighteenth-report.md', 'paper/reader/claims-as-sent-for-the-eighteenth-look.md']: assert os.path.isfile(D + x) or x == 'patch-rings-19.py', x
patch('publish-crosses.py', [
 ("'patch-rings-17.py',", "'patch-rings-17.py', " + ', '.join(repr(x) for x in NEW) + ","),
 ("'reader/crosses-as-sent-for-the-seventeenth-look.tex', 'patch-v10b.py',", "'reader/crosses-as-sent-for-the-seventeenth-look.tex', 'reader/brief-paper-referee-eighteenth.md', 'reader/paper-referee-eighteenth-report.md', 'reader/claims-as-sent-for-the-eighteenth-look.md', 'patch-v10b.py',"),
 ("+ ['reader/referee-sixteenth-printouts/' + x_ for x_ in ", "+ ['reader/referee-eighteenth-printouts/' + x_ for x_ in " + repr(PRINTOUTS) + "] + ['reader/referee-sixteenth-printouts/' + x_ for x_ in "),
])
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
