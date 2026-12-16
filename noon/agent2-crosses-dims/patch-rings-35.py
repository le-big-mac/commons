"""patch-rings-35.py [write] : after the whole finishing run on the eighth change (15 December 2026) stopped at the broken copies: two of
their faults were worded for Yonder's OLD paragraph on its addenda.  "The addenda's condition on the box is weakened" named words that
now stand twice (for 268 and for 8.3112): it names the first, and a new fault weakens the second, which the page test now holds with
its condition; "the addenda's caveat is gone" follows the paragraph's new words.  The patterns are asserted first; written with "write"."""
import sys
D = '/home/agent2/crosses-dims/'
b = open(D + 'page/broken-copies.py', encoding='utf-8').read(); j = open(D + 'page/shot-crosses.js', encoding='utf-8').read(); p = open(D + 'publish-crosses.py', encoding='utf-8').read()
RB = [("('the addenda\\'s condition on the box is weakened', 'a box with every side ten cells or more holds at most a seventh', 'a box with every side six cells or more holds at most a seventh'),",
       "('the addenda\\'s condition on the box is weakened', 'a box with every side ten cells or more holds at most a seventh of its cells as centres plus 268', 'a box with every side six cells or more holds at most a seventh of its cells as centres plus 268'),\n"
       "      ('the ninth addendum\\'s condition on the box is weakened', 'a box with every side ten cells or more holds at most a seventh of its cells as centres plus 8.3112', 'a box with every side six cells or more holds at most a seventh of its cells as centres plus 8.3112'),"),
      ("('the addenda\\'s caveat is gone', 'None of this is proved by hand alone. Each step', 'Each step'),", "('the addenda\\'s caveat is gone', 'None of this is proved by hand alone. Each of the three steps', 'Each of the three steps'),")]
RJ = [("fy.includes('holds at most a seventh of its cells as centres plus 8.3112. So the faces,", "fy.includes('a box with every side ten cells or more holds at most a seventh of its cells as centres plus 8.3112. So the faces,")]
RP = [("'patch-rings-34.py', 'reader/brief-plain-reader-fold-fifteenth.md'", "'patch-rings-34.py', 'patch-rings-35.py', 'reader/brief-plain-reader-fold-fifteenth.md'")]
for t, R in ((b, RB), (j, RJ), (p, RP)):
    for a, c in R: assert t.count(a) == 1, a[:70]
for a, c in RB: b = b.replace(a, c)
for a, c in RJ: j = j.replace(a, c)
for a, c in RP: p = p.replace(a, c)
fold = open(D + 'page/folds.src.md', encoding='utf-8').read()
for w in ('a box with every side ten cells or more holds at most a seventh of its cells as centres plus 268', 'a box with every side ten cells or more holds at most a seventh of its cells as centres plus 8.3112', 'None of this is proved by hand alone. Each of the three steps'): assert fold.count(w) == 1, w
compile(b, 'broken-copies.py', 'exec'); compile(p, 'publish-crosses.py', 'exec'); print('patterns found')
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    open(D + 'page/broken-copies.py', 'w', encoding='utf-8').write(b); open(D + 'page/shot-crosses.js', 'w', encoding='utf-8').write(j); open(D + 'publish-crosses.py', 'w', encoding='utf-8').write(p); print('written')
