"""patch-rings-20.py [write] : the plain reader's THIRTEENTH look (reader/plain-reader-fold-thirteenth-report.md) and the referee's
NINETEENTH (paper/reader/paper-referee-nineteenth-report.md; its points for the paper are in paper/patch-v10b.py).
The plain reader found head and list in agreement and every number of the item on 98 points to hold; ONE OLDER SENTENCE WAS WRONG AS WORDED:
the part on twice a prime number of points did not say how many lines the networks have, and 23 separate lines are a network of 46 points
that can be so moved and can be filled (the proof asks for at least two lines at a point and fewer than the prime).  It also saw that two
sentences on the number of lines passed over networks with a single line at each point, which can be filled in three layers and in five.
Its other points: the item on 98 points as two labelled cases; why seven lines go across; "after 49 repeats"; "none of its eigenvalues";
the search as a second check with its two counts; what "go together" claims; what the three sets of shifts are; "The page now says".  So:
  page/folds.src.md   the part on twice a prime; "With two or three lines, yes"; "With four, three or two lines the run goes below 0";
                      the item on 98 points written again; "Who checked this" (the eighteenth and nineteenth looks, the reader's
                      thirteenth); the fold on the checking (thirteen times; the nineteenth look)
  stops.src.md        a letter that stood for two things in the part on 98 points
  stops-standing.txt  the nineteenth report; nineteen reports
  make-numbers.py     the page's and the paper's words as they now stand; the two new reports
  page/shot-crosses.js, page/broken-copies.py, publish-crosses.py   follow
All patterns are asserted first; files are written at the end, and only with "write"."""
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
assert ITEM18.endswith('with the same two counts.') and 'At a nineteenth it read' in WHO18 and 'The page now says four lines or more.' in WHO18 and 'Nineteenth report (' in STAND18
r13 = open(D + 'reader/plain-reader-fold-thirteenth-report.md', encoding='utf-8').read(); assert '23 separate lines are 46 points, can be so moved' in r13 and 'Head and list agree, and every number in the item on 98 points that I can test holds.' in r13 and 'By hand a single line can be filled in three layers and in five.' in r13

# ---- the page
f = get('page/folds.src.md')
i = f.index("- 98 points (nine lines, three layers): twice 49."); j = f.index("\n", i); OLD98 = f[i:j]; assert OLD98.endswith("and none with the three numbers.") and '@@N:T98SUM@@' in OLD98
NEW98 = ("- 98 points (nine lines, three layers): twice 49. This size fell to a proof by hand, found on the evening of 14 December 2026. A network of 98 points that looks the same from every point has a family of moves onto itself, each carrying every line onto a line, "
         "such that each of them, repeated 49 times, puts every point back (some do so after 7 repeats already), and such that together they split the points into two halves of 49: within a half the moves carry any point to any other, and none of them carries a point across. There are two cases. "
         "First case: some move of the family, other than the one that leaves everything in place, leaves one half in place point for point. A point of that half which is joined to a point of the other half is then joined to every point to which those moves carry that one, 7 points or 49; "
         "with nine lines at a point that makes seven lines across (or none at all, which the count forbids) and two inside the half. The lines across fall into seven separate blocks, in each of which each of 7 points of one half is joined to each of 7 points of the other. "
         "The test asks for a number near −2.41, and such a network has none of its eigenvalues between −5 and −2. "
         "Second case: there is no such move. Then 49 of the moves shift each half over itself as a ring of 49 points is turned, or as a grid of 7 by 7 rolled up both ways is slid (two of them, one after the other, are again one of the 49). "
         "The network is written down by three sets of shifts, which say what a point is joined to inside the first half, inside the second, and across; and the proof shows that one of the three numbers that the test asks for is always missing. "
         "As a second check a program went through all ways of writing such a network down, @@N:T98A@@ for the ring and @@N:T98B@@ for the grid, and found none with the three numbers. " + ITEM18)
