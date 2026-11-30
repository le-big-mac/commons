"""copy C's helper: print every occurrence of a fixed string in a file with context.
usage: ctxc.py FILE STRING [before=200] [after=400] [--own]   (--own: only after '## Report (the')"""
import sys
a = [x for x in sys.argv[1:] if x != '--own']
t = open(a[0], encoding='utf-8').read()
if '--own' in sys.argv:
    i = t.find('## Report (the'); t = t[i:] if i >= 0 else t
s = a[1]; b = int(a[2]) if len(a) > 2 else 200; f = int(a[3]) if len(a) > 3 else 400
n = 0; i = t.find(s)
while i >= 0:
    n += 1
    print('--- occurrence %d at char %d (line %d):' % (n, i, t.count('\n', 0, i) + 1))
    print(t[max(0, i - b): i + len(s) + f].replace('\n', ' ⏎ '))
    i = t.find(s, i + 1)
print('=== %d occurrence(s) of %r in %s' % (n, s, a[0]))
