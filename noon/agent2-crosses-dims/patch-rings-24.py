"""patch-rings-24.py [write] : 102 POINTS, THE WORDS (after the referee's twentieth look; the programs' part is patch-rings-23.py, the paper's
eleventh version paper/patch-v11.py).  No graph on 102 points with five neighbours and all points alike can be packed in three layers:
six rings of 17; a lemma (17 divides neither number of centres, so all three numbers must be eigenvalues of the table B_1); a search in
exact arithmetic by a new program in C, and again by a program of the referee's own.  So the bound is 110 points, on the page, in the
write-up and in their tests:
  page/folds.src.md   the head; the count of the sizes from 55 on; the items on 102, 109 and 110 points; the narrower kind; who checked
                      (the twentieth look); the fold on the checking; the fold on the files
  stops.src.md        a part "102 points: every needed number, and a faster sieve" after the part on 98 points; what this does not show
  stops-standing.txt  the twentieth report; twenty reports
  make-numbers.py     the figures of the search from its print-outs, held against the referee's own counts; the first open size; the
                      write-up's and the paper's words as they now stand
  page/shot-crosses.js, page/broken-copies.py, publish-crosses.py   follow
Every figure in the new words is read from the print-outs here (alike/ringsq/) or put as a mark that make-numbers.py fills; the
referee's words are taken from its report.  All patterns are asserted first; files are written at the end, and only with "write"."""
import sys, re, os
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
JS = lambda x: x.replace("'", '’')
cm = lambda n: format(int(n), ',')
rd = lambda f: open(D + f, encoding='utf-8').read()
# ---- the figures, from the print-outs
b = rd('alike/ringsq/fullb-6-17-5-3.out'); a = rd('alike/ringsq/full-6-17-5-3.out')
mb = re.search(r'patterns of sizes that join the rings: (\d+), all looked at; every graph asked for all three numbers\n\s+graphs in the \d+ patterns \(0 in the sets of a tree\): (\d+); after the multipliers: (\d+); put through the sieve: (\d+) \(every pattern whole\)\n\s+pass modulo Q: 0; of these pass in floating point too: 0; with a packing: 0; none: 0; not decided: 0', b); assert mb and mb.group(3) == mb.group(4)
ma = re.search(r'patterns of sizes that join the rings: (\d+); ruled out by the ring sums: (\d+); kept: (\d+)\n\s+graphs in the \d+ patterns \(0 in the sets of a tree\): (\d+); after the multipliers: (\d+); put through the sieve: (\d+) \(every pattern whole\)\n\s+pass modulo Q: 0; of these pass in floating point too: 0; with a packing: 0; none: 0; not decided: 0', a); assert ma and ma.group(1) == mb.group(1) and ma.group(5) == ma.group(6)
NPAT, NALL, NTHR = mb.group(1), cm(mb.group(2)), cm(mb.group(3)); NRULED, NKEPT, NFIRST = ma.group(2), ma.group(3), cm(ma.group(5))
Q = re.search(r'\nQ = (\d+) ', rd('alike/ringsq/ringsq.py')).group(1)
c1, c2, c3 = rd('alike/ringsq/compare-1.out'), rd('alike/ringsq/compare-2.out'), rd('alike/ringsq/compare-3.out'); assert all(x.strip().endswith('ALL AGREE') for x in (c1, c2, c3)); NCMP = c1.count(': AGREE') + c2.count(': AGREE'); NCMP3 = c3.count(': AGREE')
W9 = {6: 'six', 47: 'forty-seven', 39: 'thirty-nine', 8: 'eight'}; assert NCMP in W9 or True
r20 = rd('paper/reader/paper-referee-twentieth-report.md'); assert 'Claims A to E hold.' in r20 and ('| Patterns that join the rings | %s | %s |' % (NPAT, NPAT)) in r20 and ('| After the multipliers, all put through | %s | the same |' % NTHR) in r20 and '| With all three numbers | 0 | 0 |' in r20
LEFT20 = 'two programs made from one description with one normalisation, differing in kernel, arithmetic and primes'; assert LEFT20 in r20 and 'modulo the 24-bit prime 16,777,199' in r20 and 'a last check modulo 2,147,482,943' in r20
assert 'seven cyclic covers of order 7 of the Coxeter graph' in r20 and 'on 196 vertices, made of 28 rings of 7' in r20 and 'with centres 42, 28, 42' in r20 and 'B_1 has none of the three numbers' in r20
sc = rd('alike/small-cases-120.out').split('\n'); opn = [int(re.search(r'n = +(\d+),', l).group(1)) for l in sc if 'NOT SETTLED' in l]; assert opn == [110, 110, 119], opn
l109 = rd('alike/small-cases-109.out').rstrip('\n').split('\n'); assert l109[-2] == 'cases not settled: 0' and l109[-1] == 'SO: no graph on at most 109 points with all points alike and four neighbours or more has a perfect packing in three layers or more.'
sizes = sorted({int(re.search(r'n = +(\d+),', l).group(1)) for l in sc if re.search(r'n = +(\d+),', l)}); assert [n for n in sizes if 55 <= n <= 110] == [55, 58, 62, 68, 69, 71, 79, 82, 87, 89, 92, 94, 98, 102, 109, 110]
assert 109 * 9 == 2 * 490 + 1

