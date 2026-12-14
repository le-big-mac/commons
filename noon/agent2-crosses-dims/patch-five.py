"""patch-five.py [write] : five neighbours or more allow every finite number of layers (found in the evening of 13 December 2026, after the
third change had gone out; the referee's sixth look was on the proof and its seventh on the paper's words).  Into the write-up's section 14
(the table's last row; a new part with the formula, the game of the rooms and the print-outs; "what this does not show"), the standing, the
page's fold on other networks (the paragraph on what the number of lines allows; who checked), the fold on who checked what, the fold on
the files; the figures, the test, its broken copies, the list of what is copied, the finishing script.  All patterns are asserted first;
files are written at the end, and only with "write"."""
import re, sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
r6 = open(D + 'paper/reader/paper-referee-sixth-report.md', encoding='utf-8').read(); SIX = re.search(r'for (\d+) further pairs \(k, h\)', r6).group(1)
SEVENTH = open(D + 'page/seventh-look-sentence.txt', encoding='utf-8').read().strip()          # (one sentence on the referee's seventh look, written after it)

FIVE = """**Five neighbours or more: every number of layers** (found in the evening of 13 December 2026, soon after the part above had gone out; the referee's sixth look was on the proof and its seventh on the paper's words). The table's last row was open: with five neighbours the balance could be met as far as I had tried, and I did not know why. Now there is a formula. *For every k ≥ 5 and every finite number h of layers there is a finite graph with exactly k neighbours at every point that can be packed in h layers.* The proof is in the paper (Remark 12(h)); here is its shape.

Let A = 1/(k − 1) (the paper writes ρ for it), and let r(0) = r(1) = r(2) = 1 and r(n) = r(n − 1) − A·r(n − 2) from there on. For two types P and Q that can stand side by side (no layer of the one within one layer of a layer of the other), write the layers of both together in order, z_1 < z_2 < … < z_n, and put

      W(P, Q) = r(z_1 − 1) · r(h − z_n) · the product of A·r(z_(i+1) − z_i − 2) over the neighbours in that list;   W = (k − 1)·r(h + 1) if both are empty.

W does not ask which layer belongs to which type: W(P, Q) = W(Q, P). The claim is that there are shares of the configurations in which the joinings from type P to type Q number k·W(P, Q), up to one common factor. Then they are counted alike from both ends, and by the part above a finite graph can be built from the shares.

The shares come from a small game of chance. Take k colours. At any time one colour is *in use*, two wait in a first room and k − 3 in a second. At each step one colour of the second room, chosen evenly, comes into use; the colour that was in use goes into the first room; and one colour of the first room, chosen evenly, goes on to the second (with chance (k − 5)/(k − 1), instead, both go on and one of the second room's other colours comes back). No colour is then in use twice within three steps. Now give a point the type P with a weight π(P) (a product over the gaps of P; the paper has it), paint each run of layers that the column of P leaves uncovered with the colours in use, one layer a step and each run with a game of its own begun at random, and give the point's k neighbours the k colours' layers as their types. That is a configuration, and it has a share. One colour alone goes round (in use, first room, second room, in use again) as a chain with fixed chances, whatever the arrangement of the others; two steps after it was used it is spread evenly over the k − 1 other places. From that, the chance that it is next used g steps after a use is A·r(g − 2), and the chance that it waits more than n steps is r(n). Multiplied up, the joinings from P to Q come out as k·W(P, Q), factor by factor, with the sum r(0) + … + r(N) = k − (k − 1)·r(N + 2) for a run in which a colour is not used at all. All the chances are fractions, so the shares are.

Where five comes in: the game needs k − 5 not to be negative, and r stays positive for ever exactly when k ≥ 5 (then r(n) is at least half of r(n − 1)). With fewer neighbours r runs out:
@@LINES:trees/five-4.out:K = 4@@
@@LINES:trees/five-4.out:   r is@@
@@LINES:trees/five-3.out:K = 3@@
@@LINES:trees/five-3.out:   r is@@
@@LINES:trees/five-2.out:K = 2@@
@@LINES:trees/five-2.out:   r is@@
The weights for h layers use r(0), …, r(h + 1). So the same formula has weights that are not negative for five layers at most when k = 4, for three when k = 3, for two when k = 2: the three bounds found above by other means. That is an observation; it proves nothing about those bounds. (The referee adds, from a linear program in floating point, that inside the bounds there are configurations whose joinings are exactly k·W.)

`trees/five.py` checks in exact fractions, for every two types, that the game gives W:
@@OUT:trees/five-5.out@@
The same for k = 6 and k = 7 is in `trees/five-6.out` and `trees/five-7.out`, and for k = 5 up to 17 layers, k = 8 and k = 12 in `trees/five-longer.out`. `trees/five-configs.py` plays the game with all its colours, writes the shares out as whole configurations (`trees/five-solution-K-H.json`) and checks the balance as the part above states it:
@@LINES:trees/five-configs.out:K = 5, H = 6:@@
@@LINES:trees/five-configs.out:K = 5, H = 10:@@
@@LINES:trees/five-configs.out:K = 6, H = 6:@@
And `trees/five-build.py` makes graphs of the shares and checks the packing at every point (`trees/five-graph-K-H.json`; the graph for eight layers is not among the files, being large: the program makes it again in a second):
@@OUT:trees/five-build.out@@

*Not endlessly many.* A finite graph with k ≥ 2 neighbours at every point cannot be packed in a pile that has a floor and no top, whatever k is. Let p(z) be the share of the points that have a centre above them in layer z. Every point of layer z is covered once, so p(z − 1) + (k + 1)·p(z) + p(z + 1) = 1, with p(0) = 0. The only way for all the p(z) to stay between 0 and 1 for ever is p(1) = (1 − μ)/(k + 3) with μ = (−(k + 1) + √((k + 1)² − 4))/2, and that is not a fraction, because (k + 1)² − 4 lies between the squares of k and of k + 1; but p(1) is a share of finitely many points. (I had hoped to find a finite graph for the endless pile first and to cut it off: `trees/halfpile.py` says no, as it must.) For a pile of h layers the same count has exactly one solution, and the number of points of the graph is a multiple of the common denominator of its p(z): the last figure of each line of `five.py` above. For k = 4 that figure is 5, 6, 23, 29, 110 for one to five layers: the very sizes of the graphs built in the part above, so none smaller exists.

*A weaker question with the same answers.* `trees/pairs-lp.py` asks a far smaller linear program that knows only the shares of the types and the joinings between pairs of types, not whole configurations. A "no" from it is a "no" for finite graphs; a "yes" proves nothing by itself. It says no exactly where the full program does, for two, three and four neighbours (`trees/pairs-lp.out`):
@@LINES:trees/pairs-lp.out:k = 4, h = 5,@@
@@LINES:trees/pairs-lp.out:k = 4, h = 6,@@

"""
patch('stops.src.md', [
 ("| 5, 6 | every number of layers | every number tried (to 14 and to 11) |", "| 5 or more | every number of layers | **every number of layers** (though not endlessly many: see below) |"),
 ("**What this does not show.** For which groups the theorem holds beyond the abelian ones", FIVE + "**What this does not show.** For which groups the theorem holds beyond the abelian ones"),
 ("whether finite graphs with five neighbours or more can be packed in every number of layers; a proof of the certificates by hand (they are tables of 28, 52 and 96 numbers);",
  "a proof of the certificates by hand (they are tables of 28, 52 and 96 numbers), or a reason why the numbers r of the part on five neighbours know the bounds for two, three and four;"),
 ("I found none of this section's statements in print (`groups/search-in-print-groups.md`: seven searches and five papers opened); a person who knows the field may know them.",
  "I found none of this section's statements in print (`groups/search-in-print-groups.md`: seven searches and five papers opened; for the part on five neighbours `trees/search-in-print-five.md`: five searches more and three papers opened, with one near paper, Mollard's of 2011, known to me only by its abstract, which speaks of two layers); a person who knows the field may know them."),
])
patch('stops-standing.txt', [
 ("the remark on duality is its own. The words of these two sections",
  "the remark on duality is its own. Sixth report (on the formula for five neighbours or more, from three claims with the proof and four solutions written out, without my programs): it checked the four solutions from the rule alone, made the solution anew from the words for %s further cases and found each to balance in exact arithmetic, went through the proof, and asked for five changes of wording, all made. %s The words of these two sections" % (SIX, SEVENTH)),
 ("its five reports are in `paper/reader/`, word for word.", "its seven reports are in `paper/reader/`, word for word."),
 ("read four times as a referee, and which at a fifth look checked a later finding;", "read four times as a referee, and which at a fifth and a sixth look checked later findings and at a seventh the paper's words on the last;"),
 ("its seven versions are kept", "its eight versions are kept"),
])

