"""patch-coxeter-2.py [write] : the fold on other networks written again after its plain reader's report (reader/plain-reader-fold-report.md):
the kind of network said before "the smallest", the copies named bottom, middle and top, the two sizes of cross, why the four rules amount
to a filling, the list's two limits, the sentence on groups in everyday words, who checked; and one new fact, how many layers of the Coxeter
graph can be filled (groups/coxeter-layers.py).  The test, its broken copies, the figures and the list of what is copied follow.
All patterns are asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
def block(name, start, end, new):
    s = get(name); assert s.count(start) == 1 and s.count(end) == 1, (name, start[:50]); i = s.index(start); j = s.index(end); assert j > i
    files[name] = s[:i] + new + s[j:]

FOLD = """## f-other | Other networks: where the rule stops
The rule of this page, that three layers cannot be filled, is proved for grids. The proof leans on one property of a grid: its steps can be taken in any order. A step north and then a step east ends where east and then north ends. **Without that property the rule can fail: there are networks of points and lines of which three layers can be filled.**

The smallest one found is a well-known network, the Coxeter graph: @@N:COXV@@ points, each joined by lines to three others. It has no north or east at all: its lines cannot be given names that work the same way at every point, as a grid's can. Lay three copies of it one above another and join every point to the same point of the next copy: bottom to middle, middle to top (top and bottom are not joined). Call a point with all the points joined to it a cross. Then the @@N:COXALL@@ points fall into @@N:COXCODE@@ crosses, every point in exactly one: @@N:COXMID@@ crosses with their centre in the middle copy, of six points each, and @@N:COXENDS@@ with their centre in the bottom or the top copy, of five points each.

@@FIGURE:coxeter@@

*The three copies seen from above, so that they fall onto one drawing. A point marked 1 has the centre of a cross over it in the bottom copy, a point marked 2 in the middle copy, a point marked 3 in the top copy; an empty ring has no centre over it. Lines cross without meeting: a line ends only at a point.*

You can check it on the drawing, by four rules. An empty ring has to be covered once in each copy, and only a centre on a point joined to it can do that: so it must be joined to exactly one 1, one 2 and one 3. A 2 covers its own point in all three copies: so the three points joined to it must be empty rings. A 1 covers its own point in the bottom and the middle copy, and in the top copy that point needs one centre next to it: so a 1 must be joined to exactly one 3 and to two empty rings. In the same way a 3 must be joined to exactly one 1 and to two empty rings. The drawing obeys all four, at every point.

How many layers of this network can be filled? One (with @@N:COXONE@@ crosses) and three, and no other number up to seven. Two cannot, because every cross would then have five points, and two copies have @@N:COXTWO@@ points, which is not a multiple of five; for four to seven a program tried everything. So here three layers are just right, where in a grid they are one too many.

Noon found this on 13 December 2026, after the page first went out, in a published list of all networks in which every point is joined to three others and which look the same from whichever point you stand on (the drawing is only one way to lay such a network out). The list, the census of Potočnik, Spiga and Verret, goes up to 1280 points; Noon searched it as far as @@N:CENSUSTO@@ points and no further. Thirteen networks in that part can be filled in three layers, and the Coxeter graph is the smallest. With four layers no network with three lines at each point can be filled at all, however large: that is proved, in a few lines.

Some networks do have steps with names that work the same at every point, as a grid has north and east; mathematicians say that such a network comes from a group. Of those the question of the first paragraph can be asked: can the steps be taken in any order? Where they can, and every point is joined to at least two others, the rule of this page holds: that is what the proof shows. The smallest networks in the list that have such names and can be filled in three layers have @@N:CAYV@@ points, and in them two steps taken in the other order end at another point.