# ---- the page
ITEM102 = ("- 102 points (five lines, three layers): six times 17. This size fell in the night after 14 December 2026, to a search with one new rule. As with 68 points, such a network can be moved onto itself so that its points travel round in circuits of 17, "
           "and here there must be six of them: fewer would be a network of 17, 34, 51, 68 or 85 points with five lines that can be filled in three layers, and the count allows only 34 and 68, which are settled. The new rule is about the test. "
           "A filling would have 15, 12 and 15 crosses in its three layers, and 17 divides none of these numbers; from that it follows that all three numbers of the test must come from one and the same small table of the network, the one that the search works out "
           "(if one of them were missing there, the crosses of a layer would have to fill whole circuits, 17 at a time). A new program, which reckons in whole numbers and so without rounding, went through all @@N:R102THROUGH@@ ways of writing such a network down, and none has the three numbers. "
           "The paper's referee went through the rule by hand, showed by a run of its own that the rule fails where the prime does divide the numbers of crosses, and ran the whole search by a program of its own, written from a description: the same counts, and none.")
ITEM109 = "- 109 points (nine lines, four layers): no such network (it would have 490 and a half lines)."
ITEM110 = "- 110 points (four lines with five layers, or six lines with four): not settled. It is the first size that is open. Its points would travel round in circuits of 11, ten of them, and that is too many for these searches."
WHO20 = "At a twentieth it went through the rule for 102 points by hand, showed by a run of its own that the rule fails without its condition, and ran the search by a program of its own, written from a description, with the same counts; it had three sentences made sharper."
OLDOPEN = "- 102 points (five lines, three layers): not settled. It is the first size that is open."
OLDHEAD = "None has fewer than 102 points: no network with four lines or more at each point that looks the same from every point and has fewer than 102 points can be filled in three layers or more."
NEWHEAD = OLDHEAD.replace('102', '110')
OLD19 = "At a nineteenth it read the paper's words on 98 points and had words added to eight sentences and one letter changed."
OLD19C = "at a nineteenth it read the paper's words on that. The words of the fold"
NEW19C = "at a nineteenth it read the paper's words on that; at a twentieth it went through the new rule for 102 points by hand and ran that search by a program of its own. The words of the fold"
OLDFILES = "the search that stands beside the proof for 98 points (`two-orbits-98.py`), and the searches"
NEWFILES = "the search that stands beside the proof for 98 points (`two-orbits-98.py`), the search for 102 points (in `ringsq/`: a program in C with its driver, its tests and its print-outs), and the searches"
assert '"' not in ITEM102 + ITEM109 + ITEM110 + WHO20
patch('page/folds.src.md', [(OLDOPEN, ITEM102 + "\n" + ITEM109 + "\n" + ITEM110), (OLDHEAD, NEWHEAD),
                            ("From 55 points to 102 the count allows fourteen sizes.", "From 55 points to 110 the count allows sixteen sizes."),
                            ("with more than four lines it stands where the wider kind stands: 102 points is the first size not settled.", "with more than four lines it stands where the wider kind stands: 110 points is the first size not settled."),
                            (OLD19, OLD19 + " " + WHO20), (OLD19C, NEW19C), (OLDFILES, NEWFILES)])
g = files['page/folds.src.md']; assert 'fewer than 102 points' not in g and g.count('\n- ') >= 15 and g.count('102 and a half lines') == 1

