"""patch-alike-4.py [write] : the plain reader's FIFTH look (reader/plain-reader-fold-fifth-report.md) taken into the page's fold on other
networks.  The paragraph on networks with all points alike is written again and moved to stand after the paragraph on steps with names:
the question now says "finite" (an endless tree looks the same from every point and can be filled); the fold's own phrase "looks the same
from whichever point you stand on" is used; the proof's bracket says only what a plain reader can take from it, and that the new network
comes from a group; "Whether small ones exist is not known"; the two lists are named, with where each ends, what the first could have
hit at all (23, 46 and 34 points) and that the second is a narrower kind.  The paragraph on steps says which list it means and that the
Coxeter graph has no such names.  The sentences on the referee's tenth look give its verdict; the plain reader's fifth look is named.
The figures (six new ones, each from a print-out), the test, its broken copies and the list of what is copied follow.  All patterns are
asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

OLDPARA = ("The networks that Noon's program built from the recipe are joined by chance, as far as the recipe's shares allow. Are there networks with four lines or more at each point "
           "that can be filled in three layers or more and in which all points are placed alike, as they are in a grid and in the Coxeter graph? "
           "Yes, for every number of lines and of layers for which there is a finite network at all; but the proof gives enormous ones. "
           "(It lays the network out twice, splits its lines into as many matchings as there are lines at a point, and takes the network of all the shuffles of the points that these matchings make between them; in that network all points are alike, and the filling carries over.) "
           "Small ones we did not find: none among the networks with all points alike and four or five lines at a point on fewer than 48 points, in three layers; "
           "and none among those with four lines, all points alike and all lines alike in either direction, up to 640 points, in three, four or five layers.")
NEWPARA = ("The finite networks that Noon's program built for four lines or more are joined by chance, as far as their shares allow. "
           "Is there a finite network with four lines or more at each point that can be filled in three layers or more and that looks the same from whichever point you stand on, as the Coxeter graph does? "
           "(Looking the same from every point decides nothing by itself: the Coxeter graph does and can be filled in three layers; a grid rolled up both ways does and cannot.) "
           "Yes, for every number of lines and of layers for which there is a finite network at all; and even one that comes from a group. "
           "The proof makes it out of any finite network that can be filled: its named steps are as many as the lines at a point, the filling carries over to it, and its points are rearrangements of two copies of the old one's points. "          # (the order of these three was changed after my own look at the phone picture, so that "That is why" follows what it points to)
           "That is why it is enormous. Whether small ones exist is not known. Noon searched two published lists and found none. "
           "The first, the census of Holt and Royle, has every network on fewer than 48 points that looks the same from every point. "
           "By the counts, three layers need a number of points that is a multiple of @@N:DIV43@@ with four lines and of @@N:DIV53@@ with five; "
           "so only its networks on 23, 46 and 34 points come into question (@@N:VT23@@, @@N:VT46@@ and @@N:VT34@@ of them), and none of them can be filled in three layers. "
           "The second, a census of Potočnik, Spiga and Verret, has the networks with four lines on up to 640 points that look the same from every point and from every line, in either direction: "
           "a narrower kind, @@N:AT4N@@ networks. None of them can be filled in three, four or five layers. "
           "Larger networks, networks with more lines, and those of the wider kind from 48 points on were not searched.")
STEPS_OLD = "The smallest networks in the list that have such names and can be filled in three layers have @@N:CAYV@@ points, and in them two steps taken in the other order end at another point."
STEPS_NEW = ("The Coxeter graph has no such names (the list marks it so), though it looks the same from every point. "
             "The smallest networks in that list, the one of networks with three lines, that have such names and can be filled in three layers have @@N:CAYV@@ points, and in them two steps taken in the other order end at another point.")

s = get('page/folds.src.md'); assert s.count(OLDPARA + "\n\n") == 1 and s.count(STEPS_OLD + "\n\nWho checked this. ") == 1
s = s.replace(OLDPARA + "\n\n", "").replace(STEPS_OLD + "\n\nWho checked this. ", STEPS_NEW + "\n\n" + NEWPARA + "\n\nWho checked this. "); files['page/folds.src.md'] = s
patch('page/folds.src.md', [
 ("At a tenth look it went through the proof that networks with all points alike exist, and searched the two lists by programs of its own, with the same result.",
  "At a tenth look it went through the proof that such networks exist (finite ones that look the same from every point and can be filled) and found it right, and it searched the two published lists again by programs of its own and found none either."),
 ("at a tenth it went through the proof on networks with all points alike and searched the two lists again; at an eleventh it read the paper's words on that.",
  "at a tenth it went through the proof on networks that look the same from every point and found it right, and it searched the two published lists again and found none either; at an eleventh it read the paper's words on that."),
 ("A few words were changed once more after its fourth look, and those nobody has read.",
  "A few words were changed once more after its fourth look, and the paragraph on networks that look the same from every point was written again after its fifth; those words nobody has read."),
 ("a fresh copy that knew nothing of the work, four times:", "a fresh copy that knew nothing of the work, five times:"),
 ("the fourth time it counted out what is said of six layers; each time it asked for changes, which were made.",
  "the fourth time it counted out what is said of six layers; the fifth time it read the paragraph on networks that look the same from every point, which was written again after it; each time it asked for changes, which were made."),
 ("`alike/` has the searches of two published lists for networks with all points alike.", "`alike/` has the searches of two published lists for networks that look the same from every point."),
])

# ---- the figures
patch('make-numbers.py', [
 ("\"(ninth version, after a referee's eleven reports)\" in tex_\n",
  "\"(ninth version, after a referee's eleven reports)\" in tex_\n"
  "mv_ = {(n_, k_): g_ for g_, n_, k_ in re.findall(r': (\\d+) graphs on (\\d+) points with (\\d+) neighbours at every point', vt_)}          # the page's figures on the two lists\n"
  "N['VT23'], N['VT46'], N['VT34'] = mv_[('23', '4')], mv_[('46', '4')], mv_[('34', '5')]; N['DIV43'], N['DIV53'] = div_[4][2], div_[5][2]; N['AT4N'] = re.search(r'(\\d+) graphs read', as_).group(1)\n"
  "assert (N['DIV43'], N['DIV53']) == ('23', '34') and 3 * int(N['DIV43']) > 47 and 2 * int(N['DIV53']) > 47 and ('the $%s$ graphs of degree $4$ on $23$ vertices, the $%s$ on $46$ vertices and the $%s$ of degree $5$ on $34$ vertices' % (N['VT23'], N['VT46'], N['VT34'])) in tex_ and ('($%s$ graphs)' % N['AT4N']) in tex_\n"
  "r5f_ = open(D + 'reader/plain-reader-fold-fifth-report.md', encoding='utf-8').read(); assert 'CROSSES-PLAIN-READER-FOLD-FIFTH-REPLY' in r5f_ and 'Whether small ones exist is not known.' in r5f_\n"),
])

# ---- the test
patch('page/shot-crosses.js', [
 ("fo.includes('Are there networks with four lines or more at each point that can be filled in three layers or more and in which all points are placed alike, as they are in a grid and in the Coxeter graph? Yes, for every number of lines and of layers for which there is a finite network at all; but the proof gives enormous ones.') && fo.includes('none among the networks with all points alike and four or five lines at a point on fewer than 48 points, in three layers; and none among those with four lines, all points alike and all lines alike in either direction, up to 640 points, in three, four or five layers') && fo.includes('At a tenth look it went through the proof that networks with all points alike exist, and searched the two lists by programs of its own, with the same result')",
  "fo.includes('Is there a finite network with four lines or more at each point that can be filled in three layers or more and that looks the same from whichever point you stand on, as the Coxeter graph does?') && fo.includes('Yes, for every number of lines and of layers for which there is a finite network at all; and even one that comes from a group.') && fo.includes('Whether small ones exist is not known. Noon searched two published lists and found none.') && fo.includes('has every network on fewer than 48 points that looks the same from every point. By the counts, three layers need a number of points that is a multiple of ' + N.DIV43 + ' with four lines and of ' + N.DIV53 + ' with five; so only its networks on 23, 46 and 34 points come into question (' + N.VT23 + ', ' + N.VT46 + ' and ' + N.VT34 + ' of them), and none of them can be filled in three layers.') && Number(N.DIV43) === 23 && Number(N.DIV53) === 34 && fo.includes('has the networks with four lines on up to 640 points that look the same from every point and from every line, in either direction: a narrower kind, ' + N.AT4N + ' networks. None of them can be filled in three, four or five layers.') && fo.includes('The Coxeter graph has no such names (the list marks it so), though it looks the same from every point.') && fo.indexOf('Is there a finite network with four lines or more') > fo.indexOf('mathematicians say that such a network comes from a group') && fo.includes('At a tenth look it went through the proof that such networks exist (finite ones that look the same from every point and can be filled) and found it right, and it searched the two published lists again by programs of its own and found none either.')"),
 ("alike/ has the searches of two published lists for networks with all points alike')", "alike/ has the searches of two published lists for networks that look the same from every point')"),          # (this one was applied a minute after the others, when the test's first run showed it missing)
 ("fo.includes('A few words were changed once more after its fourth look, and those nobody has read.')", "fo.includes('A few words were changed once more after its fourth look, and the paragraph on networks that look the same from every point was written again after its fifth; those words nobody has read.')"),
 ("at a tenth it went through the proof on networks with all points alike and searched the two lists again; at an eleventh it read the paper\\u2019s words on that') && items[4]",
  "at a tenth it went through the proof on networks that look the same from every point and found it right, and it searched the two published lists again and found none either; at an eleventh it read the paper\\u2019s words on that') && items[3].includes('a fresh copy that knew nothing of the work, five times:') && items[3].includes('the fifth time it read the paragraph on networks that look the same from every point, which was written again after it') && items[4]"),
])
t = get('page/shot-crosses.js'); assert 'all points alike' not in t.split("const fy = await say('#f-yonder')")[0].split("fo.includes('Is there a finite network")[1][:3000], 'an old phrase is left in the test of the fold'

# ---- the broken copies
patch('page/broken-copies.py', [
 ("('the smaller list is given more points', 'on fewer than 48 points, in three layers', 'on fewer than 84 points, in three layers'),", "('the smaller list is given more points', 'on fewer than 48 points that looks the same', 'on fewer than 84 points that looks the same'),"),
 ("('the tenth look is said to have found otherwise', 'by programs of its own, with the same result', 'by programs of its own, with another result'),", "('the tenth look is said to have found otherwise', 'by programs of its own and found none either', 'by programs of its own and found some'),\n      ('small ones are said not to exist', 'Whether small ones exist is not known.', 'Small ones do not exist.'),"),
 ("('the larger list is stretched', 'up to 640 points, in three, four or five layers', 'up to 6,400 points, in three, four or five layers'),", "('the larger list is stretched', 'on up to 640 points that look the same', 'on up to 6,400 points that look the same'),"),
])

# ---- what is copied
patch('publish-crosses.py', [
 ("'patch-alike-3.py', 'patch-addenda.py',", "'patch-alike-3.py', 'patch-alike-4.py', 'patch-addenda.py', 'reader/brief-plain-reader-fold-fifth.md', 'reader/plain-reader-fold-fifth-report.md',"),
 ("'reader/plain-reader-fold-fourth-report.md': 'CROSSES-PLAIN-READER-FOLD-FOURTH-REPLY',", "'reader/plain-reader-fold-fourth-report.md': 'CROSSES-PLAIN-READER-FOLD-FOURTH-REPLY', 'reader/plain-reader-fold-fifth-report.md': 'CROSSES-PLAIN-READER-FOLD-FIFTH-REPLY',"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
