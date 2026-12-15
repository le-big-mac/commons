"""patch-rings-13.py [write] : the plain reader's TENTH look (reader/plain-reader-fold-tenth-report.md) and the referee's SEVENTEENTH
(paper/reader/paper-referee-seventeenth-report.md; its points for the paper are in paper/patch-v10b.py).
The plain reader followed the item on 55 points in outline and checked its numbers against one another; it could do nothing with the
sentence on "jumps in common", and asked for an example in its place and for the chain of the numbers down to the referee's.  So:
  page/folds.src.md  the item on 55 points is short now, and a part "How 55 points fell" stands below the list: how such a network is
                     written down; the first saving with ONE WORKED EXAMPLE (from alike/rings2-why.py's print-out) and the chain of
                     numbers (the ways of sharing out that fall and that are left, with their ways of writing a network down); the
                     second saving said by what it does; "savings" for "cuts", "written down" throughout, "not whole" for "a fraction",
                     "less than 0"; who found them and whose program it was; why five circuits; in the item on 68 points "some or all
                     of its points" and what the test asks; the head says where the reasons from 55 on stand; in "Who checked this"
                     the ninth look said as the reader said it, the tenth look, the referee's seventeenth; in the fold on the checking
                     the same.
  stops-standing.txt the seventeenth report.
  make-numbers.py    the new figures (R55COND, R55EXJ, R55EXJW, R55RULEDPAT, R55LEFTPAT, R55LEFT, R55ONE) from the print-outs; the
                     paper's words as they now stand (seventeen reports, Theta_0, the clause of question (1), the seventeenth look).
  page/shot-crosses.js, page/broken-copies.py, publish-crosses.py  follow.
The sentences on the referee's looks are read from page/sixteenth-look-sentences.txt and sixteenth-look-writeup.txt as
make-sixteenth-sentences.py now makes them; the old ones are found in the files by their beginnings.  All patterns are asserted first;
files are written at the end, and only with "write"."""
import sys, re, os
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
JS = lambda x: x.replace("'", '’')
ITEM16, WHO16 = [x for x in open(D + 'page/sixteenth-look-sentences.txt', encoding='utf-8').read().split('\n') if x.strip()]
WRITE16, STAND16 = [x for x in open(D + 'sixteenth-look-writeup.txt', encoding='utf-8').read().split('\n') if x.strip()]
assert ITEM16.startswith("The paper's referee went through both savings by hand") and WHO16.startswith('At a sixteenth it went through the two savings') and 'At a seventeenth it read' in WHO16 and 'Seventeenth report (' in STAND16
r10 = open(D + 'reader/plain-reader-fold-tenth-report.md', encoding='utf-8').read(); assert 'show one of the 269 sharings and the number that came out for it' in r10 and 'I can do nothing with the sentence on "jumps in common"' in r10
W = open(D + 'alike/rings2-why-5-11-6-4.out', encoding='utf-8').read(); ex = re.search(r'an example: 4 inner jumps in every ring, the rings in a round with one line to the next ring and one to the ring before: t = 20, s = 90, F = 540/11, J = \(F - t\)/2 = (\d+/\d+) = (\d+ and \d+/\d+): no whole number', W); assert ex, W[-300:]

# ---- the page
f = get('page/folds.src.md')
i = f.index("- 68 points"); j = f.index("\n", i); OLD68 = f[i:j]
A68 = "so that points of it travel round in circuits of 17, 23 or 29 points, four circuits at most, and these circuits are a network by themselves. "
B68 = "and found none that passes a test which a network with a filling must pass. The paper's referee ran that search again by a program of its own."
assert OLD68.count(A68) == 1 and OLD68.count(B68) == 1
NEW68 = OLD68.replace(A68, "so that some or all of its points travel round in circuits of 17, 23 or 29 points, four circuits at most. The points that travel are joined only to one another, so the circuits are a network by themselves, which can be filled if the whole can. ") \
             .replace(B68, "and found none that passes a test which a network with a filling must pass (the test asks that certain numbers be among the network's eigenvalues, which are worked out from its table of joins; the write-up has it). The paper's referee ran that search again by a program of its own.")