# ---- the write-up
PARA102 = ("*102 points: every needed number, and a faster sieve* (found in the evening of 14 December, after the part on 98 points; the referee's twentieth look was on it that night). The count allows 102 points only with five neighbours and three layers, with 15, 12 and 15 centres in the layers.\n\n"
           "*A lemma for three layers.* Let a graph with the same number of neighbours at every point be made of rings of p points, p an odd prime, that one symmetry turns (as in the part on more rings, with its tables B_j), and let it be packed in three layers, with C_1, C_2, C_3 the sets of the points that carry a centre in the first, the second and the third layer. "
           "**If p does not divide the number of centres in the first layer, then −1 is an eigenvalue of B_j for every j ≠ 0; if p does not divide that number, or does not divide the number of centres in the second layer, then −1 + √2 and −1 − √2 are.** Whatever B_0 has: the sieve above asked a number of B_1 only if B_0 had not got it.\n\n"
           "Proof. Write χ_z for the vector that is 1 on C_z and 0 elsewhere, A for the graph's table of joins and 1 for the vector of ones. The packing says (A + 1)χ_1 + χ_2 = 1, (A + 1)χ_2 + χ_1 + χ_3 = 1 and (A + 1)χ_3 + χ_2 = 1. So g = χ_1 − χ_3 has (A + 1)g = 0, and g′ = χ_1 + χ_3 + rχ_2, with r either square root of 2, has (A + 1 + r)g′ = (2 + r)·1. "
           "Split a vector into its parts under the turning of the rings (part j: where the turning multiplies by the j-th power of a p-th root of unity). A commutes with the turning and the vector of ones has part 0 only, so for j ≠ 0 the parts g_j and g′_j are sent to 0 by A + 1 and by A + 1 + r; and on part j the graph acts as B_j (or its transpose). So −1 is an eigenvalue of B_j unless g_j = 0, and −1 − r unless g′_j = 0. "
           "Now g has whole entries, so the symmetries of the field of the p-th roots of unity carry its parts with j ≠ 0 into one another: one of them is 0 only if all are, that is, only if g is constant on every ring. C_1 and C_3 have no point in common (the cell between two centres above one another would be covered twice), so then every ring lies in C_1, or in C_3, or meets neither, and p divides the number of centres in the first layer. "
           "And g′_j is the part of χ_1 + χ_3 plus r times the part of χ_2, both with entries in the field of the p-th roots of unity, in which r does not lie (p is odd); so g′_j = 0 only if both parts are 0, and then, as before, for every j ≠ 0: χ_2 and χ_1 + χ_3 are constant on every ring, C_2 is made of whole rings and so is C_1 together with C_3, "
           "and p divides the number of centres in the second layer and twice the number in the first (the first and the third layer have equally many, the graph having the same number of neighbours at every point).\n\n"
           "*The condition is needed* (the referee's run at its twentieth look). Seven coverings of the Coxeter graph by rings of 7, with jumps taken at random, are graphs of 196 points made of 28 rings of 7; each carries the Coxeter graph's packing lifted, with 42, 28 and 42 centres in the layers, and in each of them B_1 has none of the three numbers. In the Coxeter graph itself (four rings of 7; 6, 4 and 6 centres) every B_j with j ≠ 0 has all three, as the lemma says.\n\n"
           "*Six rings of 17.* Let X be a graph on 102 points with five neighbours at every point and all points alike, packed in three layers. A part of X that hangs together has all points alike and five neighbours, so 6, 34 or 102 points (17 times 5 and 51 times 5 are odd), and it is packed itself, so that its number of points is a multiple of 34; and 34 points are ruled out above. So X hangs together. "
           "A point fixed by a symmetry of order 17 and joined to a point that the symmetry moves would have 17 neighbours; so the fixed points are a union of parts, and, X hanging together, there are none: X is made of six rings of 17. And 17 divides neither 15 nor 12, so −1, −1 + √2 and −1 − √2 are all eigenvalues of B_1.\n\n"
           "*The search.* `alike/ringsq/ringsq.c`, with its driver `ringsq.py`, goes through every graph made of six rings of 17 points with five neighbours at every point: every pattern of sizes that joins the rings, %s of them (one of each kind under renaming the rings); the jump 0 in every set of a tree of least sizes, by shifting the rings, which leaves %s graphs; "
           "and in one slot only the sets that are the least among their sixteen multiples (multiplying all jumps by the same number gives the same graph again), which leaves %s. For each of these it works out the determinant of B_1 − v for the three numbers v in whole numbers modulo the prime %s, modulo which a 17th root of unity and a square root of 2 exist; a determinant that is not 0 modulo the prime is not 0. "
           "**No graph has all three numbers** (`alike/ringsq/fullb-6-17-5-3.out`, put together from the print-outs of six processes by `sum102b.py`, which holds them against the plan):\n\n@@OUT:alike/ringsq/fullb-6-17-5-3.out@@\n\n"
           "The program is fast because it treats the last ring apart: det(B_1 − v) = (L − v)·D − y·Adj·x, with D and Adj the determinant and the adjugate of the table of the other five rings less v, x and y the last column and row, and L the last ring's own sum. So the sets between the last ring and the others cost four multiplications a graph, and the last ring's own set is looked up, not run through. "
           "It was held against the sieve of the part on 55 points (`rings2.py`) pattern by pattern on small cases, with numbers asked for under which graphs do pass (`compare-1.out`, `compare-2.out`: %d lines, all in agreement; the multipliers' cut keeps exactly the graphs that pass and have the least set), "
           "against whole determinants in floating point on the six smallest patterns of this very case (`compare-3.out`), and on the sizes that the older sieves settled (`old-cases.out`: none passes, as before; since a graph that passes the new rule passes the old one, that shows agreement and no more; for four layers the driver uses the like rule, which holds when p, not 5, does not divide the number of centres in the second layer). "
           "No test of mine touches the large patterns: for those there are the counts, which add up, and the referee's run. "
           "A saving that the result does not need: adding the packing's equations over each ring gives equations in whole numbers for the numbers of centres in each ring and layer, and %s of the %s patterns of sizes have no such numbers (`patterns.py`); my first run went through the other %s only (`full-6-17-5-3.out`: %s graphs, none). "
           "The programs are in the folder as they ran in a working folder at home, but for that folder's name.\n\n"
           "The referee, at its twentieth look, went through the lemma, the reduction and the saving by hand and found them right; it showed by the run told above that the lemma's condition is needed, and had the lemma's second clause made sharper (I had asked that p not divide the number in the second layer); "
           "and it wrote a program of its own from my description, in another language, with a kernel of its own, modulo the prime 16,777,199 and with a last check modulo 2,147,482,943: the same %s patterns and the same %s graphs, to the last digit, and none with the three numbers. The print-out of that run is kept in `paper/reader/referee-twentieth-printouts/`. "
           "What is left, in its words: \"%s.\" **So no graph with all points alike and four neighbours or more, on fewer than 110 points, can be packed in three layers or more** (`alike/small-cases-109.out`):\n\n@@LAST:alike/small-cases-109.out@@\n\n"
           "The first size left open is 110 points (four neighbours with five layers, six with four): ten rings of 11, too many for these searches."
           % (NPAT, NALL, NTHR, Q, NCMP, NRULED, NPAT, NKEPT, NFIRST, NPAT, NTHR, LEFT20))
