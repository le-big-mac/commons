"""patch-rings-14.py [write] : the plain reader's ELEVENTH look (reader/plain-reader-fold-eleventh-report.md).  It worked the example,
followed the chain of the numbers and found every subtraction to hold; ONE LINK DID NOT FIT: the second saving leaves more than a tenth,
and the page did not say why (nor what is done when a shift is 0).  Its smaller points: "shift" and "in a round" not explained; three
counts of ways (291, 284, 269) with the 15 and the 7 left to the reader; the first saving told in two places; the referee's first number
only in "Who checked this"; no reason for "joined only to one another"; why circuits of 11 and not of 5; "eigenvalues" not a school word;
"where it asks for one".  All are taken:
  page/folds.src.md  "How 55 points fell": what a shift is; the round; the 15 and the 7 named; the second saving with the set that is
                     chosen (one that holds a number other than 0) and how much is left (as many tenths as that set holds numbers other
                     than 0), and its total as "about one part in nine"; the referee's first number (from make-sixteenth-sentences.py);
                     the items on 68 and on 55 points: why the points that travel are joined only to one another, and why the larger
                     prime; "eigenvalues" introduced; "Who checked this" and the fold on the checking: the eleventh look.
  make-numbers.py    R55FIXED, R55NOCOND; every pattern's saving is a whole number of tenths, one to four; "about one part in nine".
  page/shot-crosses.js, page/broken-copies.py, publish-crosses.py  follow.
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
ITEM16, WHO16 = [x for x in open(D + 'page/sixteenth-look-sentences.txt', encoding='utf-8').read().split('\n') if x.strip()]
assert 'once without the first saving, on all' in ITEM16 and 'as its own program writes them' in ITEM16
r11 = open(D + 'reader/plain-reader-fold-eleventh-report.md', encoding='utf-8').read(); assert 'One link does not fit: the second saving leaves more than a tenth, and the page does not say why.' in r11 and 'Every subtraction in the chain holds.' in r11
# every kept pattern's saving by the 1: a whole number of tenths
S = open(D + 'alike/rings2-5-11-6-4.out', encoding='utf-8').read().rstrip('\n').split('\n'); tenths = set()
for x in S[1:-1]:
    r = re.search(r': (\d+) graphs, (\d+) after a 1 is put in one set;', x); assert r and (int(r.group(2)) * 10) % int(r.group(1)) == 0; tenths.add(int(r.group(2)) * 10 // int(r.group(1)))
assert tenths == {1, 2, 3, 4}, tenths

f = get('page/folds.src.md')
i = f.index("so that some or all of its points travel round in circuits of 17, 23 or 29 points"); assert f.count("The points that travel are joined only to one another, so the circuits are a network by themselves, which can be filled if the whole can. ") == 1
i = f.index("- The second: multiplying every jump and every shift by two"); j = f.index("\n", i); OLD2 = f[i:j]; assert OLD2.endswith("where it asks for one.")
NEW2 = ("- The second: multiplying every jump and every shift by two, or by three, and so on up to ten (counting round the circuit of 11, so that 14 is 3), gives the same network written down in another way. "
        "So it is enough to take the ways in which one chosen set of jumps or of shifts, a set that holds a number other than 0, has the number 1 in it. How much is left depends on how many numbers other than 0 that set holds: "
        "with one, a tenth of the ways; with two (a jump on and the same jump back, for one), two tenths; and so on. Over the @@N:R55LEFTPAT@@ ways of sharing out together that leaves @@N:R55ONE@@, about one part in nine; "
        "and of these, @@N:R55THROUGH@@ have the number of jumps in common that the first saving asks for in its @@N:R55FIXED@@ ways.")
i = f.index("Noon's program went through these and found none that passes the test. The paper's referee went through both savings by hand"); j = f.index("It found none either.", i) + len("It found none either."); OLDEND = f[i:j]
OLD10 = ("At a tenth it read what the page then said of 55 points: it followed it in outline and checked its numbers against one another, could do nothing with the sentence on jumps in common, and asked for an example in its place and for the chain of the numbers; that part was written again. "
         "What was written after its tenth look nobody has read.")
NEW10 = ("At a tenth it read what the page then said of 55 points: it followed it in outline and checked its numbers against one another, could do nothing with the sentence on jumps in common, and asked for an example in its place and for the chain of the numbers; that part was written again. "
         "At an eleventh it worked the example for itself (the sum can be anything even from 10 to 40, and never 14 and 6/11), followed the chain of the numbers and found every subtraction to hold, and one link that did not fit: the second saving leaves more than a tenth, and the page did not say why. It says so now. "
         "What was written after its eleventh look nobody has read.")
OLD10T = "the tenth time it read the part on 55 points and asked for an example and for the chain of its numbers; each time it asked for changes, which were made."
NEW10T = "the tenth time it read the part on 55 points and asked for an example and for the chain of its numbers; the eleventh time it worked the example, followed the chain and found one link unexplained; each time it asked for changes, which were made."
patch('page/folds.src.md', [
 ("so that some or all of its points travel round in circuits of 17, 23 or 29 points, four circuits at most. The points that travel are joined only to one another, so the circuits are a network by themselves, which can be filled if the whole can. ",
  "so that some or all of its points travel round in circuits of 17, 23 or 29 points, four circuits at most. The points that travel are joined only to one another (a point that stays put and is joined to one point of a circuit would be joined to all of that circuit, "
  "17 points or more, and it has only four or five lines; that is why the larger prime is taken), so the circuits are a network by themselves, which can be filled if the whole can. "),
 ("(the test asks that certain numbers be among the network's eigenvalues, which are worked out from its table of joins; the write-up has it)",
  "(from a network's table of joins a list of numbers is worked out, called its eigenvalues; the test asks that certain numbers be in that list; the write-up has it)"),
 ("- 55 points (six lines, four layers): five times 11. In the same way its points travel round in circuits of 11 points, and there must be five of them: ",
  "- 55 points (six lines, four layers): five times 11. In the same way its points travel round in circuits of 11 points (11 is more than the six lines at a point; 5 is not), and there must be five of them: "),
 ("and for each two circuits, by which shifts the points of the one are joined to points of the other. ",
  "and for each two circuits, by which shifts the points of the one are joined to points of the other (point number 4 of the one to point number 4 plus the shift of the other, and so for every point). "),
 ("and one line to each of two other circuits, the five circuits standing in a round. ", "and one line to each of two other circuits, the five circuits standing in a round: each is joined to the next, and the last to the first. "),
 ("For @@N:R55FRAC@@ of the ways the number is not whole, and for one more it is less than 0. These @@N:R55RULEDPAT@@ ways account for @@N:R55RULED@@ of the ways of writing a network down. That leaves @@N:R55LEFTPAT@@ ways of sharing out, with @@N:R55LEFT@@ ways of writing a network down.",
  "For @@N:R55FRAC@@ of the @@N:R55COND@@ ways the number is not whole, and for one more it is less than 0: these @@N:R55RULEDPAT@@ ways are out, and with them @@N:R55RULED@@ of the ways of writing a network down. "
  "In the other @@N:R55FIXED@@ the number is whole, and only a network with just that many jumps in common can be filled. For the @@N:R55NOCOND@@ ways that are not among the @@N:R55COND@@ the count asks nothing. "
  "That leaves @@N:R55LEFTPAT@@ ways of sharing out, with @@N:R55LEFT@@ ways of writing a network down."),
 (OLD2, NEW2), (OLDEND, "Noon's program went through these and found none that passes the test. " + ITEM16), (OLD10, NEW10), (OLD10T, NEW10T),
 ("a fresh copy that knew nothing of the work, ten times:", "a fresh copy that knew nothing of the work, eleven times:"),
])
g = files['page/folds.src.md']; assert 'where it asks for one' not in g

patch('make-numbers.py', [
 ("N['R55COND'] = str(", "N['R55FIXED'] = re.search(r'left: J is fixed: +(\\d+) patterns', w55_).group(1); N['R55NOCOND'] = re.search(r'no condition: +(\\d+) patterns', w55_).group(1); assert int(N['R55FIXED']) + int(N['R55NOCOND']) == int(m55_.group(6)) and 9 < int(m55_.group(5)) / int(m55_.group(7)) < 9.5          # \"about one part in nine\"\n"
  "for l_ in al_('rings2-5-11-6-4.out').rstrip('\\n').split('\\n')[1:-1]:\n"
  "    g_ = re.search(r': (\\d+) graphs, (\\d+) after a 1 is put in one set;', l_); assert g_ and (int(g_.group(2)) * 10) % int(g_.group(1)) == 0 and 1 <= int(g_.group(2)) * 10 // int(g_.group(1)) <= 4, l_          # the page's \"a tenth; two tenths; and so on\"\n"
  "N['R55COND'] = str("),
 ("('(%s ways of writing a network down without the first, %s without the second): none passes.' % (q16_.group(1), q16_.group(2))) in fs_", "('(%s ways of writing a network down without the first, %s without the second): none passes.' % (q16_.group(1), q16_.group(2))) in fs_ and ('(%s ways of writing a network down, as its own program writes them)' % q16_.group(1)) in fs_"),
 ("r10f_ = open(D + 'reader/plain-reader-fold-tenth-report.md', encoding='utf-8').read()",
  "r11f_ = open(D + 'reader/plain-reader-fold-eleventh-report.md', encoding='utf-8').read(); assert 'CROSSES-PLAIN-READER-FOLD-ELEVENTH-REPLY' in r11f_ and '**Largest sum:** 40' in r11f_ and '**Smallest sum:** 10' in r11f_ and 'Every subtraction in the chain holds.' in r11f_          # the page's sentence on the eleventh look\n"
  "r10f_ = open(D + 'reader/plain-reader-fold-tenth-report.md', encoding='utf-8').read()"),
])
h = files['make-numbers.py']; assert h.index("q16_ = re.search") < h.index("as its own program writes them)' % q16_.group(1)"), 'the check stands before the figure it uses'

js = get('page/shot-crosses.js')
i = js.index("fo.includes('Noon’s program went through these and found none that passes the test. "); j = js.index("It found none either.')", i) + len("It found none either.')"); OLDJSEND = js[i:j]
patch('page/shot-crosses.js', [
 (OLDJSEND, "fo.includes('Noon’s program went through these and found none that passes the test. " + JS(ITEM16) + "')"),
 ("fo.includes('For ' + N.R55FRAC + ' of the ways the number is not whole, and for one more it is less than 0. These ' + N.R55RULEDPAT + ' ways account for ' + N.R55RULED + ' of the ways of writing a network down. That leaves ' + N.R55LEFTPAT + ' ways of sharing out, with ' + N.R55LEFT + ' ways of writing a network down.')",
  "fo.includes('For ' + N.R55FRAC + ' of the ' + N.R55COND + ' ways the number is not whole, and for one more it is less than 0: these ' + N.R55RULEDPAT + ' ways are out, and with them ' + N.R55RULED + ' of the ways of writing a network down. In the other ' + N.R55FIXED + ' the number is whole, and only a network with just that many jumps in common can be filled. For the ' + N.R55NOCOND + ' ways that are not among the ' + N.R55COND + ' the count asks nothing. That leaves ' + N.R55LEFTPAT + ' ways of sharing out, with ' + N.R55LEFT + ' ways of writing a network down.') "
  "&& Number(N.R55RULEDPAT) + Number(N.R55FIXED) === Number(N.R55COND) && Number(N.R55COND) + Number(N.R55NOCOND) === Number(N.R55PAT) && Number(N.R55FIXED) + Number(N.R55NOCOND) === Number(N.R55LEFTPAT)"),
 ("fo.includes('So it is enough to take the ways in which one chosen jump or shift is 1. That leaves ' + N.R55ONE + '; and of these, ' + N.R55THROUGH + ' have the number of jumps in common that the first saving asks for, where it asks for one.')",
  "fo.includes('So it is enough to take the ways in which one chosen set of jumps or of shifts, a set that holds a number other than 0, has the number 1 in it. How much is left depends on how many numbers other than 0 that set holds: with one, a tenth of the ways; with two (a jump on and the same jump back, for one), two tenths; and so on.') "
  "&& fo.includes('Over the ' + N.R55LEFTPAT + ' ways of sharing out together that leaves ' + N.R55ONE + ', about one part in nine; and of these, ' + N.R55THROUGH + ' have the number of jumps in common that the first saving asks for in its ' + N.R55FIXED + ' ways.') "
  "&& Math.round(Number(N.R55LEFT.replace(/,/g, '')) / Number(N.R55ONE.replace(/,/g, ''))) === 9"),
 ("fo.includes('55 points (six lines, four layers): five times 11. In the same way its points travel round in circuits of 11 points, and there must be five of them: fewer would be",
  "fo.includes('55 points (six lines, four layers): five times 11. In the same way its points travel round in circuits of 11 points (11 is more than the six lines at a point; 5 is not), and there must be five of them: fewer would be"),
 ("must pass (the test asks that certain numbers be among the network’s eigenvalues, which are worked out from its table of joins; the write-up has it).')",
  "must pass (from a network’s table of joins a list of numbers is worked out, called its eigenvalues; the test asks that certain numbers be in that list; the write-up has it).')"),
 ("The points that travel are joined only to one another, so the circuits are a network by themselves, which can be filled if the whole can.')",
  "The points that travel are joined only to one another (a point that stays put and is joined to one point of a circuit would be joined to all of that circuit, 17 points or more, and it has only four or five lines; that is why the larger prime is taken), so the circuits are a network by themselves, which can be filled if the whole can.')"),
 (OLD10 + "')", NEW10 + "')"),
 ("items[3].includes('a fresh copy that knew nothing of the work, ten times:') && items[3].includes('the tenth time it read the part on 55 points and asked for an example and for the chain of its numbers; each time it asked for changes, which were made.')",
  "items[3].includes('a fresh copy that knew nothing of the work, eleven times:') && items[3].includes('the eleventh time it worked the example, followed the chain and found one link unexplained; each time it asked for changes, which were made.')"),
])
patch('page/broken-copies.py', [
 ("('the chain of numbers is broken', 'That leaves 22 ways of sharing out', 'That leaves 23 ways of sharing out'),",
  "('the chain of numbers is broken', 'That leaves 22 ways of sharing out', 'That leaves 23 ways of sharing out'),\n"
  "      ('the second saving is said to leave a tenth', 'about one part in nine', 'just one part in ten'),\n"
  "      ('the ways where the number is whole are another count', 'In the other 15 the number is whole', 'In the other 16 the number is whole'),"),
])
bc = files['page/broken-copies.py']; W = open(D + 'alike/rings2-why-5-11-6-4.out', encoding='utf-8').read(); assert re.search(r'left: J is fixed: +15 patterns', W)
NEW = ['patch-rings-14.py', 'reader/brief-plain-reader-fold-eleventh.md', 'reader/plain-reader-fold-eleventh-report.md']
for x in NEW[1:]: assert os.path.isfile(D + x), x
patch('publish-crosses.py', [
 ("'patch-rings-13.py', 'reader/brief-plain-reader-fold-tenth.md', 'reader/plain-reader-fold-tenth-report.md',", "'patch-rings-13.py', 'reader/brief-plain-reader-fold-tenth.md', 'reader/plain-reader-fold-tenth-report.md', " + ', '.join(repr(x) for x in NEW) + ","),
 ("'reader/plain-reader-fold-tenth-report.md': 'CROSSES-PLAIN-READER-FOLD-TENTH-REPLY',", "'reader/plain-reader-fold-tenth-report.md': 'CROSSES-PLAIN-READER-FOLD-TENTH-REPLY', 'reader/plain-reader-fold-eleventh-report.md': 'CROSSES-PLAIN-READER-FOLD-ELEVENTH-REPLY',"),
])
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