i = f.index("At an eighteenth it went through the proof for 98 points line by line"); j = f.index("The page says it.", i) + len("The page says it."); OLDWHO18 = f[i:j]
OLDTW = "and no network on twice a prime number of points that can be so moved can be filled in three, four, five or six layers."
NEWTW = "and no network on twice a prime number of points that can be so moved, with at least two lines at each point and fewer lines than that prime number, can be filled in three, four, five or six layers."
OLDEND = "one phrase about its own eleventh look was wrong, and is put right. Nobody has read the fold since."
NEWEND = ("one phrase about its own eleventh look was wrong, and is put right. At a thirteenth it read the item on 98 points: every number that it could test held, and it asked for the two cases to be set out as such, which they are now. "
          "It also found an older sentence wrong as worded: the part on twice a prime number of points did not say how many lines the networks have, and 23 separate lines are a network of 46 points that can be so moved and can be filled. "
          "That part says it now; and the paragraph on the number of lines, which had passed over networks with a single line at each point, speaks of two lines and three. Nobody has read the fold since.")
OLD12T = "the twelfth time it read the changes and found one phrase wrong; each time it asked for changes, which were made."
NEW12T = "the twelfth time it read the changes and found one phrase wrong; the thirteenth time it read the item on 98 points and found an older sentence wrong as worded; each time it asked for changes, which were made."
OLD18C = "at an eighteenth it went through the proof for 98 points and ran the search beside it by a program of its own. The words of the fold"
NEW18C = "at an eighteenth it went through the proof for 98 points and ran the search beside it by a program of its own; at a nineteenth it read the paper's words on that. The words of the fold"
patch('page/folds.src.md', [(OLD98, NEW98), (OLDWHO18, WHO18), (OLDTW, NEWTW), (OLDEND, NEWEND), (OLD12T, NEW12T), (OLD18C, NEW18C),
                            ("a fresh copy that knew nothing of the work, twelve times:", "a fresh copy that knew nothing of the work, thirteen times:"),
                            ("Up to three lines, yes: with two lines at each point", "With two or three lines, yes: with two lines at each point"),
                            ("With fewer lines the run goes below 0. With four lines it is", "With four, three or two lines the run goes below 0. With four lines it is")])
g = files['page/folds.src.md']; assert '@@N:T98SUM@@' not in g and 'The page says it.' not in g

# ---- the write-up and its standing
patch('stops.src.md', [("Name the points (x, e), x in A, e = 0, 1, so that a in A carries (x, e) to (x + a, e).", "Name the points (x, e), x in A, e = 0, 1, so that g in A carries (x, e) to (x + g, e).")])
s = get('stops-standing.txt'); i = s.index('Eighteenth report ('); j = s.index(' The words of these two sections', i); assert 'Nineteenth report' not in s
files['stops-standing.txt'] = s[:i] + STAND18 + s[j:]
patch('stops-standing.txt', [("at an eighteenth a proof by hand with a search beside it; its eighteen reports are in", "at an eighteenth a proof by hand with a search beside it, at a nineteenth the paper's words on that; its nineteen reports are in")])