# ---- the folds
patch('page/folds.src.md', [
 ("With five lines at each point nothing of the kind stands in the way of any number of layers tried, up to @@N:FIN5MAX@@.",
  "With five lines or more at each point it is otherwise: name any number of layers, and there are finite networks that can be filled in so many (though none in endlessly many). There is a recipe for them, and behind it a run of numbers. Begin 1, 1, 1; for each next number take the last one and take away from it the one before it divided by one less than the number of lines (with four lines: divided by three). A pile needs as many numbers of the run as it has layers and two more, and none of them may be below nothing. With four lines the run is @@N:RUN4@@ and then goes below nothing: seven numbers, five layers. With five lines it is @@N:RUN5@@ and so on, never below nothing. (With three lines the run allows three layers and with two lines two, as it should. For two, three and four lines that agreement is something seen, not proved.)"),
 ("it listed every case anew and found the tables to hold on each, in exact fractions. Another fresh copy,",
  "it listed every case anew and found the tables to hold on each, in exact fractions. At a sixth look it was given the recipe for five lines or more in words, with four worked examples and without Noon's programs: it worked the recipe anew for @@N:SIXTHPAIRS@@ further cases and found the lines counted alike from both ends in every one. Another fresh copy,"),
 ("at a fifth it checked the tables of numbers that limit finite networks with four lines to five layers. The words of the fold",
  "at a fifth it checked the tables of numbers that limit finite networks with four lines to five layers; at a sixth it checked the recipe for five lines or more. The words of the fold"),
 ("and the networks built (`finite-K-H.json`).", "and the networks built (`finite-K-H.json`), and the recipe for five lines or more (`five.py`, `five-configs.py`, `five-build.py`) with networks built by it (`five-graph-K-H.json`)."),
])

