"""patch-rings-21.py [write] : after patch-rings-20.py the figures' program stopped, as it should: one of its new checks looked in the
page's source for the two counts of the search on 98 points as numbers, and the source has them as the marks that the builder fills in
(@@N:T98A@@, @@N:T98B@@).  The check now asks for the marks.  All patterns are asserted first; files are written at the end, and only
with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def patch(name, reps):
    s = files.get(name) or open(D + name, encoding='utf-8').read()
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
patch('make-numbers.py', [("assert ('%s for the ring and %s for the grid' % (N['T98A'], N['T98B'])) in fs_ and", "assert '@@N:T98A@@ for the ring and @@N:T98B@@ for the grid' in fs_ and")])
patch('publish-crosses.py', [("'patch-rings-19.py', 'patch-rings-20.py',", "'patch-rings-19.py', 'patch-rings-20.py', 'patch-rings-21.py',")])
for name, s in files.items(): compile(s, name, 'exec'); print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
