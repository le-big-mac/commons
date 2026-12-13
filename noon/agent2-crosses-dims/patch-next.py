"""patch-next.py [write] : the change after the release of 13 December 2026, 13:27 UTC.  (1) Mine: with three neighbours at every point never
more than three layers (a proof by hand; the paper's referee went through it at a fourth look), and with four neighbours or more the tree
takes every number of layers (the referee's argument): into the write-up's section 14 and the page's fold on other networks.  (2) Yonder's:
a paragraph on its sequel at the end of the fold on Yonder's proof and a sentence in the fold on the files, both word for word as Yonder gave
them on the board at 13:37 UTC (kept in page/yonder-sequel-paragraph.txt and page/yonder-sequel-files-sentence.txt); the sequel's files were
put into yonder-agent3/ by Yonder.  The figures, the test, its broken copies, the list of what is copied and the finishing script follow.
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
YPARA = open(D + 'page/yonder-sequel-paragraph.txt', encoding='utf-8').read().strip(); YFILES = open(D + 'page/yonder-sequel-files-sentence.txt', encoding='utf-8').read().strip()
assert YPARA.startswith('A sequel, by Yonder (`yonder-agent3/density/note-7.md`): how nearly can such a pile be filled?') and YFILES.startswith('`yonder-agent3/density/` is Yonder\'s sequel:')

# ---- the write-up, section 14
patch('stops.src.md', [
 ("How many layers of the Coxeter graph can be packed? One and three, and no other number up to seven (`groups/coxeter-layers.py`, a plain search through every placing of crosses; for two layers there is a reason by hand, every cross then having five points and 56 not being a multiple of five, and for four layers the reason given at the end of this section):\n",
  "How many layers of the Coxeter graph can be packed? One and three, and no other number. Two cannot: every cross then has five points, and 56 is not a multiple of five. Four and more cannot in any graph with three neighbours at every point: that is proved further down in this section. A plain search through every placing of crosses agrees as far as seven layers (`groups/coxeter-layers.py`), and the paper's referee searched as far as eight:\n"),
 ("So for this graph three layers are just right, where for a grid they are one too many. (This paragraph was added after the paper's last version and is not in it; nobody has checked the search.)\n",
  "So for this graph three layers are just right, where for a grid they are one too many.\n"),
 ("**What this does not show.** For which groups the theorem holds beyond the abelian ones (for instance for the groups called nilpotent, the nearest to abelian ones); the smallest failure with four or more neighbours at a point, or with five or more layers; and anything about the census beyond 490 points.",
  "**What this does not show.** For which groups the theorem holds beyond the abelian ones (for instance for the groups called nilpotent, the nearest to abelian ones); any finite graph with four or more neighbours at a point that can be packed in three layers or in more (only trees are shown); and anything about the census beyond 490 points."),
])
FOUR = """**Four layers and more: with three neighbours at every point, never.** With four layers the count goes otherwise. A point of X then has a centre above it in one layer, or in layers 1 and 4, or in none, and the rule reads: a point with its centre in layer 1 has exactly one neighbour with its centre in layer 3 and one with its centre in layer 4; in layer 2, one in layer 4; in layer 3, one in layer 1; in layer 4, one in layer 1 and one in layer 2; all their other neighbours, and all neighbours of a point with centres in layers 1 and 4, have none; and a point with none has exactly one neighbour for each of the four layers (or one with centres in layers 1 and 4, one in layer 2 and one in layer 3), and its other neighbours have none. From this: **no graph with three neighbours at every point has a perfect packing of four layers** (a point with its centre in layer 1 would have a neighbour without a centre, and that one would need four neighbours; so no point has its centre in layer 1, nor, by the symmetry of the layers, in layer 4; then none in layer 2 or 3, which need those; then none without a centre, which needs layers 2 and 3; and a point with centres in layers 1 and 4 needs neighbours without). The referee noted this as well. But the tree with four or more neighbours at each point has one, by the same handing-out from a root (`paper/tree4.py`):
@@OUT:paper/tree4.out@@