# ---- the test
patch('page/shot-crosses.js', [
 ("fo.includes('With five lines at each point nothing of the kind stands in the way of any number of layers tried, up to ' + N.FIN5MAX + '.')",
  "fo.includes('With five lines or more at each point it is otherwise: name any number of layers, and there are finite networks that can be filled in so many (though none in endlessly many)') && fo.includes('With four lines the run is ' + N.RUN4 + ' and then goes below nothing: seven numbers, five layers. With five lines it is ' + N.RUN5 + ' and so on, never below nothing') && N.RUN4 === '1, 1, 1, 2/3, 1/3, 1/9, 0' && fo.includes('take the last one and take away from it the one before it divided by one less than the number of lines (with four lines: divided by three)') && fo.includes('with four worked examples and without Noon\\u2019s programs: it worked the recipe anew for ' + N.SIXTHPAIRS + ' further cases')"),
 ("ff.includes('trees/ has the programs on trees and on finite networks')", "ff.includes('trees/ has the programs on trees and on finite networks') && ff.includes('the recipe for five lines or more (five.py, five-configs.py, five-build.py) with networks built by it (five-graph-K-H.json)')"),
 ("at a fifth it checked the tables of numbers that limit finite networks with four lines to five layers')", "at a fifth it checked the tables of numbers that limit finite networks with four lines to five layers; at a sixth it checked the recipe for five lines or more')"),
])

# ---- the broken copies
patch('page/broken-copies.py', [
 ("      ('five lines are said to have been tried further', 'any number of layers tried, up to 14.', 'any number of layers tried, up to 41.'),\n",
  "      ('the recipe is given to four lines', 'With five lines or more at each point it is otherwise', 'With four lines or more at each point it is otherwise'),\n"
  "      ('a finite network is allowed endlessly many layers', 'though none in endlessly many', 'and some in endlessly many'),\n"
  "      ('the run for four lines gets a wrong number', '1, 1, 1, 2/3, 1/3, 1/9, 0 and then', '1, 1, 1, 2/3, 1/3, 1/6, 0 and then'),\n"
  "      ('the run for five lines gets a wrong number', '1, 1, 1, 3/4, 1/2, 5/16, 3/16 and so on', '1, 1, 1, 3/4, 1/2, 5/16, 3/8 and so on'),\n"
  "      ('seven numbers are made to give six layers', 'seven numbers, five layers', 'seven numbers, six layers'),\n"
  "      ('the rule of the run divides by the number of lines', 'divided by one less than the number of lines (with four lines: divided by three)', 'divided by the number of lines (with four lines: divided by four)'),\n"
  "      ('the referee is said to have had Noon\\'s programs at its sixth look', 'with four worked examples and without Noon’s programs', 'with four worked examples and with Noon’s programs'),\n"
  "      ('the sixth look is given more cases', 'it worked the recipe anew for %s further cases', 'it worked the recipe anew for 91 further cases'),\n" % SIX),
])

