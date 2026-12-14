"""patch-alike-3.py [write] : two rewordings before the plain reader's look at the page's paragraph on networks with all points alike.
(1) The paragraph's opening said "such networks" after a paragraph on endless piles, and the fold's own first example (the Coxeter graph,
three lines at a point) HAS all points alike: the question is now asked of four lines or more, and says where the built networks fall
short of it.  The write-up's sentence likewise.  (2) The write-up's credit to Gross and to Leemann, in the words the referee signed at its
eleventh look (Gross's theorem needs no doubling).  The test and its broken copy follow.  All patterns are asserted first; files are
written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

OLD = "Are there such networks in which all points are placed alike, as in a grid? Yes, wherever there is any finite one; but the proof gives enormous ones."
NEW = ("The networks that Noon's program built from the recipe are joined by chance, as far as the recipe's shares allow. Are there networks with four lines or more at each point "
       "that can be filled in three layers or more and in which all points are placed alike, as they are in a grid and in the Coxeter graph? "
       "Yes, for every number of lines and of layers for which there is a finite network at all; but the proof gives enormous ones.")
patch('page/folds.src.md', [(OLD, NEW)])

patch('stops.src.md', [
 ("The finite graphs built above are joined at random. Are there finite graphs with a perfect packing in three layers or more in which all points are alike, as they are in a grid?",
  "The finite graphs built above are joined at random. Are there finite graphs with four neighbours or more at every point and a perfect packing in three layers or more in which all points are alike, as they are in a grid and in the Coxeter graph?"),
 ("That a regular graph is, after such a doubling, the graph of a group of shuffles is known (Gross 1977 for even k; Leemann 2020); mine is only the use",
  "That a connected regular graph with an even number of neighbours is the graph of a group of shuffles acting on a set (a Schreier graph) is Gross's theorem (1977); that every connected regular graph is one after such a doubling is Leemann's (2020, printed 2022); mine is only the use"),
])

patch('page/shot-crosses.js', [
 ("fo.includes('Are there such networks in which all points are placed alike, as in a grid? Yes, wherever there is any finite one; but the proof gives enormous ones.')",
  "fo.includes('Are there networks with four lines or more at each point that can be filled in three layers or more and in which all points are placed alike, as they are in a grid and in the Coxeter graph? Yes, for every number of lines and of layers for which there is a finite network at all; but the proof gives enormous ones.')"),
])

patch('page/broken-copies.py', [
 ("'Yes, wherever there is any finite one', 'No, not even where there is a finite one'),", "'Yes, for every number of lines and of layers for which there is a finite network at all', 'No, for no number of lines and of layers, even where there is a finite network'),"),
])

patch('publish-crosses.py', [
 ("'patch-alike.py', 'patch-alike-2.py', 'patch-addenda.py',", "'patch-alike.py', 'patch-alike-2.py', 'patch-alike-3.py', 'patch-addenda.py',"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