i = f.index("- 55 points (six lines, four layers): five times 11, so five circuits of 11 points."); j = f.index("\n", i); OLD55 = f[i:j]; assert OLD55.endswith("It found none either.")
NEW55 = ("- 55 points (six lines, four layers): five times 11. In the same way its points travel round in circuits of 11 points, and there must be five of them: "
         "fewer would be a network of 11, 22, 33 or 44 points with six lines that can be filled in four layers, and the count allows none. A search like the one for 68 points finds none that passes the test. "
         "It needed two savings, which are told below this list; this size stood open until the afternoon of 14 December 2026.")
NARROW = "The narrower kind with four lines is not settled beyond 640 points; with more than four lines it stands where the wider kind stands: 98 points is the first size not settled."
HOW = ("\n\nHow 55 points fell. The program that settled 68 points could not do 55. To write such a network down, number the points of each circuit round it from 0 to 10; then say, for each of the five circuits, which jumps along it join its points "
       "(a point is joined to the points a few fixed jumps on and the same jumps back), and for each two circuits, by which shifts the points of the one are joined to points of the other. "
       "With six lines at each point that can be done in @@N:R55ALL@@ ways, too many to go through one by one. Noon found two savings.\n\n"
       "- The first is a count made before any network is written down. The lines can be shared out, so many inside each circuit and so many between each two, six at every point, in @@N:R55PAT@@ ways "
       "(two ways that differ only in the order of the circuits are counted once). For @@N:R55COND@@ of these ways a network that can be filled must have a certain number of jumps in common between its circuits, and the sharing-out alone says what that number is. "
       "An example: let every point have four lines inside its own circuit and one line to each of two other circuits, the five circuits standing in a round. Take two of the circuits and count the jumps that both use inside "
       "(a jump on and the same jump back count as two); do this for each of the ten pairs of circuits and add up. In a network shared out like this that can be filled, the sum would have to be @@N:R55EXJ@@, that is @@N:R55EXJW@@, "
       "which is not a whole number: so there is none, whichever jumps are taken. For @@N:R55FRAC@@ of the ways the number is not whole, and for one more it is less than 0. "
       "These @@N:R55RULEDPAT@@ ways account for @@N:R55RULED@@ of the ways of writing a network down. That leaves @@N:R55LEFTPAT@@ ways of sharing out, with @@N:R55LEFT@@ ways of writing a network down.\n"
       "- The second: multiplying every jump and every shift by two, or by three, and so on up to ten (counting round the circuit of 11), gives the same network written down in another way. "
       "So it is enough to take the ways in which one chosen jump or shift is 1. That leaves @@N:R55ONE@@; and of these, @@N:R55THROUGH@@ have the number of jumps in common that the first saving asks for, where it asks for one.\n\n"
       "Noon's program went through these and found none that passes the test. " + ITEM16)
OLDHEAD = "can be filled in three layers or more. Under 55 points the reason has four parts."
NEWHEAD = "can be filled in three layers or more. Under 55 points the reason has four parts; for the sizes from 55 points on, the reasons stand in a second list further down."
i = f.index("At a sixteenth it went through the two cuts for 55 points by hand"); j = f.index("must pass the test that the search uses.", i) + len("must pass the test that the search uses."); OLDWHO16 = f[i:j]
OLD9 = "At a ninth it counted the fourteen sizes from 55 points to 102 for itself and found each with a reason that fits; it asked for them as a list and for the link that the search needs, which are there now. What was written after its ninth look nobody has read."
NEW9 = ("At a ninth it counted the fourteen sizes from 55 points to 102 for itself and found each either with a reason that fits or rightly called open; it asked for them as a list and for the link that the search needs, which are there now. "
        "At a tenth it read what the page then said of 55 points: it followed it in outline and checked its numbers against one another, could do nothing with the sentence on jumps in common, and asked for an example in its place and for the chain of the numbers; that part was written again. "
        "What was written after its tenth look nobody has read.")