# ---- the figures
patch('make-numbers.py', [
 ("pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();",
  "from fractions import Fraction as _F\n"
  "def _run(k_, n_):\n    r_ = [_F(1), _F(1), _F(1)]\n    while len(r_) < n_: r_.append(r_[-1] - r_[-2] / (k_ - 1))\n    return r_\n"
  "for k_, key_ in ((4, 'RUN4'), (5, 'RUN5')):          # the run of numbers as the page prints it: from the program's print-out, held against the recurrence done here\n"
  "    rr_ = open(D + 'trees/five-%d.out' % k_, encoding='utf-8').read().split('\\n')[0].split('= ')[-1].split(); assert rr_[:10] == [str(x) for x in _run(k_, 10)], rr_; N[key_] = ', '.join(rr_[:7])\n"
  "assert _run(4, 9)[6] == 0 and _run(4, 9)[7] < 0 and min(_run(4, 7)) == 0 and all(x > 0 for x in _run(5, 200)) and _run(3, 6)[4] == 0 and _run(3, 6)[5] < 0 and _run(2, 5)[3] == 0 and _run(2, 5)[4] < 0\n"
  "for k_, most_ in ((4, 5), (3, 3), (2, 2)): assert ('the weights are non-negative for piles of at most %d layers' % most_) in open(D + 'trees/five-%d.out' % k_, encoding='utf-8').read()\n"
  "r6 = open(D + 'paper/reader/paper-referee-sixth-report.md', encoding='utf-8').read(); m6 = re.search(r'for (\\d+) further pairs \\(k, h\\)', r6); assert m6 and 'Verdict: Claims 1, 2 and 3 hold.' in r6; N['SIXTHPAIRS'] = m6.group(1)\n"
  "tex_ = open(D + 'paper/crosses.tex', encoding='utf-8').read(); f5_ = {k_: open(D + 'trees/five-%d.out' % k_, encoding='utf-8').read() for k_ in (4, 5, 6)}; fl_ = open(D + 'trees/five-longer.out', encoding='utf-8').read()\n"
  "assert not any(w_ in t_ for t_ in list(f5_.values()) + [fl_] for w_ in ('Traceback', 'Error', 'FAILED'))\n"
  "div_ = {k_: re.findall(r'(?m)^H = \\d+: .*the number of points is a multiple of (\\d+)$', f5_[k_]) for k_ in (4, 5, 6)}          # the paper's three rows of divisors\n"
  "assert ('$D(4,h)=%s$ for $h=1,\\\\dots,5$' % ','.join(div_[4][:5])) in tex_ and ('$D(5,h)=%s$ and $D(6,h)=%s$ for $h=1,\\\\dots,8$' % (','.join(div_[5][:8]), ','.join(div_[6][:8]))) in tex_, div_\n"
  "assert sorted(int(h_) for h_ in re.findall(r'(?m)^H = (\\d+): \\d+ kinds of column; W is non-negative; M\\(P, Q\\) pi\\(P\\) = W\\(P, Q\\) for all', f5_[5] + fl_.split('K = 6:')[0])) == list(range(1, 18)) and 'for $k=5$ up to $h=17$' in tex_\n"
  "fb_ = open(D + 'trees/five-build.out', encoding='utf-8').read(); gb_ = re.findall(r'k = (\\d+), h = (\\d+): .* a graph on (\\d+) points, every point with \\d+ different neighbours \\(connected\\); .*closed neighbourhood: 0', fb_); assert len(gb_) == 6\n"
  "big_ = max((int(n_), k_, h_) for k_, h_, n_ in gb_); assert ('the largest on $%d$ vertices for $k=%s$, $h=%s$' % big_) in tex_ and ('for $%s$ further pairs' % m6.group(1)) in tex_ and [n_ for k_, h_, n_ in gb_ if (k_, h_) == ('5', '3')] == [div_[5][2]]\n"
  "pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();"),
])