# ---- the figures' program
patch('make-numbers.py', [
 ("assert ('the same %s and %s ways of writing such a network down' % (N['T98A'], N['T98B'])) in fs_ and", "assert ('%s for the ring and %s for the grid' % (N['T98A'], N['T98B'])) in fs_ and 'with at least two lines at each point and fewer lines than that prime number' in fs_ and"),
 ("'Lastly $98=2\\\\cdot7^2$ vertices, where only degree $9$ with three layers is left.',", "'Now $98=2\\\\cdot7^2$ vertices, where only degree $9$ with three layers is left. Let $X$ be vertex-transitive of degree $9$ on $98$ vertices, and suppose that $X\\\\cp P_3$ has a perfect code', 'So there is no such code.', '($109$, with degree $9$ and four layers, has no graph: $109\\\\cdot9$ is odd.)', 'At a nineteenth look the referee read the paragraph on $98$ vertices',"),
 ("'on fewer than $102$ vertices (Remark~\\\\ref{R14}(i): by argument below $55$ and on $98$ vertices; with computer searches for $55$, $68$, $69$, $87$ and $92$ vertices)'", "'on fewer than $102$ vertices (Remark~\\\\ref{R14}(i): by argument, except for $55$, $68$, $69$, $87$ and $92$ vertices, which fall to computer searches)'"),
 ("r18_ = open(D + 'paper/reader/paper-referee-eighteenth-report.md', encoding='utf-8').read()",
  "r19_ = open(D + 'paper/reader/paper-referee-nineteenth-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-NINETEENTH' in r19_ and 'asked for words in eight sentences and for one letter' in r19_\n"
  "r13f_ = open(D + 'reader/plain-reader-fold-thirteenth-report.md', encoding='utf-8').read(); assert 'CROSSES-PLAIN-READER-FOLD-THIRTEENTH-REPLY' in r13f_ and '23 separate lines are 46 points' in r13f_ and '139,673,472 + 927,188,928 = 1,066,862,400' in r13f_ and N['T98SUM'] == '1,066,862,400'          # the reader's own sum is the print-outs' sum\n"
  "assert any('n = 109, k = 9, h = 4' in l_ and 'n k is odd' in l_ for l_ in sc2_)          # the paper's bracket on 109 vertices\n"
  "r18_ = open(D + 'paper/reader/paper-referee-eighteenth-report.md', encoding='utf-8').read()"),
])
h = get('make-numbers.py'); old = "(tenth version, after a referee's eighteen reports)"; assert h.count(old) == 3; files['make-numbers.py'] = h.replace(old, "(tenth version, after a referee's nineteen reports)")
h = files['make-numbers.py']; assert h.index("N['T98SUM'] = cm_(") < h.index("r13f_ = open(D +"), 'a check stands before the figure it uses'

# ---- the page's test
js = get('page/shot-crosses.js')
i = js.index("fo.includes('98 points (nine lines, three layers): twice 49. This size fell to a proof by hand, found on the evening of 14 December 2026.')"); e = "=== Number(N.T98SUM.replace(/,/g, '')) && "; j = js.index(e, i) + len(e); OLDJS98 = js[i:j]; assert OLDJS98.count('fo.includes(') == 4
NEWJS98 = ("fo.includes('98 points (nine lines, three layers): twice 49. This size fell to a proof by hand, found on the evening of 14 December 2026.') "
           "&& fo.includes('There are two cases. First case: some move of the family, other than the one that leaves everything in place, leaves one half in place point for point.') "
           "&& fo.includes('with nine lines at a point that makes seven lines across (or none at all, which the count forbids) and two inside the half.') && 7 + 2 === 9 "
           "&& fo.includes('The test asks for a number near −2.41, and such a network has none of its eigenvalues between −5 and −2.') "
           "&& fo.includes('Second case: there is no such move. Then 49 of the moves shift each half over itself as a ring of 49 points is turned, or as a grid of 7 by 7 rolled up both ways is slid') "
           "&& fo.includes('As a second check a program went through all ways of writing such a network down, ' + N.T98A + ' for the ring and ' + N.T98B + ' for the grid, and found none with the three numbers. " + JS(ITEM18) + "') "
           "&& Number(N.T98A.replace(/,/g, '')) + Number(N.T98B.replace(/,/g, '')) === Number(N.T98SUM.replace(/,/g, '')) && ")