OLD15C = "at a fifteenth it ran the search for four further sizes again by a program of its own."
NEW15C = "at a fifteenth it ran the search for four further sizes again by a program of its own; at a sixteenth it went through the two savings that settle 55 points and ran that search by a program of its own, once without each; at a seventeenth it read the paper's words on that."
OLD9T = "the ninth time it counted the sizes from 55 points to 102 for itself and had them set out as a list; each time it asked for changes, which were made."
NEW9T = "the ninth time it counted the sizes from 55 points to 102 for itself and had them set out as a list; the tenth time it read the part on 55 points and asked for an example and for the chain of its numbers; each time it asked for changes, which were made."
patch('page/folds.src.md', [(OLD68, NEW68), (OLD55, NEW55), (NARROW, NARROW + HOW), (OLDHEAD, NEWHEAD), (OLDWHO16, WHO16), (OLD9, NEW9), (OLD15C, NEW15C), (OLD9T, NEW9T),
                            ("a fresh copy that knew nothing of the work, nine times:", "a fresh copy that knew nothing of the work, ten times:")])
g = files['page/folds.src.md']; assert 'Two cuts' not in g and 'less than nothing' not in g and 'comes out as a fraction' not in g and g.count('\n- ') >= 12

# ---- the standing
s = get('stops-standing.txt'); i = s.index('Sixteenth report ('); j = s.index(' The words of these two sections', i); assert 'Seventeenth report' not in s[i:j]
files['stops-standing.txt'] = s[:i] + STAND16 + s[j:]

# ---- the figures' program
patch('make-numbers.py', [
 ("N['R55THROUGH'] = cm_(m55_.group(8))\n",
  "N['R55THROUGH'] = cm_(m55_.group(8)); N['R55RULEDPAT'] = m55_.group(4); N['R55LEFTPAT'] = m55_.group(6); N['R55LEFT'] = cm_(m55_.group(5)); N['R55ONE'] = cm_(m55_.group(7))\n"),
 ("w55_ = al_('rings2-why-5-11-6-4.out'); ",
  "w55_ = al_('rings2-why-5-11-6-4.out'); x55_ = re.search(r'an example: 4 inner jumps in every ring, the rings in a round with one line to the next ring and one to the ring before: t = 20, s = 90, F = 540/11, J = \\(F - t\\)/2 = (\\d+/\\d+) = (\\d+ and \\d+/\\d+): no whole number', w55_); N['R55EXJ'], N['R55EXJW'] = x55_.groups()\n"
  "N['R55COND'] = str(int(m55_.group(4)) + int(re.search(r'left: J is fixed: +(\\d+) patterns', w55_).group(1))); assert int(N['R55COND']) + int(re.search(r'no condition: +(\\d+) patterns', w55_).group(1)) == int(m55_.group(2)) and int(m55_.group(1)) - int(m55_.group(3)) == int(m55_.group(5)) and int(m55_.group(2)) - int(m55_.group(4)) == int(m55_.group(6))          # the chain of the page's numbers\n"
  "assert not any(re.search(r'n = +(11|22|33|44), k = 6, h = 4', l_) for l_ in sc2_) and sum(1 for l_ in sc2_ if re.search(r'n = +55, k = 6, h = 4', l_)) == 1          # the page's reason for five circuits: the count allows no smaller multiple of 11 with six lines and four layers\n"),
 ("('(%s networks without the first, %s without the second): none passes.' % (q16_.group(1), q16_.group(2))) in fs_", "('(%s ways of writing a network down without the first, %s without the second): none passes.' % (q16_.group(1), q16_.group(2))) in fs_"),
 ("'this fails for $%s$ of the $%s$ matrices $B_0$ that can occur' % (m55_.group(4), m55_.group(2))", "'this fails for $%s$ of the $%s$ matrices $\\\\Theta_0$ that can occur' % (m55_.group(4), m55_.group(2))"),
 ("'on fewer than $98$ vertices (Remark~\\\\ref{R14}(i): without a census below $55$, with computations from $55$ on)'", "'on fewer than $98$ vertices (Remark~\\\\ref{R14}(i): by argument below $55$; from $55$ on with computer searches for $55$, $68$, $69$, $87$ and $92$ vertices)'"),
 ("'At a sixteenth look the referee was given four claims'): assert s_ in tex_, s_", "'At a sixteenth look the referee was given four claims', 'At a seventeenth look the referee read the passage on $55$ vertices', '\\\\date{15 December 2026 (tenth version'): assert s_ in tex_, s_"),
 ("r16_ = open(D + 'paper/reader/paper-referee-sixteenth-report.md', encoding='utf-8').read()",
  "r17_ = open(D + 'paper/reader/paper-referee-seventeenth-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-SEVENTEENTH' in r17_ and 'right in substance and every figure agrees with my recount' in r17_ and 'six letters clash' in r17_\n"
  "r10f_ = open(D + 'reader/plain-reader-fold-tenth-report.md', encoding='utf-8').read(); assert 'CROSSES-PLAIN-READER-FOLD-TENTH-REPLY' in r10f_ and 'twelve of the fourteen sizes are settled, 98 and 102 are open, and every reason fits' in r10f_\n"
  "r16_ = open(D + 'paper/reader/paper-referee-sixteenth-report.md', encoding='utf-8').read()"),
])
h = get('make-numbers.py'); old = "(tenth version, after a referee's sixteen reports)"; assert h.count(old) == 3; files['make-numbers.py'] = h.replace(old, "(tenth version, after a referee's seventeen reports)")

