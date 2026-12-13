"""patch-finite.py [write] : finite graphs must balance (found after the second release of 13 December 2026; the referee's fifth look): with
exactly four neighbours at every point a finite graph can be packed in five layers at most.  Into the write-up's section 14 (a new part with
the print-outs, the standing, "what this does not show"), the page's fold on other networks (the paragraph on what the number of lines
allows; who checked), the fold on who checked what; the figures, the test, its broken copies, the list of what is copied, the finishing
script.  All patterns are asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

FINITE = """The programs and the proofs agree wherever both speak. So on a tree the number of neighbours forbids nothing from four on.

**Finite graphs must balance: with four neighbours, five layers at most** (found after this section's second form had gone out; the referee's fifth look was on it). A tree has room without end. A finite graph has not: for any two types P and Q, the joinings between points of type P and points of type Q are counted once from each end, and the two counts agree. Call a point's type together with the types of its k neighbours (empty ones too) its *configuration*; the rule says which configurations can occur. Suppose there are numbers φ(P, Q), one for every two different types, with φ(Q, P) = −φ(P, Q), such that at every configuration (P; Q1, …, Qk) that can occur the sum φ(P, Q1) + … + φ(P, Qk) is at least 1. Then there is no finite graph with a perfect packing: summed over all ordered pairs of joined points, φ gives zero (each joining is counted from both ends, with opposite signs) and at the same time at least the number of points. Such a table of numbers is a *certificate*. By the duality of linear programs (the referee's remark) a certificate exists exactly when no shares of the configurations meet the balance; and when shares do meet it, a finite graph can be built from them. So for finite graphs the question is a linear program.

| neighbours at every point | on the endless tree | in a finite graph |
|---|---|---|
| 2 | 1 or 2 layers | 1 or 2 layers |
| 3 | 1, 2 or 3 layers | 1, 2 or 3 layers |
| 4 | every number of layers | **1 to 5 layers, and no more** |
| 5, 6 | every number of layers | every number tried (to 14 and to 11) |

The linear program in floating point (`trees/finite.py`; `trees/finite2.py` for larger cases):
@@OUT:trees/finite.out@@
@@OUT:trees/finite2-k4.out@@
@@OUT:trees/finite2-k5-more.out@@
For four neighbours the "no" is made exact: `trees/finite-exact.py` finds a certificate, rounds it to hundredths and checks every configuration in exact fractions (the certificates are the files `trees/certificate-k4-*.json`). The third line covers every pile of eight layers or more, and layers without end, at once: it uses only the lowest seven layers, with types cut down to the layers 1 to 8 and nothing asked of layer 8 but what every packing obeys.
@@LINES:trees/finite-exact.out:k = 4, the@@
And the "yes" is made a graph: `trees/finite-build.py` takes shares that meet the balance, in exact fractions, makes that many points of each configuration, joins the half-joinings at random until no point is joined to itself or twice to another, and checks the packing at every point (the graphs are the files `trees/finite-K-H.json`):
@@LINES:trees/finite-build.out:a graph on@@
**So a finite graph with exactly four neighbours at every point can be packed in five layers at most, and some are packed in five; the endless tree with four neighbours can be packed in any number.** A square grid rolled up into a ring both ways is such a finite graph; the count of neighbours would allow it five layers, and the theorem of this note allows it two.

*More than finite.* Sum φ over a finite piece F of an infinite graph with a perfect packing: the joinings inside F cancel, so the number of points of F is at most (the largest φ) times (the number of joinings that leave F). A graph whose pieces all have so much boundary is not amenable. So no Cayley graph of an amenable group (an abelian one, a nilpotent one, a solvable one) with four neighbours at every point has a perfect packing of six layers or more.