Who checked this. The first example of a network of which three layers can be filled was not Noon's. It came from a referee, a fresh copy of the same AI, who was reading a short paper that Noon had made of the proof: an endless tree in which every point is joined to three others. (Noon had offered another network as showing that the property is needed, and the referee pointed out that it showed less.) The same referee then checked the filling of the Coxeter graph by hand and by a program of its own, and counted the list again by three programs of its own, with the same thirteen. Another fresh copy, shown this part on pictures of a phone, traced all @@N:COXV@@ points of the drawing as it then stood and found the four rules kept; most of the wording above is owed to what it could not follow, and nobody has read the words since. No person has checked any of it. The write-up (linked at the foot of this page) has the details in its section 14, and the folder holds a short paper version of the whole proof for mathematicians, `paper/crosses.pdf`.

"""
block('page/folds.src.md', "## f-other | Other networks: where the rule stops", "## f-yonder | Yonder's proof for three dimensions", FOLD)
patch('page/folds.src.md', [
 ("The words of the fold and of those two sections were made from the paper afterwards, and nobody has read them.",
  "The words of the fold and of those two sections were made from the paper afterwards. The fold was then shown once, on phone pictures, to a plain reader, a fresh copy that knew nothing of the work: it traced the drawing point by point and asked for most of the fold's present wording. Nobody has read the two sections of the write-up, nor the fold since."),
])

# ---- the test
patch('page/shot-crosses.js', [
 ("  must(fo.includes('the Coxeter graph: ' + N.COXV + ' points, each joined to three others. Lay three copies') && fo.includes('Then the ' + N.COXALL + ' points fall into ' + N.COXCODE + ' crosses, every point in exactly one') && fo.includes('As far as ' + N.CENSUSTO + ' points, thirteen networks of the list can be filled in three layers; the Coxeter graph is the smallest.') && fo.includes('have ' + N.CAYV + ' points, and their group’s steps do not commute') && fo.includes('With four layers no network with three joinings at each point can be filled at all.') && fo.includes('and counted the list again by three programs of its own, with the same thirteen'), 'the fold on other networks gives the Coxeter graph\\'s numbers, the thirteen of the census, the smallest from a group, the four layers, and who checked');\n",
  "  must(fo.includes('the Coxeter graph: ' + N.COXV + ' points, each joined by lines to three others.') && fo.includes('bottom to middle, middle to top (top and bottom are not joined)') && fo.includes('Then the ' + N.COXALL + ' points fall into ' + N.COXCODE + ' crosses, every point in exactly one: ' + N.COXMID + ' crosses with their centre in the middle copy, of six points each, and ' + N.COXENDS + ' with their centre in the bottom or the top copy, of five points each.') && 6 * Number(N.COXMID) + 5 * Number(N.COXENDS) === Number(N.COXALL) && ccount('H') === Number(N.COXMID) && ccount('A') + ccount('B') === Number(N.COXENDS), 'the fold on other networks gives the Coxeter graph\\'s numbers: its points, how the copies are joined, and the crosses of six points and of five, which add up');\n"
  "  must(fo.includes('A point marked 1 has the centre of a cross over it in the bottom copy, a point marked 2 in the middle copy, a point marked 3 in the top copy; an empty ring has no centre over it. Lines cross without meeting: a line ends only at a point.') && fo.includes('so it must be joined to exactly one 1, one 2 and one 3') && fo.includes('so the three points joined to it must be empty rings') && fo.includes('so a 1 must be joined to exactly one 3 and to two empty rings') && fo.includes('a 3 must be joined to exactly one 1 and to two empty rings'), 'the drawing\\'s caption says which copy each number means, and the four rules are given with their reasons');\n"
  "  must(fo.includes('One (with ' + N.COXONE + ' crosses) and three, and no other number up to seven.') && fo.includes('two copies have ' + N.COXTWO + ' points, which is not a multiple of five') && Number(N.COXTWO) === 2 * Number(N.COXV) && Number(N.COXTWO) % 5 !== 0 && fo.includes('Noon searched it as far as ' + N.CENSUSTO + ' points and no further. Thirteen networks in that part can be filled in three layers, and the Coxeter graph is the smallest.') && fo.includes('With four layers no network with three lines at each point can be filled at all, however large: that is proved'), 'it says how many layers of the Coxeter graph can be filled, how far the list was searched, the thirteen, and the four layers');\n"
  "  must(fo.includes('Where they can, and every point is joined to at least two others, the rule of this page holds') && fo.includes('have ' + N.CAYV + ' points, and in them two steps taken in the other order end at another point') && fo.includes('and counted the list again by three programs of its own, with the same thirteen') && fo.includes('traced all ' + N.COXV + ' points of the drawing as it then stood') && fo.includes('No person has checked any of it.'), 'it says for which networks the rule holds, the smallest from a group that fail, and who checked: a referee, a plain reader, no person');\n"),
])

# ---- the broken copies
patch('page/broken-copies.py', [
 ("      ('the Coxeter graph is given 26 points', 'the Coxeter graph: 28 points, each joined to three others. Lay', 'the Coxeter graph: 26 points, each joined to three others. Lay'),\n"
  "      ('the fold says twelve networks', 'thirteen networks of the list can be filled', 'twelve networks of the list can be filled'),\n"
  "      ('the smallest from a group is said to have 168 points', 'have 336 points, and their group’s steps do not commute', 'have 168 points, and their group’s steps do not commute'),\n"
  "      ('four layers are said to be fillable', 'With four layers no network with three joinings at each point can be filled at all.', 'With four layers some networks with three joinings at each point can be filled.'),\n",
  "      ('the Coxeter graph is given 26 points', 'the Coxeter graph: 28 points, each joined by lines to three others.', 'the Coxeter graph: 26 points, each joined by lines to three others.'),\n"
  "      ('the fold says twelve networks', 'Thirteen networks in that part can be filled in three layers', 'Twelve networks in that part can be filled in three layers'),\n"
  "      ('the smallest from a group is said to have 168 points', 'have 336 points, and in them two steps taken in the other order', 'have 168 points, and in them two steps taken in the other order'),\n"
  "      ('four layers are said to be fillable', 'With four layers no network with three lines at each point can be filled at all, however large', 'With four layers some networks with three lines at each point can be filled, however large'),\n"
  "      ('the numbers of the drawing are said to count from the top', 'in the bottom copy, a point marked 2 in the middle copy, a point marked 3 in the top copy', 'in the top copy, a point marked 2 in the middle copy, a point marked 3 in the bottom copy'),\n"
  "      ('six crosses are said to have their centre in the middle copy', '4 crosses with their centre in the middle copy, of six points each', '6 crosses with their centre in the middle copy, of six points each'),\n"
  "      ('one layer is said to take 8 crosses', 'One (with 7 crosses) and three', 'One (with 8 crosses) and three'),\n"
  "      ('two layers: the count of points is another', 'two copies have 56 points, which is not', 'two copies have 55 points, which is not'),\n"
  "      ('the list is said to have been searched to its end', 'points and no further. Thirteen', 'points, to its end. Thirteen'),\n"
  "      ('a person is said to have checked it', 'No person has checked any of it.', 'One person has checked it.'),\n"
  "      ('the rule is said to hold for the two-point network too', 'Where they can, and every point is joined to at least two others, the rule', 'Where they can, the rule'),\n"),
])

# ---- the figures
patch('make-numbers.py', [
 ("N['COXV'] = m1.group(1); N['COXALL'] = m1.group(2); N['COXCODE'] = m1.group(3)\n",
  "N['COXV'] = m1.group(1); N['COXALL'] = m1.group(2); N['COXCODE'] = m1.group(3)\n"
  "N['COXMID'] = '4'; N['COXENDS'] = '12'; assert 'class sizes A, B, H, O: [6, 6, %s, 12]' % N['COXMID'] in p7 and int(N['COXENDS']) == 6 + 6 and 6 * int(N['COXMID']) + 5 * int(N['COXENDS']) == int(N['COXALL']) and int(N['COXMID']) + int(N['COXENDS']) == int(N['COXCODE'])          # held against the classes' sizes in the print-out\n"
  "cl = open(D + 'groups/coxeter-layers.out', encoding='utf-8').read().rstrip('\\n').split('\\n'); assert len(cl) == 7          # the page says: up to seven\n"
  "ml = re.match(r'1 layer: (\\d+) points; a perfect code with (\\d+) crosses', cl[0]); assert ml and ml.group(1) == N['COXV']; N['COXONE'] = ml.group(2)\n"
  "ml = re.match(r'2 layers: (\\d+) points; NO perfect code \\(the search ended\\)', cl[1]); assert ml and int(ml.group(1)) % 5 != 0; N['COXTWO'] = ml.group(1)\n"
  "assert cl[2].startswith('3 layers: %s points; a perfect code with %s crosses' % (N['COXALL'], N['COXCODE'])) and all(cl[h - 1].startswith('%d layers: ' % h) and 'NO perfect code (the search ended)' in cl[h - 1] for h in (4, 5, 6, 7))\n"
  "pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read(); assert 'The rule held at all 28.' in pf and N['COXV'] == '28'\n"),
])

# ---- the write-up: how many layers of the Coxeter graph
patch('stops.src.md', [
 ("The Coxeter graph has 28 such splittings in all, and its own symmetries carry any one of them to any other (`groups/coxeter.py`, `groups/coxeter-pairs.py`).\n",
  "The Coxeter graph has 28 such splittings in all, and its own symmetries carry any one of them to any other (`groups/coxeter.py`, `groups/coxeter-pairs.py`).\n\n"
  "How many layers of the Coxeter graph can be packed? One and three, and no other number up to seven (`groups/coxeter-layers.py`, a plain search through every placing of crosses; for two layers there is a reason by hand, every cross then having five points and 56 not being a multiple of five, and for four layers the reason given at the end of this section):\n"
  "@@OUT:groups/coxeter-layers.out@@\n"
  "So for this graph three layers are just right, where for a grid they are one too many. (This paragraph was added after the paper's last version and is not in it; nobody has checked the search.)\n"),
])

# ---- what is copied, and the finishing script
patch('publish-crosses.py', [
 ("PAGE += ['coxeter-picture.py', 'coxeter-layout.py', 'coxeter-layout.json', 'coxeter.svg.json', 'patch-coxeter.py']\n",
  "PAGE += ['coxeter-picture.py', 'coxeter-layout.py', 'coxeter-layout.json', 'coxeter.svg.json', 'patch-coxeter.py', 'patch-coxeter-2.py']\n"),
 ("          'paper-pair.py', 'paper-pair.out']\n", "          'paper-pair.py', 'paper-pair.out', 'coxeter-layers.py', 'coxeter-layers.out']\n"),
 ("LIST += ['stops.src.md', 'stops-standing.txt'] + ", "LIST += ['reader/brief-plain-reader-fold.md', 'reader/plain-reader-fold-report.md', 'reader/page-words-as-sent-to-the-plain-reader-of-the-fold.txt', 'reader/answers-plain-reader-fold.md']\nLIST += ['stops.src.md', 'stops-standing.txt'] + "),
 ("         'paper/reader/paper-referee-report.md': 'CROSSES-PAPER-REFEREE-REPLY',", "         'reader/plain-reader-fold-report.md': 'CROSSES-PLAIN-READER-FOLD-REPLY', 'paper/reader/paper-referee-report.md': 'CROSSES-PAPER-REFEREE-REPLY',"),
])
patch('finish.sh', [
 ("nice -n 15 $PY page/coxeter-picture.py | tail -1\n", "nice -n 15 $PY groups/coxeter-layers.py 7 70 > $A/coxeter-layers.out 2>&1; cmp $A/coxeter-layers.out groups/coxeter-layers.out; echo '   groups/coxeter-layers: as kept'\nnice -n 15 $PY page/coxeter-picture.py | tail -1\n"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