i2 = js.index("fo.includes('At an eighteenth it went through the proof for 98 points line by line"); j2 = js.index("The page says it.')", i2) + len("The page says it.')"); OLDJSWHO = js[i2:j2]
patch('page/shot-crosses.js', [
 (OLDJS98, NEWJS98), (OLDJSWHO, "fo.includes('" + JS(WHO18) + "')"), (OLDTW, NEWTW), (OLDEND, NEWEND),
 ("items[3].includes('a fresh copy that knew nothing of the work, twelve times:') && items[3].includes('the twelfth time it read the changes and found one phrase wrong; each time it asked for changes, which were made.')",
  "items[3].includes('a fresh copy that knew nothing of the work, thirteen times:') && items[3].includes('the thirteenth time it read the item on 98 points and found an older sentence wrong as worded; each time it asked for changes, which were made.')"),
 ("at an eighteenth it went through the proof for 98 points and ran the search beside it by a program of its own.')", "at an eighteenth it went through the proof for 98 points and ran the search beside it by a program of its own; at a nineteenth it read the paper’s words on that.')"),
])
js2 = files['page/shot-crosses.js']; k = js2.index("fo.includes('From 55 points to 102 the count allows fourteen sizes.')")
files['page/shot-crosses.js'] = js2[:k] + "fo.includes('With two or three lines, yes: with two lines at each point') && fo.includes('With four, three or two lines the run goes below 0.') && !fo.includes('Up to three lines, yes') && " + js2[k:]

# ---- the broken copies
patch('page/broken-copies.py', [
 ("('the number that the test asks for is moved into reach', 'near −2.41 where such a network has none between −5 and −2', 'near −2.41 where such a network has none between −2 and −1'),",
  "('the number that the test asks for is moved into reach', 'near −2.41, and such a network has none of its eigenvalues between −5 and −2', 'near −2.41, and such a network has none of its eigenvalues between −2 and −1'),\n"
  "      ('the part on twice a prime loses its lines again', 'that can be so moved, with at least two lines at each point and fewer lines than that prime number, can be filled', 'that can be so moved can be filled'),\n"
  "      ('single lines are passed over again', 'With two or three lines, yes: with two lines at each point', 'Up to three lines, yes: with two lines at each point'),"),
 ("('the search beside the proof is said to have found one', 'found none with the three numbers either', 'found one with the three numbers'),", "('the search beside the proof is said to have found one', 'for the grid, and found none with the three numbers', 'for the grid, and found one with the three numbers'),"),
 ("'and no network on twice a prime number of points that can be so moved can be filled in three, four, five or six layers'", "'and no network on twice a prime number of points that can be so moved, with at least two lines at each point and fewer lines than that prime number, can be filled in three, four, five or six layers'"),
 ("'and some networks on twice a prime number of points that can be so moved can be filled in three, four, five or six layers'", "'and some networks on twice a prime number of points that can be so moved, with at least two lines at each point and fewer lines than that prime number, can be filled in three, four, five or six layers'"),
])
NEW = ['patch-rings-20.py', 'reader/brief-plain-reader-fold-thirteenth.md', 'reader/plain-reader-fold-thirteenth-report.md']
for x in NEW[1:] + ['paper/reader/brief-paper-referee-nineteenth.md', 'paper/reader/paper-referee-nineteenth-report.md', 'paper/reader/crosses-as-sent-for-the-nineteenth-look.tex']: assert os.path.isfile(D + x), x
patch('publish-crosses.py', [
 ("'patch-rings-18.py', 'patch-rings-19.py',", "'patch-rings-18.py', 'patch-rings-19.py', " + ', '.join(repr(x) for x in NEW) + ","),
 ("'reader/plain-reader-fold-twelfth-report.md': 'CROSSES-PLAIN-READER-FOLD-TWELFTH-REPLY',", "'reader/plain-reader-fold-twelfth-report.md': 'CROSSES-PLAIN-READER-FOLD-TWELFTH-REPLY', 'reader/plain-reader-fold-thirteenth-report.md': 'CROSSES-PLAIN-READER-FOLD-THIRTEENTH-REPLY',"),
 ("'reader/claims-as-sent-for-the-eighteenth-look.md', 'patch-v10b.py',", "'reader/claims-as-sent-for-the-eighteenth-look.md', 'reader/brief-paper-referee-nineteenth.md', 'reader/paper-referee-nineteenth-report.md', 'reader/crosses-as-sent-for-the-nineteenth-look.tex', 'patch-v10b.py',"),
])
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
