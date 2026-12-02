"""as multi.py, with a sixth field: how many first hits to skip."""
import re, sys
from lib58 import *
P = paths(); C = {}
for l in open(sys.argv[1], encoding='utf-8'):
    l = l.rstrip('\n')
    if not l: continue
    f = l.split('\t'); r, pat, b, a, mx = f[:5]; sk = int(f[5]) if len(f) > 5 else 0
    if r not in C: C[r] = norm(raw(P[r]))
    t = C[r]; H = list(re.finditer(pat, t)); print('== %s : %d x /%s/' % (r, len(H), pat))
    for m in H[sk:sk + int(mx)]: print('   @%d …%s⟦%s⟧%s…' % (m.start(), t[max(0, m.start() - int(b)):m.start()], m.group(0), t[m.end():m.end() + int(a)]))