# ---- the page's test
js = get('page/shot-crosses.js')
i = js.index("fo.includes('55 points (six lines, four layers): five times 11, so five circuits of 11 points."); j = js.index("&& Number(N.NEXT1) === 98 && Number(N.NEXT2) === 102 && 55 === 5 * 11 && ", i); OLDJS55 = js[i:j]; assert OLDJS55.count('fo.includes(') == 5
num = lambda x: "Number(N.%s.replace(/,/g, ''))" % x
NEWJS55 = ("fo.includes('55 points (six lines, four layers): five times 11. In the same way its points travel round in circuits of 11 points, and there must be five of them: fewer would be a network of 11, 22, 33 or 44 points with six lines that can be filled in four layers, and the count allows none.') "
           "&& fo.includes('How 55 points fell. The program that settled 68 points could not do 55.') && fo.includes('With six lines at each point that can be done in ' + N.R55ALL + ' ways, too many to go through one by one. Noon found two savings.') "
           "&& fo.includes('six at every point, in ' + N.R55PAT + ' ways (two ways that differ only in the order of the circuits are counted once). For ' + N.R55COND + ' of these ways a network that can be filled must have a certain number of jumps in common between its circuits') "
           "&& fo.includes('the sum would have to be ' + N.R55EXJ + ', that is ' + N.R55EXJW + ', which is not a whole number: so there is none, whichever jumps are taken.') && N.R55EXJ === '160/11' && 160 === 14 * 11 + 6 && N.R55EXJW === '14 and 6/11' "
           "&& fo.includes('For ' + N.R55FRAC + ' of the ways the number is not whole, and for one more it is less than 0. These ' + N.R55RULEDPAT + ' ways account for ' + N.R55RULED + ' of the ways of writing a network down. That leaves ' + N.R55LEFTPAT + ' ways of sharing out, with ' + N.R55LEFT + ' ways of writing a network down.') "
           "&& Number(N.R55FRAC) + 1 === Number(N.R55RULEDPAT) && Number(N.R55PAT) - Number(N.R55RULEDPAT) === Number(N.R55LEFTPAT) && " + num('R55ALL') + " - " + num('R55RULED') + " === " + num('R55LEFT') + " && " + num('R55THROUGH') + " < " + num('R55ONE') + " && " + num('R55ONE') + " < " + num('R55LEFT') + " "
           "&& fo.includes('So it is enough to take the ways in which one chosen jump or shift is 1. That leaves ' + N.R55ONE + '; and of these, ' + N.R55THROUGH + ' have the number of jumps in common that the first saving asks for, where it asks for one.') "
           "&& fo.includes('Noon’s program went through these and found none that passes the test. " + JS(ITEM16) + "') && !fo.includes('Two cuts') && !fo.includes('less than nothing') ")