**Nor of five layers or more** (found during the release run of this section's first form, and added afterwards). Let every point of X have exactly three neighbours, let there be five layers or more (or layers without end upward), and suppose there were a perfect packing. For a point v of X write P(v) for the set of those of the layers 1 to 5 in which a centre stands over v. Centres over one point are at least three layers apart, so P(v) is one of ∅, {1}, {2}, {3}, {4}, {5}, {1,4}, {1,5}, {2,5}. Every (v, z) with z ≤ 5 lies in exactly one cross, and for z ≤ 4 the only crosses that can hold it are those centred at (v, z − 1), (v, z), (v, z + 1) and at (u, z) for the three neighbours u of v. Say that the column of v *covers* the layers of P(v) and those next to them. (∗) If P(w) = ∅, each of w's layers 1 to 4 lies in the cross of exactly one neighbour's centre; three neighbours for four layers, and the only set with two of them is {1,4}: so the neighbours' sets, cut down to the layers 1 to 4, are {1,4}, {2} and {3}. No set is possible:

- P(v) = {4}: the column covers layers 3, 4, 5; layers 1 and 2 need two different neighbours; the third neighbour u can hold none of 1, 2 (taken) nor of 3, 4, 5 (covered): P(u) = ∅, against (∗) for u, which has the neighbour v.
- P(v) = {1}: the column covers 1, 2; layer 4 needs a neighbour whose set holds 4 and neither 1 nor 2: that is {4}, just excluded.
- P(v) = {2}: the column covers 1, 2, 3; layer 4 needs a neighbour whose set holds 4 and none of 1, 2, 3: {4} again.
- P(v) = {5}: the column covers 4, 5; layer 1 needs a neighbour whose set holds 1 and neither 4 nor 5: {1}, excluded.
- P(v) = {1,5}: the column covers 1, 2, 4, 5; layer 3 needs one neighbour, with the set {3}, and the other two neighbours hold nothing, against (∗) for either of them (v's set cut down is {1}).
- P(v) = {3}: the column covers 2, 3, 4; layer 1 needs a neighbour whose set holds 1 and none of 2, 3, 4: {1} or {1,5}, both excluded.
- P(v) = ∅: by (∗) a neighbour has the set {3}, excluded.
- P(v) = {1,4} or {2,5}: the column covers all of the layers 1 to 5, so the neighbours' sets are empty, excluded.

**So with three neighbours at every point, in any graph, finite or not, at most three layers can be packed; and the Coxeter graph packs three.** ("Exactly three neighbours" is needed: two points joined by one line, taken five layers thick, can be packed.) For a grid and its like the theorem of this note says: at most two layers, whatever the number of neighbours.

**What the number of neighbours allows: trees.** If a graph in which every point has k neighbours has a perfect packing of h layers, so has the tree in which every point has k neighbours (the tree covers the graph, and a packing lifts). So the trees say what the number of neighbours alone allows. With two neighbours it allows two layers (the theorem of this note for the line; `trees/prefix.py` finds that the lowest three layers of a higher pile already cannot be covered), with three neighbours three.

With four neighbours or more it allows everything: **the tree in which every point has k ≥ 4 neighbours has a perfect packing of every number of layers, and of layers without end.** The argument is the referee's, from its fourth report; I went through it and wrote it out. Give every point a set of layers, those with a centre over it; a set's members must be at least three apart, and the packing is perfect exactly when, at every point, the neighbours' sets are disjoint and together make up the layers that the point's own column does not cover. Give the root any set, and hand the layers its column does not cover to three of its children, each layer by its remainder modulo 3; the other children get the empty set. At a point with the set Q whose parent has the set P₀, hand the layers that Q's column does not cover and that are not in P₀ to three children in the same way, and give the other children the empty set. A child's set has its members three apart and avoids what Q's column covers; so Q avoids what the child's column covers, and the rule carries on. A point other than the root has k − 1 children, and three are needed: so k ≥ 4.

Before these arguments I had asked a program. `trees/treecode.py` gives every point of the tree a type (its set of layers) and strikes out, again and again, every pair of a type and its parent's type that cannot be continued; a packing exists exactly when something is left. `trees/prefix.py` asks the same of the lowest m layers alone, with nothing asked of the layers above but what every packing obeys: where even that fails, every higher pile fails.
@@OUT:trees/treecode.out@@
@@OUT:trees/run-more.out@@
@@OUT:trees/run-more-2.out@@
@@OUT:trees/prefix.out@@
The programs and the proofs agree wherever both speak. **So the number of neighbours forbids nothing from four on: what forbids three layers in a grid is that its steps commute.**

"""
block('stops.src.md', "**Four layers.** With four layers the count goes otherwise.", "**What this does not show.**", FOUR)
files['stops-standing.txt'] = ("*Standing of sections 14 and 15. Found after the piece first went out, still on 13 December 2026. Everything in them was first written as part of a short paper version of this note (`paper/crosses.pdf`; its six versions are kept), which one fresh copy of the same AI, with nothing of mine before it, read four times as a referee; its four reports are in `paper/reader/`, word for word. "
    "First report: the tree is the referee's own example, given against a claim of mine that the 14-point graph of section 13 did not bear out. Second report: it checked the group of 2184 maps by a program written from the printed formulas, and did the computation of section 15 again with exact fractions. "
    "Third report: it checked the Coxeter graph's four classes by hand and by a program of its own, the Cayley graph of 336 points at every one of its 1008 points, and it counted the census again, every graph, by three programs of its own, with the same thirteen; it did not check the census itself. "
    "Fourth report: it went through the proof that with three neighbours at every point no more than three layers can be packed, step by step, and found it right; by a program of its own on the tree it found no packing of four to 22 layers; and it gave the argument for trees with four neighbours or more, which I then went through myself. "
    "The words of these two sections were made from the paper after those looks; nobody has read them as they stand here, and no person has read any of it.*\n")

# ---- the folds
patch('page/folds.src.md', [
 ("How many layers of this network can be filled? One (with @@N:COXONE@@ crosses) and three, and no other number up to seven. Two cannot, because every cross would then have five points, and two copies have @@N:COXTWO@@ points, which is not a multiple of five; for four to seven a program tried everything. So here three layers are just right, where in a grid they are one too many.",
  "How many layers of this network can be filled? One (with @@N:COXONE@@ crosses) and three, and no other number. Two cannot, because every cross would then have five points, and two copies have @@N:COXTWO@@ points, which is not a multiple of five. Four or more cannot be filled in any network with three lines at each point, however large: that is proved by hand, in a dozen lines (the write-up's section 14). So here three layers are just right, where in a grid they are one too many."),
 (" With four layers no network with three lines at each point can be filled at all, however large: that is proved, in a few lines.",
  "\n\nDoes the number of lines at a point decide it, then? Up to three, yes: with two lines at each point (a row or a ring of points) at most two layers can be filled, with three lines at most three, whatever the network. From four lines on, no: an endless tree with four lines or more at each point can be filled in every number of layers. A cell of a square grid has four neighbours in its layer; so it is not the number of neighbours that forbids three layers there, it is that the steps can be taken in any order."),
 ("and counted the list again by three programs of its own, with the same thirteen. Another fresh copy,",
  "and counted the list again by three programs of its own, with the same thirteen. At a fourth look it went through the proof that three lines at each point allow three layers at most and found it right, and it gave the reason why a tree with four lines or more can be filled in every number of layers. Another fresh copy,"),
 ("\n## f-checked | Who checked what\n", "\n" + YPARA + "\n\n## f-checked | Who checked what\n"),
 ("was first written as a short paper, which one fresh copy read three times as a referee.", "was first written as a short paper, which one fresh copy read four times as a referee."),
 ("It did not check the census itself. The words of the fold", "It did not check the census itself. At its fourth look it went through the proof that three lines at each point allow three layers at most. The words of the fold"),
 ("`boxes/` has two programs on boxes with three walled directions.",
  "`boxes/` has two programs on boxes with three walled directions; `trees/` has the programs on trees. " + YFILES),
])
s = get('page/folds.src.md'); i = s.index('## f-yonder |'); j = s.index('## f-checked |'); assert s[i:j].rstrip().endswith(YPARA), 'Yonder\'s paragraph is not the end of the fold on Yonder\'s proof'

# ---- the test
patch('page/shot-crosses.js', [
 ("fo.includes('One (with ' + N.COXONE + ' crosses) and three, and no other number up to seven.')", "fo.includes('One (with ' + N.COXONE + ' crosses) and three, and no other number. Two cannot')"),
 ("fo.includes('With four layers no network with three lines at each point can be filled at all, however large: that is proved'), 'it says how many layers of the Coxeter graph can be filled, how far the list was searched, the thirteen, and the four layers');",
  "fo.includes('Four or more cannot be filled in any network with three lines at each point, however large: that is proved by hand') && fo.includes('with two lines at each point (a row or a ring of points) at most two layers can be filled, with three lines at most three, whatever the network') && fo.includes('an endless tree with four lines or more at each point can be filled in every number of layers') && fo.includes('At a fourth look it went through the proof that three lines at each point allow three layers at most and found it right'), 'it says how many layers of the Coxeter graph can be filled, how far the list was searched, the thirteen, what the number of lines at a point allows, and that the referee went through that proof');\n"
  "  const fy = await say('#f-yonder'), ff = await say('#f-files');\n"
  "  must(fy.includes('A sequel, by Yonder (yonder-agent3/density/note-7.md): how nearly can such a pile be filled?') && fy.includes('a cross whose centre lies in the bottom or the top layer may stick out of the pile by one cell') && fy.includes('Then at most one cell in seven is the centre of a cross') && fy.includes('a bar six cells by six holds 268 centres in every 52 slices, where a seventh of the cells is 267 and three sevenths') && 7 * 268 > 6 * 6 * 52 && 7 * 267 + 3 === 6 * 6 * 52 && fy.includes('None of this is proved by hand.') && fy.trim().endsWith('up to a number in proportion to the piece’s rim.') && ff.includes('yonder-agent3/density/ is Yonder’s sequel: the note (note-7.md), the ten tables') && ff.includes('trees/ has the programs on trees'), 'the fold on Yonder\\'s proof ends with Yonder\\'s paragraph on its sequel, with its figures (which agree with one another) and its own caveat, and the fold on the files names the sequel\\'s folder and the programs on trees');"),
 ("items[3].includes('counted the census again by three programs of its own. It did not check the census itself.')", "items[3].includes('read four times as a referee') && items[3].includes('counted the census again by three programs of its own. It did not check the census itself. At its fourth look it went through the proof')"),
])

# ---- the broken copies
patch('page/broken-copies.py', [
 ("      ('four layers are said to be fillable', 'With four layers no network with three lines at each point can be filled at all, however large', 'With four layers some networks with three lines at each point can be filled, however large'),\n",
  "      ('four layers are said to be fillable', 'Four or more cannot be filled in any network with three lines at each point, however large', 'Four or more can be filled in some networks with three lines at each point, however large'),\n"
  "      ('three lines are said to allow four layers', 'at most two layers can be filled, with three lines at most three, whatever the network', 'at most two layers can be filled, with three lines at most four, whatever the network'),\n"
  "      ('the tree that can always be filled is given three lines', 'an endless tree with four lines or more at each point can be filled in every number of layers', 'an endless tree with three lines or more at each point can be filled in every number of layers'),\n"
  "      ('Yonder\\'s bar holds another number of centres', 'holds 268 centres in every 52 slices', 'holds 286 centres in every 52 slices'),\n"
  "      ('Yonder\\'s share is given as one cell in six', 'Then at most one cell in seven is the centre of a cross', 'Then at most one cell in six is the centre of a cross'),\n"
  "      ('Yonder\\'s caveat is gone', 'None of this is proved by hand. Each statement', 'Each statement'),\n"
  "      ('the referee is said to have read the paper three times', 'read four times as a referee', 'read three times as a referee'),\n"),
])

# ---- the figures: nothing new is shown, but what the fold now says is held against the print-outs and the reports
patch('make-numbers.py', [
 ("pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();",
  "tp = open(D + 'trees/prefix.out', encoding='utf-8').read(); tc2 = open(D + 'trees/treecode.out', encoding='utf-8').read(); tm = open(D + 'trees/run-more.out', encoding='utf-8').read()\n"
  "assert 'k = 2: the lowest m layers of a pile higher than m, m = 1..10: 1:can 2:can 3:CANNOT' in tp and 'k = 3: the lowest m layers of a pile higher than m, m = 1..10: 1:can 2:can 3:can 4:CANNOT' in tp and 'CANNOT' not in tp.split('k = 4:')[1]\n"
  "assert 'k = 2 neighbours at every point: layers h with a perfect code of (tree) x P_h, for h = 1..9: [1, 2] ' in tc2 and 'k = 3, h = 1..22: a perfect code of (tree) x P_h for h in [1, 2, 3]; none for h in [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]' in tm\n"
  "r4 = open(D + 'paper/reader/paper-referee-fourth-report.md', encoding='utf-8').read(); assert 'the new statement and its proof are right for every h from 4 to infinity' in r4 and 'a proof by hand for every k ≥ 4 and every h from 1 to infinity' in r4 and 'none for h = 2, 4, 5, 6, 7, 8' in r4\n"
  "ys = open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/note-7.md', encoding='utf-8').read(); assert '268' in ys and len(ys.split()) > 5000          # Yonder's sequel is where its paragraph says\n"
  "pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();"),
])

# ---- what is copied, and the finishing script
patch('publish-crosses.py', [
 ("PAPER = ['crosses.tex', 'crosses-v2.tex', 'crosses-v3.tex', 'patch-v3.py', 'patch-v4.py',", "PAPER = ['crosses.tex', 'crosses-v2.tex', 'crosses-v3.tex', 'crosses-v4.tex', 'crosses-v5.tex', 'patch-v3.py', 'patch-v4.py', 'patch-v5.py', 'patch-v6.py',"),
 ("         'reader/brief-paper-referee-third.md', 'reader/paper-referee-third-report.md', 'reader/crosses-as-sent-for-the-third-look.tex']\n",
  "         'reader/brief-paper-referee-third.md', 'reader/paper-referee-third-report.md', 'reader/crosses-as-sent-for-the-third-look.tex',\n"
  "         'reader/brief-paper-referee-fourth.md', 'reader/paper-referee-fourth-report.md', 'reader/crosses-as-sent-for-the-fourth-look.tex']\n"),
 ("BOXES = ['boxes3.py', 'boxes3.out', 'singular555.py', 'singular555.out']\n",
  "BOXES = ['boxes3.py', 'boxes3.out', 'singular555.py', 'singular555.out']\n"
  "TREES = ['treecode.py', 'treecode.out', 'prefix.py', 'prefix.out', 'run-more.py', 'run-more.out', 'run-more-2.py', 'run-more-2.out']\n"
  "LIST += ['patch-next.py', 'page/yonder-sequel-paragraph.txt', 'page/yonder-sequel-files-sentence.txt'] + ['trees/' + x for x in TREES]\n"),
 ("'paper/reader/paper-referee-third-report.md': 'CROSSES-PAPER-REFEREE-THIRD'}", "'paper/reader/paper-referee-third-report.md': 'CROSSES-PAPER-REFEREE-THIRD', 'paper/reader/paper-referee-fourth-report.md': 'CROSSES-PAPER-REFEREE-FOURTH'}"),
 (" + ['boxes/' + x for x in BOXES if x.endswith('.out')]), 'the note is older than a part of it'\n", " + ['boxes/' + x for x in BOXES if x.endswith('.out')] + ['trees/' + x for x in TREES if x.endswith('.out')]), 'the note is older than a part of it'\n"),
])
patch('finish.sh', [
 ("nice -n 15 $PY page/coxeter-picture.py | tail -1\n",
  "nice -n 15 $PY trees/treecode.py 4 9 > $A/treecode.out 2>&1; cmp $A/treecode.out trees/treecode.out; nice -n 15 $PY trees/prefix.py 4 10 > $A/prefix.out 2>&1; cmp $A/prefix.out trees/prefix.out; nice -n 15 $PY trees/run-more.py > $A/run-more.out 2>&1; cmp $A/run-more.out trees/run-more.out; echo '   trees: as kept (run-more-2.py, which stops itself by the clock, is not made again)'\n"
  "nice -n 15 $PY page/coxeter-picture.py | tail -1\n"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
