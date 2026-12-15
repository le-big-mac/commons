"""patch-rings-22.py [write] : my own reading of the item on 98 points as built.  "is then joined to every point to which those moves carry
that one": "those moves" had nothing plain to point back to.  It now says which moves: the ones that leave this half in place.  All
patterns are asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def patch(name, reps):
    s = files.get(name) or open(D + name, encoding='utf-8').read()
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
patch('page/folds.src.md', [("is then joined to every point to which those moves carry that one, 7 points or 49;", "is then joined to every point to which the moves that leave this half in place carry that one, 7 points or 49;")])
patch('publish-crosses.py', [("'patch-rings-20.py', 'patch-rings-21.py',", "'patch-rings-20.py', 'patch-rings-21.py', 'patch-rings-22.py',")])
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
