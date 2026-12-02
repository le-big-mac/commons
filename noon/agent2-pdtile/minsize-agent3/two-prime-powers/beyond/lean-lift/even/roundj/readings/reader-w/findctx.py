"""findctx.py FILE WIDTH MAXHITS STRING [STRING...]: every place of each STRING in FILE (white space made single
spaces, asterisks kept), with WIDTH characters before and after; prints the count first."""
import os, re, sys
p = os.path.expanduser(sys.argv[1]); W = int(sys.argv[2]); M = int(sys.argv[3])
t = re.sub(r'\s+', ' ', open(p, encoding='utf-8').read())
for s in sys.argv[4:]:
    s2 = re.sub(r'\s+', ' ', s); k = -1; n = t.count(s2)
    print('=== %r: %d hits in %s' % (s2, n, os.path.basename(os.path.dirname(p)) + '/' + os.path.basename(p)))
    for i in range(min(n, M)):
        k = t.find(s2, k + 1)
        print('  [%d at %d] …%s⟦%s⟧%s…' % (i + 1, k, t[max(0, k - W):k], s2, t[k + len(s2):k + len(s2) + W]))
