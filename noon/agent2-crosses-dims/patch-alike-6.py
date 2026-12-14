"""patch-alike-6.py [write] : the plain reader's SIXTH look (reader/plain-reader-fold-sixth-report.md) and what came of it.  The reader
counted, from the page's own words, that "only 23, 46 and 34 points come into question" left out sizes below 48 (29 points with four lines
in four layers, 47 with six lines in three).  It was right.  Instead of naming them as not searched, the statement is now made for EVERY
network of the first list: none with four lines or more can be filled in three layers or more.  The count of the layers leaves six cases
(alike/small-cases.py, new); on a prime number of points the network is a ring with fixed jumps, where the page's own rule applies; one
case has no network at all; two were searched.  The referee's twelfth look was on this (paper/reader/paper-referee-twelfth-report.md).
Into the page's fold on other networks (the paragraph in two, written once more; the paragraph on steps with names; who checked), the
fold on who checked what, the write-up's section 14 and its standing, the figures, the test, its broken copies, the list of what is
copied and the finishing script.  All patterns are asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

r12 = open(D + 'paper/reader/paper-referee-twelfth-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-TWELFTH' in r12

OLDPARA = ("The finite networks that Noon's program built for four lines or more are joined by chance, as far as their shares allow. "
           "Is there a finite network with four lines or more at each point that can be filled in three layers or more and that looks the same from whichever point you stand on, as the Coxeter graph does? "
           "(Looking the same from every point decides nothing by itself: the Coxeter graph does and can be filled in three layers; a grid rolled up both ways does and cannot.) "
           "Yes, for every number of lines and of layers for which there is a finite network at all; and even one that comes from a group. "
           "The proof makes it out of any finite network that can be filled: its named steps are as many as the lines at a point, the filling carries over to it, and its points are rearrangements of two copies of the old one's points. "
           "That is why it is enormous. Whether small ones exist is not known. Noon searched two published lists and found none. "
           "The first, the census of Holt and Royle, has every network on fewer than 48 points that looks the same from every point. "
           "By the counts, three layers need a number of points that is a multiple of @@N:DIV43@@ with four lines and of @@N:DIV53@@ with five; "
           "so only its networks on 23, 46 and 34 points come into question (@@N:VT23@@, @@N:VT46@@ and @@N:VT34@@ of them), and none of them can be filled in three layers. "
           "The second, a census of Potočnik, Spiga and Verret, has the networks with four lines on up to 640 points that look the same from every point and from every line, in either direction: "
           "a narrower kind, @@N:AT4N@@ networks. None of them can be filled in three, four or five layers. "
           "Larger networks, networks with more lines, and those of the wider kind from 48 points on were not searched.")
NEW1 = ("The finite networks that Noon's program built for four lines or more are joined by chance, as far as their shares allow. "
        "Is there a finite network with four lines or more at each point that can be filled in three layers or more and that looks the same from whichever point you stand on, as the Coxeter graph does? "
        "Yes, for every number of lines and of layers for which there is a finite network at all; and even one that comes from a group. "
        "(Looking the same from every point decides nothing by itself: the Coxeter graph does and can be filled in three layers; a grid rolled up both ways does and cannot.) "
        "The proof makes the new network out of any finite network that can be filled: its named steps are as many as the lines at a point, the filling carries over to it, "
        "and each of its points stands for one way of rearranging two copies of the old network's points. "
        "There may be as many points as there are such ways, and ten things can already be rearranged in @@N:TENFACT@@ ways. That is why it is enormous.")
NEW2 = ("Whether small ones exist is not known. Two published lists hold none. "
        "The first, the census of Holt and Royle, has every network on fewer than 48 points that looks the same from every point. "
        "None of them with four lines or more can be filled in three layers or more, and the reason has three parts. "
        "In each layer every point is covered exactly once; counting that leaves six cases under 48 points: 23 or 46 points with four lines, 34 with five and 47 with six, in three layers; 29 points with four lines and 41 with five, in four layers. "
        "With 41 points and five lines there is no network at all (it would have 102 and a half lines). "
        "On 23, 29 or 47 points, which are prime numbers, a network that looks the same from every point is a ring in which each point is joined to the points a few fixed jumps on and back; "
        "its steps have names and can be taken in any order, so the rule of this page forbids it. "
        "That leaves 46 points with four lines and 34 with five: @@N:VT46@@ and @@N:VT34@@ networks in the list, and two programs written apart tried each and found no filling. "
        "The second list, a census of Potočnik, Spiga and Verret, has the networks with four lines on up to 640 points that look the same from every point and from every line, in either direction: "
        "a narrower kind, @@N:AT4N@@ networks. None of them can be filled in three, four or five layers (programs tried every one that the count allows), and no finite network with four lines can be filled in more. "
        "Not looked at: networks of the wider kind from 48 points on, where the count first allows @@N:NEXT1@@, @@N:NEXT2@@ and @@N:NEXT3@@ points; and the narrower kind beyond 640 points or with more than four lines.")
STEPS_OLD = ("The Coxeter graph has no such names (the list marks it so), though it looks the same from every point. "
             "The smallest networks in that list, the one of networks with three lines, that have such names and can be filled in three layers have @@N:CAYV@@ points, and in them two steps taken in the other order end at another point.")
STEPS_NEW = ("The Coxeter graph has no such names, though it looks the same from every point (the list of networks with three lines marks it so). "
             "The smallest networks in that list that have such names and can be filled in three layers have @@N:CAYV@@ points, and in them two steps taken in the other order end at another point.")
patch('page/folds.src.md', [
 (OLDPARA, NEW1 + "\n\n" + NEW2), (STEPS_OLD, STEPS_NEW),
 ("At a tenth look it went through the proof that such networks exist (finite ones that look the same from every point and can be filled) and found it right, and it searched the two published lists again by programs of its own and found none either.",
  "At a tenth look it went through the proof that such networks exist (finite ones with four lines or more that look the same from every point and can be filled) and found it right, and it searched the two published lists again by programs of its own and found none either. "
  "At a twelfth look it checked the reason why the first list holds none: @@TWELFTH-FOLD@@"),
 ("A few words were changed once more after its fourth look, and the paragraph on networks that look the same from every point was written again after its fifth; those words nobody has read.",
  "A few words were changed once more after its fourth look. The paragraph on networks that look the same from every point was written again after its fifth look; at a sixth it counted, from the paragraph's own words, "
  "that the first list could hold sizes that the paragraph did not name, and it was right: the two paragraphs as they now stand cover every size. Those last words nobody has read."),
 ("a fresh copy that knew nothing of the work, five times:", "a fresh copy that knew nothing of the work, six times:"),
 ("the fifth time it read the paragraph on networks that look the same from every point, which was written again after it; each time it asked for changes, which were made.",
  "the fifth time it read the paragraph on networks that look the same from every point, which was written again after it; the sixth time it counted that this paragraph left out sizes that the first list could hold, after which the statement was made for every size; each time it asked for changes, which were made."),
 ("at an eleventh it read the paper's words on that.", "at an eleventh it read the paper's words on that; at a twelfth it checked the reason why the first list holds none."),
])

# ---- the write-up
patch('stops.src.md', [
 ("*All vertex-transitive graphs on fewer than 48 points* (the list of Holt and Royle; vertex-transitive: all points alike). By the divisor of the part above only 23 and 46 points (four neighbours) and 34 points (five neighbours) can have three layers. "
  "Two searches written apart, an exact cover search and a mixed-integer program, agree on every graph: none; and among the cubic graphs on 28 points they find exactly the Coxeter graph (`alike/vt-search.py`):\n",
  "*All vertex-transitive graphs on fewer than 48 points* (the list of Holt and Royle; vertex-transitive: all points alike). **None of them with four neighbours or more can be packed in three layers or more.** "
  "(An earlier form of this paragraph spoke of four and five neighbours and of three layers only. The plain reader of the page counted at its sixth look that this left out 29 points and 47; the referee's twelfth look was on what follows.) "
  "Count each layer: if c_i points have a centre over them in layer i, then (k + 1)c_i + c_{i−1} + c_{i+1} = n, the number of points, with c_0 = c_{h+1} = 0, since every point of the layer is covered once. "
  "No c_i inside the pile is 0 (its two neighbours would have to add up to n, and each is at most n/(k + 1)), so c_1 gives all the others in turn and the first 0 ends the pile. "
  "Run from every c_1, for every n up to 47 and every k from 4 on, this leaves six cases with three layers or more (`alike/small-cases.py`; up to 120 points in `alike/small-cases-120.out`):\n"
  "@@OUT:alike/small-cases.out@@\n"
  "A graph with all points alike on a prime number p of points is a circulant: its symmetries carry any point to any other, so their number is a multiple of p and one of them has order p; "
  "it turns all p points in one ring, and with the points numbered along that ring x is joined to y exactly when x + 1 is joined to y + 1. A circulant is the Cayley graph of an abelian group, and this write-up's theorem forbids it. "
  "For 46 and 34 points two searches written apart, an exact cover search and a mixed-integer program, agree on every graph: none (nor among the five graphs on 23 points, as the theorem says); "
  "and among the cubic graphs on 28 points they find exactly the Coxeter graph (`alike/vt-search.py`):\n"),
 ("None can be packed in three, four or five layers. The exact test rules out all but two (`alike/at4-exact.py`):",
  "None can be packed in three layers or more. Six or more are out for every finite graph with four neighbours (the part on finite graphs above); for three, four and five the exact test rules out all but two (`alike/at4-exact.py`):"),
 ("(the proof above gives enormous ones, and the two lists searched hold none)",
  "(the proof above gives enormous ones; there is none on fewer than 48 points and none in the second list; from 48 points on the count of the layers first allows @@N48@@ points, `alike/small-cases-120.out`)"),
])
patch('stops-standing.txt', [
 ("at a tenth one finding more, at an eleventh the paper's words on it; its eleven reports are in", "at a tenth one finding more, at an eleventh the paper's words on it, at a twelfth one statement more; its twelve reports are in"),
 ("and three letters. The words of these two sections", "and three letters. Twelfth report (on the statement that no graph of the first list with four neighbours or more can be packed in three layers or more): @@TWELFTH-STANDING@@ The words of these two sections"),
])

# ---- the figures
patch('make-numbers.py', [
 ("r5f_ = open(D + 'reader/plain-reader-fold-fifth-report.md', encoding='utf-8').read()",
  "sc_ = al_('small-cases.out').rstrip('\\n').split('\\n'); sc2_ = al_('small-cases-120.out').split('\\n')          # the count of the layers: six cases up to 47 points, all settled\n"
  "assert sc_[0].endswith('cases with three layers or more that pass the count: 6') and sc_[-2] == 'cases not settled: 0' and sc_[-1].startswith('SO: no graph on at most 47 points') and len(sc_) == 9\n"
  "trip_ = sorted((int(a_), int(b_), int(c_)) for a_, b_, c_ in re.findall(r'n = +(\\d+), k = (\\d+), h = (\\d+):', '\\n'.join(sc_))); assert trip_ == [(23, 4, 3), (29, 4, 4), (34, 5, 3), (41, 5, 4), (46, 4, 3), (47, 6, 3)], trip_\n"
  "assert sum('is a prime' in l_ for l_ in sc_) == 3 and sum('n k is odd' in l_ for l_ in sc_) == 1 and sum('searched: none' in l_ for l_ in sc_) == 2 and 41 * 5 == 2 * 102 + 1\n"
  "nx_ = [re.search(r'n = +(\\d+),', l_).group(1) for l_ in sc2_ if 'NOT SETTLED' in l_]; N['NEXT1'], N['NEXT2'], N['NEXT3'] = nx_[:3]; assert all(int(x_) > 47 for x_ in nx_) and [l_.split(';')[0] for l_ in sc2_[1:7]] == [l_.split(';')[0] for l_ in sc_[1:7]]\n"
  "import math as math_; N['TENFACT'] = '{:,}'.format(math_.factorial(10))\n"
  "for s_ in ('$(|V(X)|,k,h)=(23,4,3)$, $(46,4,3)$, $(34,5,3)$, $(47,6,3)$, $(29,4,4)$ and $(41,5,4)$', 'of degree at least $4$ on fewer than $48$ vertices and no $h\\\\ge3$', \"(ninth version, after a referee's twelve reports)\"): assert s_ in tex_, s_\n"
  "r12_ = open(D + 'paper/reader/paper-referee-twelfth-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-TWELFTH' in r12_; r6f_ = open(D + 'reader/plain-reader-fold-sixth-report.md', encoding='utf-8').read(); assert 'leaves out two sizes below 48' in r6f_\n"
  "r5f_ = open(D + 'reader/plain-reader-fold-fifth-report.md', encoding='utf-8').read()"),
 ("\"(ninth version, after a referee's eleven reports)\" in tex_\n", "\"(ninth version, after a referee's twelve reports)\" in tex_\n"),
])

# ---- the test
patch('page/shot-crosses.js', [
 ("fo.includes('Whether small ones exist is not known. Noon searched two published lists and found none.') && fo.includes('has every network on fewer than 48 points that looks the same from every point. By the counts, three layers need a number of points that is a multiple of ' + N.DIV43 + ' with four lines and of ' + N.DIV53 + ' with five; so only its networks on 23, 46 and 34 points come into question (' + N.VT23 + ', ' + N.VT46 + ' and ' + N.VT34 + ' of them), and none of them can be filled in three layers.') && Number(N.DIV43) === 23 && Number(N.DIV53) === 34 && fo.includes('has the networks with four lines on up to 640 points that look the same from every point and from every line, in either direction: a narrower kind, ' + N.AT4N + ' networks. None of them can be filled in three, four or five layers.') && fo.includes('The Coxeter graph has no such names (the list marks it so), though it looks the same from every point.')",
  "fo.includes('Whether small ones exist is not known. Two published lists hold none.') && fo.includes('has every network on fewer than 48 points that looks the same from every point. None of them with four lines or more can be filled in three layers or more, and the reason has three parts.') && fo.includes('counting that leaves six cases under 48 points: 23 or 46 points with four lines, 34 with five and 47 with six, in three layers; 29 points with four lines and 41 with five, in four layers.') && Number(N.DIV43) === 23 && 2 * Number(N.DIV43) === 46 && Number(N.DIV53) === 34 && fo.includes('With 41 points and five lines there is no network at all (it would have 102 and a half lines).') && 41 * 5 === 2 * 102 + 1 && fo.includes('On 23, 29 or 47 points, which are prime numbers, a network that looks the same from every point is a ring in which each point is joined to the points a few fixed jumps on and back; its steps have names and can be taken in any order, so the rule of this page forbids it.') && [23, 29, 47].every(q => [2, 3, 5].every(d => q % d !== 0)) && fo.includes('That leaves 46 points with four lines and 34 with five: ' + N.VT46 + ' and ' + N.VT34 + ' networks in the list, and two programs written apart tried each and found no filling.') && fo.includes('has the networks with four lines on up to 640 points that look the same from every point and from every line, in either direction: a narrower kind, ' + N.AT4N + ' networks. None of them can be filled in three, four or five layers (programs tried every one that the count allows), and no finite network with four lines can be filled in more.') && fo.includes('where the count first allows ' + N.NEXT1 + ', ' + N.NEXT2 + ' and ' + N.NEXT3 + ' points') && fo.includes('ten things can already be rearranged in ' + N.TENFACT + ' ways') && N.TENFACT === '3,628,800' && fo.includes('The Coxeter graph has no such names, though it looks the same from every point (the list of networks with three lines marks it so).') && fo.includes('At a twelfth look it checked the reason why the first list holds none')"),
 ("fo.includes('At a tenth look it went through the proof that such networks exist (finite ones that look the same from every point and can be filled) and found it right,", "fo.includes('At a tenth look it went through the proof that such networks exist (finite ones with four lines or more that look the same from every point and can be filled) and found it right,"),
 ("fo.includes('A few words were changed once more after its fourth look, and the paragraph on networks that look the same from every point was written again after its fifth; those words nobody has read.')",
  "fo.includes('at a sixth it counted, from the paragraph\\u2019s own words, that the first list could hold sizes that the paragraph did not name, and it was right: the two paragraphs as they now stand cover every size. Those last words nobody has read.')"),
 ("at an eleventh it read the paper\\u2019s words on that') && items[3].includes('a fresh copy that knew nothing of the work, five times:')", "at an eleventh it read the paper\\u2019s words on that; at a twelfth it checked the reason why the first list holds none.') && items[3].includes('a fresh copy that knew nothing of the work, six times:') && items[3].includes('the sixth time it counted that this paragraph left out sizes that the first list could hold, after which the statement was made for every size')"),
])

# ---- the broken copies
patch('page/broken-copies.py', [
 ("      ('small ones are said not to exist', 'Whether small ones exist is not known.', 'Small ones do not exist.'),",
  "      ('small ones are said not to exist', 'Whether small ones exist is not known.', 'Small ones do not exist.'),\n"
  "      ('the first list is said to hold one', 'None of them with four lines or more can be filled in three layers or more, and the reason', 'One of them with four lines can be filled in three layers, and the reason'),\n"
  "      ('a size that is no prime is called one', 'On 23, 29 or 47 points, which are prime numbers', 'On 23, 29 or 46 points, which are prime numbers'),\n"
  "      ('the sizes left for the search are changed', 'That leaves 46 points with four lines and 34 with five', 'That leaves 46 points with four lines and 29 with five'),"),
])

# ---- what is copied, and the finishing script
patch('publish-crosses.py', [
 ("'patch-alike-4.py', 'patch-alike-5.py',", "'patch-alike-4.py', 'patch-alike-5.py', 'patch-alike-6.py', 'alike/small-cases.py', 'alike/small-cases.out', 'alike/small-cases-120.out', 'reader/brief-plain-reader-fold-sixth.md', 'reader/plain-reader-fold-sixth-report.md',"),
 ("'reader/crosses-as-sent-for-the-eleventh-look.tex']\n", "'reader/crosses-as-sent-for-the-eleventh-look.tex',\n         'reader/brief-paper-referee-twelfth.md', 'reader/paper-referee-twelfth-report.md', 'reader/crosses-as-sent-for-the-twelfth-look.tex']\n"),
 ("'reader/plain-reader-fold-fifth-report.md': 'CROSSES-PLAIN-READER-FOLD-FIFTH-REPLY',", "'reader/plain-reader-fold-fifth-report.md': 'CROSSES-PLAIN-READER-FOLD-FIFTH-REPLY', 'reader/plain-reader-fold-sixth-report.md': 'CROSSES-PLAIN-READER-FOLD-SIXTH-REPLY',"),
 ("'paper/reader/paper-referee-eleventh-report.md': 'CROSSES-PAPER-REFEREE-ELEVENTH'}", "'paper/reader/paper-referee-eleventh-report.md': 'CROSSES-PAPER-REFEREE-ELEVENTH', 'paper/reader/paper-referee-twelfth-report.md': 'CROSSES-PAPER-REFEREE-TWELFTH'}"),
])
patch('finish.sh', [
 ("echo '   networks with all points alike: the pair shares as kept (the searches of the two lists need the lists, which are not in the folder: their print-outs are kept)'\n",
  "echo '   networks with all points alike: the pair shares as kept (the searches of the two lists need the lists, which are not in the folder: their print-outs are kept)'\n"
  "nice -n 15 $PY alike/small-cases.py 47 > $A/small-cases.out 2>&1; cmp $A/small-cases.out alike/small-cases.out; nice -n 15 $PY alike/small-cases.py 120 > $A/small-cases-120.out 2>&1; cmp $A/small-cases-120.out alike/small-cases-120.out; echo '   the count of the layers up to 47 points and up to 120: as kept'\n"),
])

# ---- the sentences that wait for the referee's twelfth report (filled in below from what it says)
import re
assert 'The new statement holds and I would sign the paragraph as it stands' in r12 and 'it closes for exactly your six triples' in r12 and 'Step (3): right as stated and proved' in r12 and 'Nothing goes wrong for graphs that are not connected' in r12
TW_FOLD = 'its own program found the same six cases, and it found each of the three parts right.'
TW_STANDING = ('the count of the layers right and complete for every number of layers; the same six cases by a program of its own, and they are the cases in which the divisor of the part on five neighbours divides the number of points; '
               'the argument for a prime number of points right as stated, for graphs that are not connected too; two clauses added to the paper and one letter changed at its word.')
nx = [re.search(r'n = +(\d+),', l).group(1) for l in open(D + 'alike/small-cases-120.out', encoding='utf-8').read().split('\n') if 'NOT SETTLED' in l]; N48 = '%s, %s and %s' % tuple(nx[:3])
assert TW_FOLD and TW_STANDING and N48, 'the sentences on the twelfth look are not written yet'
for name in ('page/folds.src.md', 'stops.src.md', 'stops-standing.txt'):
    files[name] = files[name].replace('@@TWELFTH-FOLD@@', TW_FOLD).replace('@@TWELFTH-STANDING@@', TW_STANDING).replace('@@N48@@', N48); assert '@@TWELFTH' not in files[name] and '@@N48@@' not in files[name]

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