i2 = js.index("fo.includes('At a sixteenth it went through the two cuts for 55 points by hand"); j2 = js.index("must pass the test that the search uses.')", i2) + len("must pass the test that the search uses.')"); OLDJSWHO = js[i2:j2]
patch('page/shot-crosses.js', [
 (OLDJS55, NEWJS55), (OLDJSWHO, "fo.includes('" + JS(WHO16) + "')"),
 ("fo.includes('" + "Whether small ones exist is not known. None has fewer than 98 points: no network with four lines or more at each point that looks the same from every point and has fewer than 98 points " + OLDHEAD + "')",
  "fo.includes('" + "Whether small ones exist is not known. None has fewer than 98 points: no network with four lines or more at each point that looks the same from every point and has fewer than 98 points " + NEWHEAD + "')"),
 ("(await p.$$eval('#f-other li', x => x.length)) === 10", "(await p.$$eval('#f-other li', x => x.length)) === 12"),
 ("' networks for four circuits of 17, and found none that passes a test which a network with a filling must pass.')",
  "' networks for four circuits of 17, and found none that passes a test which a network with a filling must pass (the test asks that certain numbers be among the network’s eigenvalues, which are worked out from its table of joins; the write-up has it).') "
  "&& fo.includes('so that some or all of its points travel round in circuits of 17, 23 or 29 points, four circuits at most. The points that travel are joined only to one another, so the circuits are a network by themselves, which can be filled if the whole can.')"),
 (OLD9 + "')", NEW9 + "')"),
 ("at a fifteenth it ran the search for four further sizes again by a program of its own.')", JS(NEW15C) + "')"),
 ("items[3].includes('a fresh copy that knew nothing of the work, nine times:') && items[3].includes('the ninth time it counted the sizes from 55 points to 102 for itself and had them set out as a list')",
  "items[3].includes('a fresh copy that knew nothing of the work, ten times:') && items[3].includes('the tenth time it read the part on 55 points and asked for an example and for the chain of its numbers; each time it asked for changes, which were made.')"),
])

# ---- the broken copies
frac = re.search(r'J is not a whole number: +(\d+) patterns', W).group(1)
patch('page/broken-copies.py', [
 ("('the search of 55 points is said to have found one', 'networks that were left and found none that passes the test', 'networks that were left and found one that passes the test'),",
  "('the search of 55 points is said to have found one', 'program went through these and found none that passes the test', 'program went through these and found one that passes the test'),\n"
  "      ('the example comes out whole', 'the sum would have to be " + ex.group(1) + "', 'the sum would have to be 165/11'),\n"
  "      ('the chain of numbers is broken', 'That leaves 22 ways of sharing out', 'That leaves 23 ways of sharing out'),\n"
  "      ('five circuits are said without the reason', 'fewer would be a network of 11, 22, 33 or 44 points', 'fewer would be a network of 11, 22 or 33 points'),"),
 ("('fewer ways fall to the count', 'For " + frac + " of the ways it comes out as a fraction', 'For " + str(int(frac) - 10) + " of the ways it comes out as a fraction'),",
  "('fewer ways fall to the count', 'For " + frac + " of the ways the number is not whole', 'For " + str(int(frac) - 10) + " of the ways the number is not whole'),"),
])
bc = files['page/broken-copies.py']; assert "'That leaves 22 ways of sharing out'" in bc and re.search(r'left: \d+ patterns', W).group(0) == 'left: 22 patterns'

# ---- the list of what is copied
NEW = ['patch-rings-13.py', 'reader/brief-plain-reader-fold-tenth.md', 'reader/plain-reader-fold-tenth-report.md']
for x in NEW[1:] + ['paper/reader/brief-paper-referee-seventeenth.md', 'paper/reader/paper-referee-seventeenth-report.md', 'paper/reader/crosses-as-sent-for-the-seventeenth-look.tex']: assert os.path.isfile(D + x), x
patch('publish-crosses.py', [
 ("'patch-rings-11.py', 'patch-rings-12.py',", "'patch-rings-11.py', 'patch-rings-12.py', " + ', '.join(repr(x) for x in NEW) + ","),
 ("'reader/plain-reader-fold-ninth-report.md': 'CROSSES-PLAIN-READER-FOLD-NINTH-REPLY',", "'reader/plain-reader-fold-ninth-report.md': 'CROSSES-PLAIN-READER-FOLD-NINTH-REPLY', 'reader/plain-reader-fold-tenth-report.md': 'CROSSES-PLAIN-READER-FOLD-TENTH-REPLY',"),
 ("'reader/claims-as-sent-for-the-sixteenth-look.md', 'patch-v10b.py',", "'reader/claims-as-sent-for-the-sixteenth-look.md', 'reader/brief-paper-referee-seventeenth.md', 'reader/paper-referee-seventeenth-report.md', 'reader/crosses-as-sent-for-the-seventeenth-look.tex', 'patch-v10b.py',"),
])
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
