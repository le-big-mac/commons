"""patch-rings-3.py [write] : the plain reader's EIGHTH look (reader/plain-reader-fold-eighth-report.md): every size checks by its own count;
its points are of wording.  "circuits of that prime number of points"; "not settled" where "nothing is known" said too little (the
narrower list does settle something about 69 points, and under 55 points every kind is settled); what the referee's ninth look found;
who went through the stronger form of the proof; the long paragraph on the referee's looks broken before the tenth; the eighth look
itself.  The test, the figures, the broken copies and the list of what is copied follow.  All patterns are asserted first; files are
written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

r9 = open(D + 'paper/reader/paper-referee-ninth-report.md', encoding='utf-8').read(); assert 'three small gaps in the proof as retold' in r9
patch('page/folds.src.md', [
 ("so that its points travel round in circuits of 23, or of 17; and no network", "so that its points travel round in circuits of that prime number of points (23, or 17); and no network"),
 ("are the first sizes about which nothing is known;", "are the first sizes that are not settled;"),
 ("Of the narrower kind nothing is known beyond 640 points, or for more than four lines.", "The narrower kind is not settled beyond 640 points, nor, from 55 points on, for more than four lines."),
 ("At a ninth look it read the paper as it went out. At a tenth look it went through", "At a ninth look it read the paper as it went out and found three small gaps in the proof as the paper retold it, which are filled.\n\nAt a tenth look it went through"),
 ("it made it stronger (Noon had excepted two cases, and the proof needs no exception);", "it made it stronger (Noon had excepted two cases, and the proof needs no exception; Noon went through the stronger form and found it right);"),
 ("What was written after its seventh look nobody has read.", "At an eighth it found every size right by its own count, and two phrases that said too little, which are changed. What was written after its eighth look nobody has read."),
 ("a fresh copy that knew nothing of the work, seven times:", "a fresh copy that knew nothing of the work, eight times:"),
 ("the seventh time it found a sentence that spoke of three layers where four were needed too; each time it asked for changes, which were made.",
  "the seventh time it found a sentence that spoke of three layers where four were needed too; the eighth time it found every size right; each time it asked for changes, which were made."),
])
patch('page/shot-crosses.js', [
 ("so that its points travel round in circuits of 23, or of 17; and no network", "so that its points travel round in circuits of that prime number of points (23, or 17); and no network"),
 ("are the first sizes about which nothing is known;", "are the first sizes that are not settled;"),
 ("What was written after its seventh look nobody has read.')", "At an eighth it found every size right by its own count, and two phrases that said too little, which are changed. What was written after its eighth look nobody has read.') && fo.includes('The narrower kind is not settled beyond 640 points, nor, from 55 points on, for more than four lines.') && fo.includes('At a ninth look it read the paper as it went out and found three small gaps in the proof as the paper retold it, which are filled.') && fo.includes('Noon went through the stronger form and found it right')"),
 ("it made it stronger (Noon had excepted two cases, and the proof needs no exception); and programs of its own", "it made it stronger (Noon had excepted two cases, and the proof needs no exception; Noon went through the stronger form and found it right); and programs of its own"),
 ("items[3].includes('a fresh copy that knew nothing of the work, seven times:')", "items[3].includes('a fresh copy that knew nothing of the work, eight times:') && items[3].includes('the eighth time it found every size right')"),
])
patch('page/broken-copies.py', [
 ("      ('58 points are given three layers', '58 points (four lines, four layers)', '58 points (four lines, three layers)'),",
  "      ('58 points are given three layers', '58 points (four lines, four layers)', '58 points (four lines, three layers)'),\n"
  "      ('an open size is called settled', 'are the first sizes that are not settled', 'are the first sizes that are settled'),"),
])
patch('make-numbers.py', [
 ("r5f_ = open(D + 'reader/plain-reader-fold-fifth-report.md', encoding='utf-8').read()",
  "r8f_ = open(D + 'reader/plain-reader-fold-eighth-report.md', encoding='utf-8').read(); assert 'CROSSES-PLAIN-READER-FOLD-EIGHTH-REPLY' in r8f_ and 'Everything now checks' in r8f_; assert 'three small gaps in the proof as retold' in open(D + 'paper/reader/paper-referee-ninth-report.md', encoding='utf-8').read()\n"
  "r5f_ = open(D + 'reader/plain-reader-fold-fifth-report.md', encoding='utf-8').read()"),
])
patch('publish-crosses.py', [
 ("'patch-rings.py', 'patch-rings-2.py', 'reader/brief-plain-reader-fold-seventh.md', 'reader/plain-reader-fold-seventh-report.md',",
  "'patch-rings.py', 'patch-rings-2.py', 'patch-rings-3.py', 'reader/brief-plain-reader-fold-seventh.md', 'reader/plain-reader-fold-seventh-report.md', 'reader/brief-plain-reader-fold-eighth.md', 'reader/plain-reader-fold-eighth-report.md',"),
 ("'reader/plain-reader-fold-seventh-report.md': 'CROSSES-PLAIN-READER-FOLD-SEVENTH-REPLY',", "'reader/plain-reader-fold-seventh-report.md': 'CROSSES-PLAIN-READER-FOLD-SEVENTH-REPLY', 'reader/plain-reader-fold-eighth-report.md': 'CROSSES-PLAIN-READER-FOLD-EIGHTH-REPLY',"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
