"""patch-alike.py [write] : networks with all points alike (14 December 2026, after the fourth change had gone out; the referee's tenth look
was on it): they exist wherever finite networks do (a covering by a Cayley graph), no small one is in two published lists, an eigenvalue
test for every number of layers, the pair shares.  Into the write-up's section 14 (a new part; "what this does not show"), the standing,
the page's fold on other networks (one paragraph; who checked; the files), the fold on who checked what; the figures, the test, its
broken copies, the list of what is copied, the finishing script.  All patterns are asserted first; files are written at the end, and
only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

ALIKE = """**Networks with all points alike** (found on 14 December 2026, after the part above had gone out; the referee's tenth look was on it). The finite graphs built above are joined at random. Are there finite graphs with a perfect packing in three layers or more in which all points are alike, as they are in a grid? *Yes, wherever there is any finite graph at all: if a finite graph with k neighbours at every point can be packed in h layers, so can the Cayley graph of a finite group with k generators.* I had listed this as not shown; it follows in a few lines from the device used above for the graph on 14 points (a covering carries a packing up).

Take the graph twice, as a two-sided graph: every point twice, and for every line a line from the first copy of one end to the second copy of the other. It covers the graph, so the packing carries up. A two-sided graph with k lines at every point falls into k perfect matchings (König's theorem). Each matching is a shuffle of the points: it exchanges the two ends of each of its lines. Let G be the group of all the shuffles that these k generate. The Cayley graph of G has the shuffles for its points, and a shuffle g is joined to g followed by each of the k matchings. Send g to the place where it takes one fixed point: the k neighbours of g go to the k neighbours of that place, so this is a covering of the two-sided graph, and the packing carries up once more. In a Cayley graph all points are alike. **So there are finite graphs with all points alike that can be packed in three, four and five layers with four neighbours, and in every number of layers with five or more.** That a regular graph is, after such a doubling, the graph of a group of shuffles is known (Gross 1977 for even k; Leemann 2020); mine is only the use (`alike/search-in-print-alike.md`).

The proof gives enormous graphs: the group may be as large as all the shuffles of twice the points. I found no small one; two published lists were searched.

*A test by eigenvalues, for every number of layers.* If a graph X can be packed in h layers, then for j = 1, …, h the number −1 − 2cos(jπ/(h + 1)) is an eigenvalue of X, provided some point has no centre over it and some point has a centre in layer 1 only (for h ≤ 6 that is always so; the paper's Remark 12(i) has the proof; for three layers the numbers are −1 and −1 ± √2). The referee showed that the proviso is needed (two points joined, three layers) and made the test exact: a determinant, modulo a prime, of a polynomial in the graph's table of joinings. Every graph tried that does have a packing passes it:
@@LINES:alike/at4-eigen.out:a graph that has a packing@@
*All vertex-transitive graphs on fewer than 48 points* (the list of Holt and Royle; vertex-transitive: all points alike). By the divisor of the part above only 23 and 46 points (four neighbours) and 34 points (five neighbours) can have three layers. Two searches written apart, an exact cover search and a mixed-integer program, agree on every graph: none; and among the cubic graphs on 28 points they find exactly the Coxeter graph (`alike/vt-search.py`):
@@OUT:alike/vt-search.out@@
*All arc-transitive graphs with four neighbours on at most 640 points* (the list of Potočnik, Spiga and Verret, 4820 graphs; arc-transitive: all points alike and all lines alike in either direction). None can be packed in three, four or five layers. The exact test rules out all but two (`alike/at4-exact.py`):
@@OUT:alike/at4-exact.out@@
For the two graphs on 330 points the exact cover search (`alike/at4-cover.py`), the mixed-integer program (`alike/at4-search.py`) and the referee's own search say none. Beside the test: the mixed-integer program says none for every candidate of four and of five layers; the exact cover search says none for every candidate of four layers, for 84 of the 88 of three layers and for 54 of the 64 of five, and did not decide the others in a minute each; for those four of three layers the mixed-integer program says none (`alike/at4-milp-3.out`). So every "none" has two grounds of different kinds. The lists themselves are not in the folder (the programs take them as files; where they are is in the search note).

*The pair shares are the same in every graph.* The share of the points that have a centre in layer z is fixed by the count of the part above. So is the share f(z, w) of the points that have centres in both of two layers, in every pile and for every k: the referee's equation of its eighth look (count the joinings between points with a centre in z and points with a centre in w from both ends) gives f(z, w) from three shares found before it, so that all follow in turn (`alike/pair-shares.py`). They are all positive, for few neighbours too, so they forbid nothing:
@@LINES:alike/pair-shares.out:k = 4@@

"""
patch('stops.src.md', [
 ("**What this does not show.** For which groups the theorem holds beyond the abelian ones", ALIKE + "**What this does not show.** For which groups the theorem holds beyond the abelian ones"),
 ("a finite graph with four neighbours or more that can be packed in three layers or in more and in which all points are alike (the graphs built here are joined at random);",
  "a SMALL finite graph with four neighbours or more and all points alike that can be packed in three layers or in more (the proof above gives enormous ones, and the two lists searched hold none);"),
 ("which speaks of two layers); a person who knows the field may know them.", "which speaks of two layers; for the part on networks with all points alike `alike/search-in-print-alike.md`: five searches); a person who knows the field may know them."),
])
patch('stops-standing.txt', [
 ("all made. The words of these two sections", "all made. Tenth report (on networks with all points alike, from four claims, the print-outs of my searches, five graphs and the two lists, without my programs): the covering argument right in every step; the proviso of the eigenvalue test needed, and the test made exact; both lists counted and searched anew by programs of its own, with the same result; one sentence of mine struck, which claimed two grounds for four graphs that had one, and those four settled exactly. The words of these two sections"),
 ("its nine reports are in `paper/reader/`, word for word.", "its ten reports are in `paper/reader/`, word for word."),
 ("at a ninth the paper as it went out;", "at a ninth the paper as it went out, at a tenth one finding more;"),
 ("its eight versions are kept", "its nine versions are kept"),
])

# ---- the folds
patch('page/folds.src.md', [
 ("would have to be a number that cannot be written as a fraction, and a share of finitely many points is a fraction.",
  "would have to be a number that cannot be written as a fraction, and a share of finitely many points is a fraction.\n\n"
  "Are there such networks in which all points are placed alike, as in a grid? Yes, wherever there is any finite one; but the proof gives enormous ones. (It lays the network out twice, splits its lines into as many matchings as there are lines at a point, and takes the network of all the shuffles of the points that these matchings make between them; in that network all points are alike, and the filling carries over.) Small ones we did not find: none among the networks with all points alike and four or five lines at a point on fewer than 48 points, in three layers; and none among those with four lines, all points alike and all lines alike in either direction, up to 640 points, in three, four or five layers."),
 ("At a ninth look it read the paper as it went out.", "At a ninth look it read the paper as it went out. At a tenth look it went through the proof that networks with all points alike exist, and searched the two lists by programs of its own, with the same result."),
 ("at an eighth it proved that up to six layers the counts leave no possibility but the recipe's numbers. The words of the fold", "at an eighth it proved that up to six layers the counts leave no possibility but the recipe's numbers; at a tenth it went through the proof on networks with all points alike and searched the two lists again. The words of the fold"),
 ("are on the counts up to six layers.", "are on the counts up to six layers; `alike/` has the searches of two published lists for networks with all points alike."),
])

# ---- the test
patch('page/shot-crosses.js', [
 ("fo.includes('From seven layers on the limits rest on the other proofs')",
  "fo.includes('From seven layers on the limits rest on the other proofs') && fo.includes('Are there such networks in which all points are placed alike, as in a grid? Yes, wherever there is any finite one; but the proof gives enormous ones.') && fo.includes('none among the networks with all points alike and four or five lines at a point on fewer than 48 points, in three layers; and none among those with four lines, all points alike and all lines alike in either direction, up to 640 points, in three, four or five layers') && fo.includes('At a tenth look it went through the proof that networks with all points alike exist, and searched the two lists by programs of its own, with the same result')"),
 ("pairs-pin.py and pairs-unique.py are on the counts up to six layers')", "pairs-pin.py and pairs-unique.py are on the counts up to six layers; alike/ has the searches of two published lists for networks with all points alike')"),
 ("at an eighth it proved that up to six layers the counts leave no possibility but the recipe\\u2019s numbers')", "at an eighth it proved that up to six layers the counts leave no possibility but the recipe\\u2019s numbers; at a tenth it went through the proof on networks with all points alike and searched the two lists again')"),
])

# ---- the broken copies
patch('page/broken-copies.py', [
 ("      ('the referee is said to have built networks', 'It built none', 'It built them all'),\n",
  "      ('the referee is said to have built networks', 'It built none', 'It built them all'),\n"
  "      ('networks with all points alike are said not to exist', 'Yes, wherever there is any finite one', 'No, not even where there is a finite one'),\n"
  "      ('the larger list is stretched', 'up to 640 points, in three, four or five layers', 'up to 6,400 points, in three, four or five layers'),\n"
  "      ('the smaller list is given more points', 'on fewer than 48 points, in three layers', 'on fewer than 84 points, in three layers'),\n"
  "      ('the tenth look is said to have found otherwise', 'by programs of its own, with the same result', 'by programs of its own, with another result'),\n"),
])

# ---- the figures
patch('make-numbers.py', [
 ("pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();",
  "al_ = lambda f_: open(D + 'alike/' + f_, encoding='utf-8').read()          # networks with all points alike: the page's, the write-up's and the paper's figures against the print-outs\n"
  "vt_ = al_('vt-search.out'); assert 'alltrans23_k=04.gz: 5 graphs on 23 points with 4 neighbours at every point (5 connected); with a perfect packing in 3 layers: 0 ' in vt_ and 'alltrans46_k=04.gz: 36 graphs on 46 points with 4 neighbours at every point (31 connected); with a perfect packing in 3 layers: 0 ' in vt_\n"
  "assert 'alltrans34_k=05.gz: 57 graphs on 34 points with 5 neighbours at every point (57 connected); with a perfect packing in 3 layers: 0 ' in vt_ and 'alltrans28_k=03.gz: 10 graphs on 28 points with 3 neighbours at every point (6 connected); with a perfect packing in 3 layers: 1 (connected: 1)' in vt_ and vt_.count('the two searches agree on all') == 4\n"
  "ex_ = al_('at4-exact.out').split('\\n'); assert ex_[0].startswith('3 layers: 88 graphs') and ': 88; not ruled out by this test: 0 []' in ex_[0] and ex_[1].startswith('4 layers: 86 graphs') and ': 86; not ruled out by this test: 0 []' in ex_[1]\n"
  "assert ex_[2].startswith('5 layers: 64 graphs') and \": 62; not ruled out by this test: 2 [(330, 'G-3MKZ.c.s6'), (330, 'G-3MLL.c.s6')]\" in ex_[2]\n"
  "cv_ = {h_: al_('at4-cover-%d.out' % h_) for h_ in (3, 4, 5)}; cn_ = {h_: (cv_[h_].count('none by the exact cover search'), cv_[h_].count('not decided by the exact cover search'), cv_[h_].count('PERFECT')) for h_ in cv_}; assert cn_ == {3: (84, 4, 0), 4: (86, 0, 0), 5: (54, 10, 0)}, cn_\n"
  "assert all(('%s on 330 points, 5 layers: none by the exact cover search' % g_) in cv_[5] for g_ in ('G-3MKZ.c.s6', 'G-3MLL.c.s6')) and al_('at4-milp-3.out').count('3 layers: none by the mixed-integer program') == 4\n"
  "und3_ = set(re.findall(r'(G-\\w+\\.c\\.s6): not decided', cv_[3])); assert und3_ == set(re.findall(r'(G-\\w+\\.c\\.s6) on 506 points, 3 layers: none by the mixed-integer program', al_('at4-milp-3.out'))) and len(und3_) == 4\n"
  "as_ = al_('at4-search.out'); assert '4820 graphs read' in as_ and 'searched: 86; with a perfect packing: 0 []; none: 86; not decided: 0' in as_ and 'searched: 64; with a perfect packing: 0 []; none: 64; not decided: 0' in as_\n"
  "ae_ = al_('at4-eigen.out'); assert ae_.count('a graph that has a packing') == 7 and ae_.count('passes') == 7 and 'FAILS' not in ae_\n"
  "assert 'the $5$ graphs of degree $4$ on $23$ vertices, the $36$ on $46$ vertices and the $57$ of degree $5$ on $34$ vertices' in tex_ and '($4820$ graphs)' in tex_ and 'of the $88$, $86$ and $64$ graphs whose order is a multiple of $23$, $29$ or $110$' in tex_ and 'all but two graphs on $330$ vertices' in tex_ and 'of the $10$ cubic graphs on $28$ vertices' in tex_\n"
  "r10_ = open(D + 'paper/reader/paper-referee-tenth-report.md', encoding='utf-8').read(); assert 'Verdict: Claims 1, 2 and 4 hold, and Claim 3 holds in what it asserts' in r10_ and 'Recomputed for k = 2 to 12 and h \\u2264 14' in r10_\n"
  "pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();"),
])

# ---- what is copied, and the finishing script
patch('publish-crosses.py', [
 ("'patch-v7.py', 'patch-v8.py',", "'patch-v7.py', 'patch-v8.py', 'crosses-v8.tex', 'patch-v9.py',"),
 ("'reader/crosses-as-sent-for-the-ninth-look.tex']\n", "'reader/crosses-as-sent-for-the-ninth-look.tex',\n         'reader/brief-paper-referee-tenth.md', 'reader/paper-referee-tenth-report.md', 'reader/claims-as-sent-for-the-tenth-look.md']\n"),
 ("'pairs-unique.py', 'pairs-unique.out', 'finite2-k5-15-16.out']\n",
  "'pairs-unique.py', 'pairs-unique.out', 'finite2-k5-15-16.out']\n"
  "ALIKE = ['vt-search.py', 'vt-search.out', 'at4-search.py', 'at4-search.out', 'at4-eigen.py', 'at4-eigen.out', 'at4-cover.py', 'at4-cover-3.out', 'at4-cover-4.out', 'at4-cover-5.out', 'at4-exact.py', 'at4-exact.out',\n"
  "         'at4-milp-names.py', 'at4-milp-3.out', 'pair-shares.py', 'pair-shares.out', 'search-in-print-alike.md']\n"),
 ("+ ['trees/' + x for x in TREES]", "+ ['trees/' + x for x in TREES] + ['alike/' + x for x in ALIKE] + ['patch-alike.py']"),
 ("'paper/reader/paper-referee-ninth-report.md': 'CROSSES-PAPER-REFEREE-NINTH'}", "'paper/reader/paper-referee-ninth-report.md': 'CROSSES-PAPER-REFEREE-NINTH', 'paper/reader/paper-referee-tenth-report.md': 'CROSSES-PAPER-REFEREE-TENTH'}"),
])
patch('finish.sh', [
 ("echo '   up to six layers: the multipliers for four neighbours as kept, and one solution for one to six layers again'\n",
  "echo '   up to six layers: the multipliers for four neighbours as kept, and one solution for one to six layers again'\n"
  "nice -n 15 $PY alike/pair-shares.py 2 6 10 > $A/pair-shares.out 2>&1; cmp $A/pair-shares.out alike/pair-shares.out; echo '   networks with all points alike: the pair shares as kept (the searches of the two lists need the lists, which are not in the folder: their print-outs are kept)'\n"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