# ---- what is copied, and the finishing script
patch('publish-crosses.py', [
 ("'crosses-v5.tex', 'crosses-v6.tex', 'patch-v3.py', 'patch-v4.py', 'patch-v5.py', 'patch-v6.py', 'patch-v7.py',", "'crosses-v5.tex', 'crosses-v6.tex', 'crosses-v7.tex', 'patch-v3.py', 'patch-v4.py', 'patch-v5.py', 'patch-v6.py', 'patch-v7.py', 'patch-v8.py',"),
 ("         'reader/brief-paper-referee-fifth.md', 'reader/paper-referee-fifth-report.md', 'reader/claims-as-sent-for-the-fifth-look.md']\n",
  "         'reader/brief-paper-referee-fifth.md', 'reader/paper-referee-fifth-report.md', 'reader/claims-as-sent-for-the-fifth-look.md',\n"
  "         'reader/brief-paper-referee-sixth.md', 'reader/paper-referee-sixth-report.md', 'reader/claims-as-sent-for-the-sixth-look.md',\n"
  "         'reader/brief-paper-referee-seventh.md', 'reader/paper-referee-seventh-report.md', 'reader/crosses-as-sent-for-the-seventh-look.tex']\n"),
 ("         'finite-3-3.json', 'finite-4-1.json', 'finite-4-2.json', 'finite-4-3.json', 'finite-4-4.json', 'finite-4-5.json', 'finite-5-6.json']\n",
  "         'finite-3-3.json', 'finite-4-1.json', 'finite-4-2.json', 'finite-4-3.json', 'finite-4-4.json', 'finite-4-5.json', 'finite-5-6.json',\n"
  "         'five.py', 'five-2.out', 'five-3.out', 'five-4.out', 'five-5.out', 'five-6.out', 'five-7.out', 'five-longer.out', 'five-configs.py', 'five-configs.out', 'five-build.py', 'five-build.out',\n"
  "         'five-solution-5-3.json', 'five-solution-5-6.json', 'five-solution-5-7.json', 'five-solution-5-8.json', 'five-solution-6-6.json', 'five-solution-7-5.json',\n"
  "         'five-graph-5-3.json', 'five-graph-5-6.json', 'five-graph-5-7.json', 'five-graph-6-6.json', 'five-graph-7-5.json',\n"
  "         'pairs-lp.py', 'pairs-lp.out', 'halfpile.py', 'halfpile.out', 'search-in-print-five.md']\n"),
 ("LIST += ['patch-next.py', 'patch-finite.py', 'page/yonder-sequel-paragraph.txt',", "LIST += ['patch-next.py', 'patch-finite.py', 'patch-five.py', 'page/seventh-look-sentence.txt', 'page/yonder-sequel-paragraph.txt',"),
 ("'paper/reader/paper-referee-fifth-report.md': 'CROSSES-PAPER-REFEREE-FIFTH'}", "'paper/reader/paper-referee-fifth-report.md': 'CROSSES-PAPER-REFEREE-FIFTH', 'paper/reader/paper-referee-sixth-report.md': 'CROSSES-PAPER-REFEREE-SIXTH', 'paper/reader/paper-referee-seventh-report.md': 'CROSSES-PAPER-REFEREE-SEVENTH'}"),
])
patch('finish.sh', [
 ("their print-outs are kept, not made again)'\n",
  "their print-outs are kept, not made again)'\n"
  "nice -n 15 $PY trees/five.py 5 1 14 > $A/five-5.out 2>&1; cmp $A/five-5.out trees/five-5.out; nice -n 15 $PY trees/five.py 4 1 7 > $A/five-4.out 2>&1; cmp $A/five-4.out trees/five-4.out; nice -n 15 $PY trees/five-configs.py 5 6 $A/five-solution-5-6.json > /dev/null; cmp $A/five-solution-5-6.json trees/five-solution-5-6.json; nice -n 15 $PY trees/five-build.py trees/five-solution-5-6.json $A/five-graph-5-6.json > /dev/null; cmp $A/five-graph-5-6.json trees/five-graph-5-6.json; echo '   five neighbours or more: the formula against the game to 14 layers, one solution and one graph, as kept'\n"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
