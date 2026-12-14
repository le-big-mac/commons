"""patch-alike-2.py [write] : the referee's eleventh look (a short look at the paper's ninth version as written; its points are in
paper/patch-v9.py) carried into the standing, the fold on who checked what, the fold on the files (no count of reports there any more),
the figures (the eleventh report's verdict and the paper's date line are held), the test, and the list of what is copied.  All patterns
are asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s

patch('stops-standing.txt', [
 ("at a tenth one finding more; its ten reports are in", "at a tenth one finding more, at an eleventh the paper's words on it; its eleven reports are in"),
 ("and those four settled exactly. The words of these two sections",
  "and those four settled exactly. Eleventh report (a short look at the paper's words on that, as written): every statement right and every figure in agreement with its own; six sentences changed at its word, among them the end of the proof of the eigenvalue test and the credit to Gross and to Leemann, and three letters. The words of these two sections"),
])

patch('page/folds.src.md', [
 ("and searched the two lists again. The words of the fold", "and searched the two lists again; at an eleventh it read the paper's words on that. The words of the fold"),
 ("its referee's three reports and the small programs for it", "its referee's reports and the small programs for it"),
])

patch('page/shot-crosses.js', [
 ("and searched the two lists again') && items[4]", "and searched the two lists again; at an eleventh it read the paper\\u2019s words on that') && items[4]"),
])

patch('make-numbers.py', [
 ("14' in r10_\n",
  "14' in r10_\n"
  "r11_ = open(D + 'paper/reader/paper-referee-eleventh-report.md', encoding='utf-8').read(); assert 'Verdict: item (i) is right in every statement and every figure agrees with my tenth-look output; I would change six sentences' in r11_ and 'and three letters clash' in r11_ and \"(ninth version, after a referee's eleven reports)\" in tex_\n"),
])

patch('publish-crosses.py', [
 ("'reader/claims-as-sent-for-the-tenth-look.md']\n",
  "'reader/claims-as-sent-for-the-tenth-look.md',\n         'reader/brief-paper-referee-eleventh.md', 'reader/paper-referee-eleventh-report.md', 'reader/crosses-as-sent-for-the-eleventh-look.tex']\n"),
 ("'paper/reader/paper-referee-tenth-report.md': 'CROSSES-PAPER-REFEREE-TENTH'}",
  "'paper/reader/paper-referee-tenth-report.md': 'CROSSES-PAPER-REFEREE-TENTH', 'paper/reader/paper-referee-eleventh-report.md': 'CROSSES-PAPER-REFEREE-ELEVENTH'}"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
