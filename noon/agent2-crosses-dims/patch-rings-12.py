"""patch-rings-12.py [write] : my own look at the phone pictures of the new item on 55 points.  "the six lines at a point can be shared out,
so many inside its circuit and so many to each other circuit, in 291 ways" reads as a count for one point; the 291 are the ways for the
whole network (so many lines inside each circuit, so many between each two, six at every point; two ways that differ only in the order of
the circuits counted once).  The sentence and the test's string are changed.  All patterns are asserted first; files are written at the
end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def patch(name, reps):
    s = files.get(name) or open(D + name, encoding='utf-8').read()
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
patch('page/folds.src.md', [("and the six lines at a point can be shared out, so many inside its circuit and so many to each other circuit, in @@N:R55PAT@@ ways. ",
                             "and the lines of the whole network can be shared out, so many inside each circuit and so many between each two (six at every point), in @@N:R55PAT@@ ways. ")])
patch('page/shot-crosses.js', [("fo.includes('can be shared out, so many inside its circuit and so many to each other circuit, in ' + N.R55PAT + ' ways.')",
                                "fo.includes('and the lines of the whole network can be shared out, so many inside each circuit and so many between each two (six at every point), in ' + N.R55PAT + ' ways.')")])
patch('publish-crosses.py', [("'patch-rings-10.py', 'patch-rings-11.py',", "'patch-rings-10.py', 'patch-rings-11.py', 'patch-rings-12.py',")])
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