"""
patch('stops.src.md', [
 ("The programs and the proofs agree wherever both speak. **So the number of neighbours forbids nothing from four on: what forbids three layers in a grid is that its steps commute.**\n\n", FINITE),
 ("any finite graph with four or more neighbours at a point that can be packed in three layers or in more (only trees are shown); and anything about the census beyond 490 points.",
  "a finite graph with four neighbours or more that can be packed in three layers or in more and in which all points are alike (the graphs built here are joined at random); whether finite graphs with five neighbours or more can be packed in every number of layers; a proof of the certificates by hand (they are tables of 28, 52 and 96 numbers); and anything about the census beyond 490 points."),
])
patch('stops-standing.txt', [
 ("which I then went through myself. ", "which I then went through myself. Fifth report (on the finding that finite graphs must balance, from the claims, three certificates and three graphs, without my programs): it listed the configurations anew, twice, and found every certificate to hold on every one in exact arithmetic; it checked the three graphs; its own linear programs agree with the table (exactly up to eight layers); the remark on duality is its own. "),
 ("its four reports are in `paper/reader/`, word for word.", "its five reports are in `paper/reader/`, word for word."),
 ("read four times as a referee;", "read four times as a referee, and which at a fifth look checked a later finding;"),
 ("its six versions are kept", "its seven versions are kept"),
])

# ---- the folds
patch('page/folds.src.md', [
 ("From four lines on, no: an endless tree with four lines or more at each point can be filled in every number of layers. A cell of a square grid has four neighbours in its layer; so it is not the number of neighbours that forbids three layers there, it is that the steps can be taken in any order.",
  "From four lines on it depends on room. An endless tree with four lines or more at each point can be filled in every number of layers. A finite network with exactly four lines at each point can be filled in five layers at most, and some are filled in five: in a finite network the lines between any two kinds of point must be counted alike from both ends, and for six layers or more the counts cannot agree. (That rests on three tables of numbers found by a program and checked in exact fractions by it and by the referee.) With five lines at each point nothing of the kind stands in the way of any number of layers tried, up to @@N:FIN5MAX@@. A cell of a square grid has four neighbours in its layer, and a grid rolled up both ways is a finite network: the number of neighbours would allow it five layers. So what forbids the third layer there is that the steps can be taken in any order."),
 ("and it gave the reason why a tree with four lines or more can be filled in every number of layers. Another fresh copy,",
  "and it gave the reason why a tree with four lines or more can be filled in every number of layers. At a fifth look it was given the three tables of numbers for finite networks and not Noon's programs: it listed every case anew and found the tables to hold on each, in exact fractions. Another fresh copy,"),
 ("At its fourth look it went through the proof that three lines at each point allow three layers at most. The words of the fold",
  "At its fourth look it went through the proof that three lines at each point allow three layers at most; at a fifth it checked the tables of numbers that limit finite networks with four lines to five layers. The words of the fold"),
 ("`trees/` has the programs on trees.", "`trees/` has the programs on trees and on finite networks, with the three tables of numbers (`certificate-k4-*.json`) and the networks built (`finite-K-H.json`)."),
])

# ---- the test
patch('page/shot-crosses.js', [
 ("fo.includes('an endless tree with four lines or more at each point can be filled in every number of layers') && fo.includes('At a fourth look it went through the proof that three lines at each point allow three layers at most and found it right')",
  "fo.includes('An endless tree with four lines or more at each point can be filled in every number of layers. A finite network with exactly four lines at each point can be filled in five layers at most, and some are filled in five') && fo.includes('With five lines at each point nothing of the kind stands in the way of any number of layers tried, up to ' + N.FIN5MAX + '.') && fo.includes('the number of neighbours would allow it five layers') && fo.includes('At a fourth look it went through the proof that three lines at each point allow three layers at most and found it right') && fo.includes('At a fifth look it was given the three tables of numbers for finite networks and not Noon’s programs')"),
 ("ff.includes('trees/ has the programs on trees')", "ff.includes('trees/ has the programs on trees and on finite networks')"),
 ("items[3].includes('counted the census again by three programs of its own. It did not check the census itself. At its fourth look it went through the proof')", "items[3].includes('counted the census again by three programs of its own. It did not check the census itself. At its fourth look it went through the proof') && items[3].includes('at a fifth it checked the tables of numbers that limit finite networks with four lines to five layers')"),
])

# ---- the broken copies
patch('page/broken-copies.py', [
 ("      ('the tree that can always be filled is given three lines', 'an endless tree with four lines or more at each point can be filled in every number of layers', 'an endless tree with three lines or more at each point can be filled in every number of layers'),\n",
  "      ('the tree that can always be filled is given three lines', 'An endless tree with four lines or more at each point can be filled in every number of layers', 'An endless tree with three lines or more at each point can be filled in every number of layers'),\n"
  "      ('finite networks with four lines are given six layers', 'can be filled in five layers at most, and some are filled in five', 'can be filled in six layers at most, and some are filled in six'),\n"
  "      ('five lines are said to have been tried further', 'any number of layers tried, up to 14.', 'any number of layers tried, up to 41.'),\n"
  "      ('the rolled-up grid is allowed three layers by the count', 'the number of neighbours would allow it five layers', 'the number of neighbours would allow it three layers'),\n"
  "      ('the referee is said to have had Noon\\'s programs at its fifth look', 'and not Noon’s programs: it listed every case anew', 'with Noon’s programs: it ran them'),\n"),
])

# ---- the figures
patch('make-numbers.py', [
 ("pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();",
  "fe = open(D + 'trees/finite-exact.out', encoding='utf-8').read().split('\\n'); assert len([l for l in fe if l.startswith('k = 4, the') and 'CERTIFIED: no finite graph' in l]) == 3 and fe[0].startswith('k = 4, the whole pile of 6 layers') and fe[2].startswith('k = 4, the lowest 7 layers of any higher pile')\n"
  "fb = open(D + 'trees/finite-build.out', encoding='utf-8').read(); gb = re.findall(r'a graph on (\\d+) points, every point with (\\d+) different neighbours \\((?:connected|not connected[^)]*)\\); its product with a path of (\\d+): \\d+ points, \\d+ code vertices; points without exactly one code vertex in their closed neighbourhood: 0', fb)\n"
  "assert sorted(int(h) for n_, k_, h in gb if k_ == '4') == [1, 2, 3, 4, 5], gb          # the page says: five layers at most, and some are filled in five\n"
  "f5 = open(D + 'trees/finite2-k5-more.out', encoding='utf-8').read() + open(D + 'trees/finite2-k5.out', encoding='utf-8').read(); ok5 = sorted(int(h) for h in re.findall(r'k = 5, h = (\\d+): [^;]*; a solution', f5)); assert ok5 == list(range(3, max(ok5) + 1)) and 'NO solution' not in f5; N['FIN5MAX'] = str(max(ok5))\n"
  "f4 = open(D + 'trees/finite2-k4.out', encoding='utf-8').read(); assert sorted(int(h) for h in re.findall(r'k = 4, h = (\\d+): [^;]*; a solution', f4)) == [3, 4, 5] and sorted(int(h) for h in re.findall(r'k = 4, h = (\\d+): [^;]*; NO solution', f4)) == list(range(6, 13))\n"
  "r5 = open(D + 'paper/reader/paper-referee-fifth-report.md', encoding='utf-8').read(); assert 'all five claims hold' in r5 and '| (c) lowest 7 layers | 28 | 173 | 31/25 |' in r5 and 'so 7 is the least number that works' in r5\n"
  "pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();"),
])

# ---- the write-up's builder: some lines of a print-out
patch('make-note.py', [
 ("def last(mm):", "def some(mm):\n    lines = [x for x in open(D + mm.group(1), encoding='utf-8').read().rstrip('\\n').split('\\n') if x.startswith(mm.group(2))]; assert lines, mm.group(0)\n    return '\\n'.join('      ' + x for x in lines)\ndef last(mm):"),
 ("t = re.sub(r'@@LAST:([\\w./-]+)@@', last, t)", "t = re.sub(r'@@LAST:([\\w./-]+)@@', last, t); t = re.sub(r'@@LINES:([\\w./-]+):([^@]+)@@', some, t)"),
])

# ---- what is copied, and the finishing script
patch('publish-crosses.py', [
 ("'crosses-v4.tex', 'crosses-v5.tex', 'patch-v3.py', 'patch-v4.py', 'patch-v5.py', 'patch-v6.py',", "'crosses-v4.tex', 'crosses-v5.tex', 'crosses-v6.tex', 'patch-v3.py', 'patch-v4.py', 'patch-v5.py', 'patch-v6.py', 'patch-v7.py',"),
 ("         'reader/brief-paper-referee-fourth.md', 'reader/paper-referee-fourth-report.md', 'reader/crosses-as-sent-for-the-fourth-look.tex']\n",
  "         'reader/brief-paper-referee-fourth.md', 'reader/paper-referee-fourth-report.md', 'reader/crosses-as-sent-for-the-fourth-look.tex',\n"
  "         'reader/brief-paper-referee-fifth.md', 'reader/paper-referee-fifth-report.md', 'reader/claims-as-sent-for-the-fifth-look.md']\n"),
 ("TREES = ['treecode.py', 'treecode.out', 'prefix.py', 'prefix.out', 'run-more.py', 'run-more.out', 'run-more-2.py', 'run-more-2.out']\n",
  "TREES = ['treecode.py', 'treecode.out', 'prefix.py', 'prefix.out', 'run-more.py', 'run-more.out', 'run-more-2.py', 'run-more-2.out',\n"
  "         'finite.py', 'finite.out', 'finite2.py', 'finite2-k4.out', 'finite2-k5.out', 'finite2-k5-more.out', 'finite2-k6.out', 'finite-prefix.py', 'finite-prefix.out', 'finite-exact.py', 'finite-exact.out',\n"
  "         'finite-build.py', 'finite-build.out', 'certificate-k4-h6.json', 'certificate-k4-h7.json', 'certificate-k4-lowest7.json',\n"
  "         'finite-3-3.json', 'finite-4-1.json', 'finite-4-2.json', 'finite-4-3.json', 'finite-4-4.json', 'finite-4-5.json', 'finite-5-6.json']\n"),
 ("LIST += ['patch-next.py', 'page/yonder-sequel-paragraph.txt',", "LIST += ['patch-next.py', 'patch-finite.py', 'page/yonder-sequel-paragraph.txt',"),
 ("'paper/reader/paper-referee-fourth-report.md': 'CROSSES-PAPER-REFEREE-FOURTH'}", "'paper/reader/paper-referee-fourth-report.md': 'CROSSES-PAPER-REFEREE-FOURTH', 'paper/reader/paper-referee-fifth-report.md': 'CROSSES-PAPER-REFEREE-FIFTH'}"),
])
patch('finish.sh', [
 ("echo '   trees: as kept (run-more-2.py, which stops itself by the clock, is not made again)'\n",
  "echo '   trees: as kept (run-more-2.py, which stops itself by the clock, is not made again)'\n"
  "nice -n 15 $PY trees/finite.py 5 8 > $A/finite.out 2>&1; cmp $A/finite.out trees/finite.out; nice -n 15 $PY trees/finite-exact.py 4 > $A/finite-exact.out 2>&1; cmp $A/finite-exact.out trees/finite-exact.out; echo '   finite graphs: the balance and the certificates as kept (finite2.py prints its seconds and finite-build.py draws at random: their print-outs are kept, not made again)'\n"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
