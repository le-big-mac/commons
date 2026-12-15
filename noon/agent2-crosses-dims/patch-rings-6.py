"""patch-rings-6.py [write] : one sentence of the page after my own look at the phone picture: "The narrower kind is not settled beyond 640
points, nor, from 55 points on, for more than four lines" no longer fitted, since the sizes between 55 and 98 are now settled for every
kind.  The test follows.  All patterns are asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
OLD = "The narrower kind is not settled beyond 640 points, nor, from 55 points on, for more than four lines."
NEW = "The narrower kind with four lines is not settled beyond 640 points; with more than four lines no more is known of it than of the wider kind."
for name in ('page/folds.src.md', 'page/shot-crosses.js'):
    s = open(D + name, encoding='utf-8').read(); assert s.count(OLD) == 1, name; files[name] = s.replace(OLD, NEW)
p = open(D + 'publish-crosses.py', encoding='utf-8').read(); a = "'patch-rings-4.py', 'patch-rings-5.py',"; assert p.count(a) == 1; files['publish-crosses.py'] = p.replace(a, "'patch-rings-4.py', 'patch-rings-5.py', 'patch-rings-6.py',")
for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
