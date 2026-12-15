"""patch-rings-16.py [write] : two places that still counted the looks and the files as they stood before the afternoon of 14 December.
The standing of sections 14 and 15 opens with the list of the referee's looks: "at a fifteenth a computation; its fifteen reports are in"
gets the sixteenth and the seventeenth.  The page's fold on the files said that alike/ has "the count of the layers under 55 points" and
"the search of the networks made of rings": it now names the count as far as it goes and the program for 55 points with its tests.
All patterns are asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def patch(name, reps):
    s = files.get(name) or open(D + name, encoding='utf-8').read()
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
patch('stops-standing.txt', [("at a fourteenth the paper's words on it, at a fifteenth a computation; its fifteen reports are in",
                              "at a fourteenth the paper's words on it, at a fifteenth a computation, at a sixteenth a second computation, which it did again by a program of its own, at a seventeenth the paper's words on that; its seventeen reports are in")])
patch('page/folds.src.md', [("`alike/` has the count of the layers under 55 points, the check of the proof for twice a prime number of points, the computation in the Mathieu group, the search of the networks made of rings, and the searches",
                             "`alike/` has the count of the layers up to 120 points, the check of the proof for twice a prime number of points, the computation in the Mathieu group, the search of the networks made of rings (`rings.py`; for 55 points `rings2.py`, with the tests of its two savings in `rings2-tests/` and a network of 55 points that can be filled, `hinge-55.py`), and the searches")])
patch('page/shot-crosses.js', [("s the count of the layers under 55 points, the check of the proof for twice a prime number of points, the computation in the Mathieu group, the search of the networks made of rings, and the searches of two published lists",
                                "s the count of the layers up to 120 points, the check of the proof for twice a prime number of points, the computation in the Mathieu group, the search of the networks made of rings (rings.py; for 55 points rings2.py, with the tests of its two savings in rings2-tests/ and a network of 55 points that can be filled, hinge-55.py), and the searches of two published lists")])
patch('publish-crosses.py', [("'patch-rings-14.py', 'patch-rings-15.py',", "'patch-rings-14.py', 'patch-rings-15.py', 'patch-rings-16.py',")])
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