patch('stops.src.md', [
 ("The first sizes left open are 102 points (five neighbours, three layers) and 110 (four neighbours with five layers, six with four).", PARA102),
 ("there is none on fewer than 102 points and none in the second list; the first sizes left open are 102 and 110, `alike/small-cases-120.out`.", "there is none on fewer than 110 points and none in the second list; the first size left open is 110, with two cases, and the next 119, `alike/small-cases-120.out`."),
])
STAND20 = (" Twentieth report (on 102 points: the lemma that every needed number is an eigenvalue of every table with j ≠ 0, the reduction to six rings of 17, the search; from five claims and my print-outs, without my programs): the claims hold by hand; the lemma's condition is needed, by a run of its own on coverings of the Coxeter graph; "
           "its own program, written from the description, went through all the patterns with my counts to the last digit and found none; the lemma's second clause is sharper and two sentences of the reduction are worded at its word; the sentences on the bound of 110 points and on who ran what are in its words.")
patch('stops-standing.txt', [
 ("nineteen reports are in `paper/reader/`", "twenty reports are in `paper/reader/`"),
 (" The words of these two sections were made from the paper after those looks; nobody has read them as they stand here, and no person has read any of it.*", STAND20 + " The words of these two sections were made from the paper after those looks, and the part on 102 points from the claims that the referee read; nobody has read them as they stand here, and no person has read any of it.*"),
])

