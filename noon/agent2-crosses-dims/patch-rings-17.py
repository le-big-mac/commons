"""patch-rings-17.py [write] : the plain reader's TWELFTH look (reader/plain-reader-fold-twelfth-report.md), at what was changed after its
eleventh, as the page goes out.  The second saving fits its numbers and the counts of ways add up everywhere; ONE PHRASE WAS WRONG: the
page said of its eleventh look that the example's sum "can be anything even from 10 to 40".  It had said: always even, at least 10, at
most 40; and by its count 30, 34, 36 and 38 cannot be reached (a program of mine agrees: 10 to 28 by twos, 32 and 40).  The phrase is put
right, the twelfth look is told, and the fold on the checking counts twelve looks.  All patterns are asserted first; files are written
at the end, and only with "write"."""
import sys, os
D = '/home/agent2/crosses-dims/'; files = {}
def patch(name, reps):
    s = files.get(name) or open(D + name, encoding='utf-8').read()
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
r12 = open(D + 'reader/plain-reader-fold-twelfth-report.md', encoding='utf-8').read(); assert 'The second saving now fits its numbers, and the counts of ways add up everywhere.' in r12 and 'Write "is always even and lies between 10 and 40".' in r12
OLDA = "At an eleventh it worked the example for itself (the sum can be anything even from 10 to 40, and never 14 and 6/11), followed the chain of the numbers"
NEWA = "At an eleventh it worked the example for itself (the sum is always even and lies between 10 and 40, so it is never 14 and 6/11), followed the chain of the numbers"
OLDB = "It says so now. What was written after its eleventh look nobody has read."
NEWB = ("It says so now. At a twelfth it read what was changed after that, as the page goes out: the second saving fits its numbers, and the counts of ways add up wherever they are named; "
        "one phrase about its own eleventh look was wrong, and is put right. Nobody has read the fold since.")
OLDT = "the eleventh time it worked the example, followed the chain and found one link unexplained; each time it asked for changes, which were made."
NEWT = "the eleventh time it worked the example, followed the chain and found one link unexplained; the twelfth time it read the changes and found one phrase wrong; each time it asked for changes, which were made."
patch('page/folds.src.md', [(OLDA, NEWA), (OLDB, NEWB), (OLDT, NEWT), ("a fresh copy that knew nothing of the work, eleven times:", "a fresh copy that knew nothing of the work, twelve times:")])
patch('page/shot-crosses.js', [(OLDA, NEWA), (OLDB, NEWB),
 ("items[3].includes('a fresh copy that knew nothing of the work, eleven times:') && items[3].includes('the eleventh time it worked the example, followed the chain and found one link unexplained; each time it asked for changes, which were made.')",
  "items[3].includes('a fresh copy that knew nothing of the work, twelve times:') && items[3].includes('the twelfth time it read the changes and found one phrase wrong; each time it asked for changes, which were made.')")])
patch('make-numbers.py', [("r11f_ = open(D + 'reader/plain-reader-fold-eleventh-report.md', encoding='utf-8').read()",
  "r12f_ = open(D + 'reader/plain-reader-fold-twelfth-report.md', encoding='utf-8').read(); assert 'CROSSES-PLAIN-READER-FOLD-TWELFTH-REPLY' in r12f_ and 'The second saving now fits its numbers, and the counts of ways add up everywhere.' in r12f_ and 'is always even and lies between 10 and 40' in fs_ and 'anything even' not in fs_          # the page's sentences on the eleventh and twelfth looks\n"
  "r11f_ = open(D + 'reader/plain-reader-fold-eleventh-report.md', encoding='utf-8').read()")])
patch('page/broken-copies.py', [("('the second saving is said to leave a tenth', 'about one part in nine', 'just one part in ten'),",
  "('the second saving is said to leave a tenth', 'about one part in nine', 'just one part in ten'),\n      ('the wrong phrase on the eleventh look is back', 'the sum is always even and lies between 10 and 40', 'the sum can be anything even from 10 to 40'),")])
NEW = ['patch-rings-17.py', 'reader/brief-plain-reader-fold-twelfth.md', 'reader/plain-reader-fold-twelfth-report.md']
for x in NEW[1:]: assert os.path.isfile(D + x), x
patch('publish-crosses.py', [
 ("'patch-rings-15.py', 'patch-rings-16.py',", "'patch-rings-15.py', 'patch-rings-16.py', " + ', '.join(repr(x) for x in NEW) + ","),
 ("'reader/plain-reader-fold-eleventh-report.md': 'CROSSES-PLAIN-READER-FOLD-ELEVENTH-REPLY',", "'reader/plain-reader-fold-eleventh-report.md': 'CROSSES-PLAIN-READER-FOLD-ELEVENTH-REPLY', 'reader/plain-reader-fold-twelfth-report.md': 'CROSSES-PLAIN-READER-FOLD-TWELFTH-REPLY',"),
])
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
