"""patch-rings-28.py [write] : after the referee's twenty-first look (15 December 2026: the paper's words on 102 vertices; its report is
paper/reader/paper-referee-twenty-first-report.md, and the paper's patch, paper/patch-v11.py, is in its second state).  What follows
from it outside the paper:
  make-numbers.py     the paper's sentences as they now stand ("matrices Theta_0 that can occur", "So there is no such X", "Then");
                      the date line's twenty-one reports; the twenty-first report read
  stops-standing.txt  the twenty-first report; twenty-one reports
  stops.src.md        the referee's second prime stood by for a last check that no graph reached (its own correction)
  page/folds.src.md   the twenty-first look in the two places that list the referee's looks;  page/shot-crosses.js follows
  publish-crosses.py  the twenty-first look's four files; this patch
All patterns are asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
JS = lambda x: x.replace("'", '’')
r21 = open(D + 'paper/reader/paper-referee-twenty-first-report.md', encoding='utf-8').read()
assert 'CROSSES-PAPER-REFEREE-TWENTY-FIRST' in r21 and 'asked for words in nine sentences, one letter and three words' in r21 and '51 disjoint edges are a vertex-transitive graph on 102 vertices' in r21 and 'the second prime was held for a last check that no graph reached' in r21
WHO20 = "At a twentieth it went through the rule for 102 points by hand, showed by a run of its own that the rule fails without its condition, and ran the search by a program of its own, written from a description, with the same counts; it had three sentences made sharper."
WHO21 = "At a twenty-first it read the paper's words on 102 points and had words changed in nine sentences, with one letter and three words besides; one of the sentences had lost the number of lines at each point again."
C20 = "at a twentieth it went through the new rule for 102 points by hand and ran that search by a program of its own. The words of the fold"
C21 = "at a twentieth it went through the new rule for 102 points by hand and ran that search by a program of its own; at a twenty-first it read the paper's words on that. The words of the fold"
assert '"' not in WHO21
patch('page/folds.src.md', [(WHO20, WHO20 + " " + WHO21), (C20, C21)])
patch('page/shot-crosses.js', [(JS(WHO20) + "')", JS(WHO20 + " " + WHO21) + "')"),
                               ("at a twentieth it went through the new rule for 102 points by hand and ran that search by a program of its own.')", "at a twentieth it went through the new rule for 102 points by hand and ran that search by a program of its own; at a twenty-first it read the paper’s words on that.')")])
STAND21 = (" Twenty-first report (a short look at the paper's words on 102 vertices): the mathematics right and every figure in agreement with its count; a sentence of mine had lost the degree again (51 disjoint edges are a graph on 102 vertices that can be packed), "
           "a clause of its own sentence on who ran what said more than it had done (its second prime stood by for a last check that no graph reached), and words in nine sentences, one letter and three words were changed at its word.")
patch('stops-standing.txt', [
 ("twenty reports are in `paper/reader/`", "twenty-one reports are in `paper/reader/`"),
 (" The words of these two sections were made from the paper after those looks, and the part on 102 points from the claims that the referee read;", STAND21 + " The words of these two sections were made from the paper after those looks, and the part on 102 points from the claims that the referee read;"),
])
patch('stops.src.md', [
 ("modulo the prime 16,777,199 and with a last check modulo 2,147,482,943: the same", "modulo the prime 16,777,199 (a second prime, 2,147,482,943, stood by for a last check, which no graph reached): the same"),
])
patch('make-numbers.py', [
 ("'a search through all $%s$ patterns of the sizes $|U_{ab}|$' % N['R102PAT']", "'a search through all $%s$ matrices $\\\\Theta_0$ that can occur for six cycles that hang together, up to the order of the cycles' % N['R102PAT']"),
 ("'So there is none on $102$ vertices.'", "'So there is no such $X$. The search was run by two programs written independently from one description', \"and the referee's in Python modulo the prime $16777199$, with the same counts.\", 'At a twenty-first look the referee read the new part'"),
 ("'Lastly $102=6\\\\cdot17$ vertices, where only degree $5$ with three layers is left'", "'Then $102=6\\\\cdot17$ vertices, where only degree $5$ with three layers is left'"),
 ("r20_ = open(D + 'paper/reader/paper-referee-twentieth-report.md', encoding='utf-8').read();", "r21_ = open(D + 'paper/reader/paper-referee-twenty-first-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-TWENTY-FIRST' in r21_ and 'asked for words in nine sentences, one letter and three words' in r21_ and 'So there is no such $X$.' in r21_ and 'modulo the prime $16777199$, with the same counts.' in r21_          # the twenty-first report: the paper's words on 102 vertices\n"
  "r20_ = open(D + 'paper/reader/paper-referee-twentieth-report.md', encoding='utf-8').read();"),
])
mn = files['make-numbers.py']; old = "(eleventh version, after a referee's twenty reports)"; assert mn.count(old) == 3, mn.count(old)
files['make-numbers.py'] = mn.replace(old, "(eleventh version, after a referee's twenty-one reports)")
patch('publish-crosses.py', [
 ("LIST += ['patch-rings-24.py', 'patch-rings-25.py', 'patch-rings-26.py', 'patch-rings-27.py']\n",
  "PAPER += ['reader/brief-paper-referee-twenty-first.md', 'reader/paper-referee-twenty-first-report.md', 'reader/crosses-as-sent-for-the-twenty-first-look.tex', 'reader/what-differs-as-sent-for-the-twenty-first-look.md']\n"
  "LIST += ['patch-rings-24.py', 'patch-rings-25.py', 'patch-rings-26.py', 'patch-rings-27.py', 'patch-rings-28.py']\n"),
])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