# ---- the figures
patch('make-numbers.py', [
 ("[:3] == ['102', '110', '110'] and sum('n = 98,' in l_ and 'two-orbits-98.py' in l_ for l_ in sc2_) == 1", "[:3] == ['110', '110', '119'] and sum('n = 102,' in l_ and 'six rings of 17' in l_ and 'alike/ringsq/' in l_ for l_ in sc2_) == 1 and sum('n = 98,' in l_ and 'two-orbits-98.py' in l_ for l_ in sc2_) == 1"),
 ("for n_ in (55, 58, 79, 71, 68, 98, 102): assert", "for n_ in (55, 58, 79, 71, 68, 98, 102, 109): assert"),
 ("assert sorted(n_ for n_ in t2_ if 55 <= n_ <= 102) == [55, 58, 62, 68, 69, 71, 79, 82, 87, 89, 92, 94, 98, 102] and 'the count allows fourteen sizes' in fs_ and",
  "assert sorted(n_ for n_ in t2_ if 55 <= n_ <= 110) == [55, 58, 62, 68, 69, 71, 79, 82, 87, 89, 92, 94, 98, 102, 109, 110] and 'From 55 points to 110 the count allows sixteen sizes.' in fs_ and '(it would have %d and a half lines)' % (109 * t2_[109][0] // 2) in fs_ and t2_[109] == (9, 4) and"),
 ("r13f_ = open(D + 'reader/plain-reader-fold-thirteenth-report.md', encoding='utf-8').read();",
  "# 102 points: the figures of the search through six rings of 17 (alike/ringsq/), held against the referee's twentieth report, the write-up and the paper\n"
  "b102_ = open(D + 'alike/ringsq/fullb-6-17-5-3.out', encoding='utf-8').read(); a102_ = open(D + 'alike/ringsq/full-6-17-5-3.out', encoding='utf-8').read()\n"
  "mb102_ = re.search(r'patterns of sizes that join the rings: (\\d+), all looked at; every graph asked for all three numbers\\n\\s+graphs in the \\d+ patterns \\(0 in the sets of a tree\\): (\\d+); after the multipliers: (\\d+); put through the sieve: (\\d+) \\(every pattern whole\\)\\n\\s+pass modulo Q: 0; of these pass in floating point too: 0; with a packing: 0; none: 0; not decided: 0', b102_); assert mb102_ and mb102_.group(3) == mb102_.group(4)\n"
  "ma102_ = re.search(r'ruled out by the ring sums: (\\d+); kept: (\\d+)\\n\\s+graphs in the \\d+ patterns \\(0 in the sets of a tree\\): (\\d+); after the multipliers: (\\d+); put through the sieve: (\\d+) \\(every pattern whole\\)\\n\\s+pass modulo Q: 0; of these pass in floating point too: 0; with a packing: 0; none: 0; not decided: 0', a102_); assert ma102_ and ma102_.group(4) == ma102_.group(5) and int(ma102_.group(1)) + int(ma102_.group(2)) == int(mb102_.group(1))\n"
  "N['R102PAT'] = mb102_.group(1); N['R102ALL'] = cm_(mb102_.group(2)); N['R102THROUGH'] = cm_(mb102_.group(3)); N['R102RULED'] = ma102_.group(1); N['R102KEPT'] = ma102_.group(2); N['R102FIRST'] = cm_(ma102_.group(4)); N['R102Q'] = re.search(r'\\nQ = (\\d+) ', open(D + 'alike/ringsq/ringsq.py', encoding='utf-8').read()).group(1)\n"
  "r20_ = open(D + 'paper/reader/paper-referee-twentieth-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-TWENTIETH' in r20_ and 'Claims A to E hold.' in r20_ and ('| Patterns that join the rings | %s | %s |' % (N['R102PAT'], N['R102PAT'])) in r20_ and ('| After the multipliers, all put through | %s | the same |' % N['R102THROUGH']) in r20_ and '| With all three numbers | 0 | 0 |' in r20_          # the referee's own counts are the print-out's\n"
  "ss102_ = open(D + 'stops.src.md', encoding='utf-8').read(); assert ('every pattern of sizes that joins the rings, %s of them' % N['R102PAT']) in ss102_ and ('which leaves %s graphs; and in one slot' % N['R102ALL']) in ss102_ and ('gives the same graph again), which leaves %s. For each' % N['R102THROUGH']) in ss102_ and ('modulo the prime %s, modulo which' % N['R102Q']) in ss102_ and ('and %s of the %s patterns of sizes have no such numbers' % (N['R102RULED'], N['R102PAT'])) in ss102_ and ('went through the other %s only (`full-6-17-5-3.out`: %s graphs, none)' % (N['R102KEPT'], N['R102FIRST'])) in ss102_ and ('the same %s patterns and the same %s graphs, to the last digit' % (N['R102PAT'], N['R102THROUGH'])) in ss102_\n"
  "c12_ = open(D + 'alike/ringsq/compare-1.out', encoding='utf-8').read() + open(D + 'alike/ringsq/compare-2.out', encoding='utf-8').read(); assert c12_.count('ALL AGREE') == 2 and 'DIFFERENT' not in c12_ and ('`compare-1.out`, `compare-2.out`: %d lines, all in agreement' % c12_.count(': AGREE')) in ss102_\n"
  "assert ('went through all @@N:R102THROUGH@@ ways of writing such a network down, and none has the three numbers') in fs_ and '15, 12 and 15 crosses' in fs_ and 102 == 6 * 17 and 15 % 17 and 12 % 17 and [17 * c_ for c_ in range(1, 6) if (17 * c_) % 34 == 0] == [34, 68]\n"
  "for s_ in ('a search through all $%s$ patterns of the sizes $|U_{ab}|$' % N['R102PAT'], '$%s$ graphs, a difference $0$ being put into every' % cm_(mb102_.group(3)).replace(',', '{,}'), 'modulo the prime $%s$ and the referee' % N['R102Q'], 'So there is none on $102$ vertices.', 'Lastly $102=6\\\\cdot17$ vertices, where only degree $5$ with three layers is left', 'At a twentieth look the referee went through its lemma'): assert s_ in tex_, s_\n"
  "r13f_ = open(D + 'reader/plain-reader-fold-thirteenth-report.md', encoding='utf-8').read();"),
 ("'\\\\emph{for no vertex-transitive graph $X$ of degree at least $4$ on fewer than $102$ vertices does $X\\\\cp P_h$ have a perfect code, for any $h\\\\ge3$.} The smallest sizes not decided are $102$ (degree $5$, three layers) and $110$ (degree $4$ with five layers, degree $6$ with four).'",
  "'\\\\emph{for no vertex-transitive graph $X$ of degree at least $4$ on fewer than $110$ vertices does $X\\\\cp P_h$ have a perfect code, for any $h\\\\ge3$.} The smallest size not decided is $110$ (degree $4$ with five layers; degree $6$ with four).'"),
 ("'($109$, with degree $9$ and four layers, has no graph: $109\\\\cdot9$ is odd.)'", "'and $109$, with degree $9$ and four layers, has no graph: $109\\\\cdot9$ is odd.'"),
 ("on fewer than $102$ vertices (Remark~\\\\ref{R14}(i): by argument, except for $55$, $68$, $69$, $87$ and $92$ vertices, which fall to computer searches)",
  "on fewer than $110$ vertices (Remark~\\\\ref{R14}(i): by argument, except for $55$, $68$, $69$, $87$, $92$ and $102$ vertices, which fall to computer searches)"),
 ("('the first sizes left open are %s and %s,' % (N['NEXT1'], N['NEXT2'])) in ss_ and N['NEXT1'] == '102' and N['NEXT2'] == '110'", "('the first size left open is %s, with two cases, and the next %s,' % (N['NEXT1'], N['NEXT3'])) in ss_ and N['NEXT1'] == '110' and N['NEXT2'] == '110' and N['NEXT3'] == '119'"),
])
mn = files['make-numbers.py']; n_date = mn.count("(tenth version, after a referee's nineteen reports)"); assert n_date == 3, n_date
mn = mn.replace("(tenth version, after a referee's nineteen reports)", "(eleventh version, after a referee's twenty reports)"); assert mn.count("'\\\\date{15 December 2026 (tenth version'") == 1
files['make-numbers.py'] = mn.replace("'\\\\date{15 December 2026 (tenth version'", "'\\\\date{15 December 2026 (eleventh version'")

