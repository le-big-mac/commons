"""multi.py FILE: lines 'ROLE<TAB>REGEX<TAB>before<TAB>after<TAB>max' -> hits with context (line breaks taken out)."""
import re, sys
from lib58 import *
P = paths(); C = {}
for l in open(sys.argv[1], encoding='utf-8'):
    l = l.rstrip('\n')
    if not l or l.startswith('#'): continue
    r, pat, b, a, mx = l.split('\t')
    if r not in C: C[r] = norm(raw(P[r]))
    t = C[r]; H = list(re.finditer(pat, t))
    print('== %s : %d x /%s/' % (r, len(H), pat))
    for m in H[:int(mx)]:
        print('   @%d …%s⟦%s⟧%s…' % (m.start(), t[max(0, m.start() - int(b)):m.start()], m.group(0), t[m.end():m.end() + int(a)]))