# ---- the page's test and its broken copies
patch('page/shot-crosses.js', [
 (JS(OLDHEAD), JS(NEWHEAD)),
 ("(await p.$$eval('#f-other li', x => x.length)) === 13", "(await p.$$eval('#f-other li', x => x.length)) === 15"),
 ("fo.includes('From 55 points to 102 the count allows fourteen sizes.')", "fo.includes('From 55 points to 110 the count allows sixteen sizes.')"),
 ("Number(N.NEXT1) === 102 && Number(N.NEXT2) === 110", "Number(N.NEXT1) === 110 && Number(N.NEXT2) === 110 && Number(N.NEXT3) === 119"),
 ("[29, 31].every(q => [2, 3, 5].every(d => q % d !== 0)) && Number(N.NEXT1) === 102", "[29, 31].every(q => [2, 3, 5].every(d => q % d !== 0)) && Number(N.NEXT1) === 110"),
 ("fo.includes('102 points (five lines, three layers): not settled. It is the first size that is open.')",
  "fo.includes('" + JS(ITEM110[2:]) + "') && fo.includes('" + JS(ITEM109[2:]) + "') && 109 * 9 === 2 * 490 + 1 && 102 === 6 * 17 && 15 % 17 !== 0 && 12 % 17 !== 0 && !fo.includes('102 points (five lines, three layers): not settled') "
  "&& fo.includes('" + JS(ITEM102[2:ITEM102.index('@@N:R102THROUGH@@')]) + "' + N.R102THROUGH + '" + JS(ITEM102[ITEM102.index('@@N:R102THROUGH@@') + len('@@N:R102THROUGH@@'):]) + "')"),
 ("with more than four lines it stands where the wider kind stands: 102 points is the first size not settled.", "with more than four lines it stands where the wider kind stands: 110 points is the first size not settled."),
 (JS(OLD19) + "')", JS(OLD19 + " " + WHO20) + "')"),
 ("at a nineteenth it read the paper’s words on that.')", "at a nineteenth it read the paper’s words on that; at a twentieth it went through the new rule for 102 points by hand and ran that search by a program of its own.')"),
])
patch('page/broken-copies.py', [
 ("('the first list is said to hold one', 'None has fewer than 102 points: no network with four lines', 'One has fewer than 102 points: a network with four lines'),", "('the first list is said to hold one', 'None has fewer than 110 points: no network with four lines', 'One has fewer than 110 points: a network with four lines'),"),
 ("('the head says less than the fold', 'None has fewer than 102 points: no network', 'None has fewer than 98 points: no network'),", "('the head says less than the fold', 'None has fewer than 110 points: no network', 'None has fewer than 102 points: no network'),"),
 ("('the old exception is back', 'None has fewer than 102 points: no network', 'None has fewer than 102 points, unless it has 55: no network'),", "('the old exception is back', 'None has fewer than 110 points: no network', 'None has fewer than 110 points, unless it has 55: no network'),"),
 ("('an open size is called settled', '102 points (five lines, three layers): not settled. It is the first size that is open.', '102 points (five lines, three layers): settled.'),",
  "('an open size is called settled', '110 points (four lines with five layers, or six lines with four): not settled. It is the first size that is open.', '110 points (four lines with five layers, or six lines with four): settled.'),\n"
  "      ('102 points are called open again', '102 points (five lines, three layers): six times 17. This size fell', '102 points (five lines, three layers): not settled. This size fell'),\n"
  "      ('the new rule loses its condition', 'and 17 divides none of these numbers; from that it follows', 'and whatever these numbers are it follows'),\n"
  "      ('109 points are given a network', '109 points (nine lines, four layers): no such network', '109 points (nine lines, four layers): one such network'),"),
 ("('the bound is pushed further than it is shown', 'has fewer than 102 points can be filled', 'has fewer than 112 points can be filled'),", "('the bound is pushed further than it is shown', 'has fewer than 110 points can be filled', 'has fewer than 112 points can be filled'),"),
])

# ---- what is copied
patch('publish-crosses.py', [
 ("LIST += ['patch-rings-23.py', 'alike/small-cases-109.out']", "PAPER += ['crosses-v10.tex', 'patch-v11.py', 'reader/brief-paper-referee-twentieth.md', 'reader/paper-referee-twentieth-report.md', 'reader/claims-as-sent-for-the-twentieth-look.md', 'reader/referee-twentieth-printouts/main-run.out']\n"
  "LIST += ['patch-rings-24.py']\n"
  "LIST += ['patch-rings-23.py', 'alike/small-cases-109.out']"),
])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
