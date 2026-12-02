"""look.py ROLES REGEX [BEFORE AFTER MAX]: hits of REGEX in the texts named (comma list or ALL), line breaks taken out, with context."""
import re, sys
from rlib import *
P = paths()
roles = list(P) if sys.argv[1] == 'ALL' else sys.argv[1].split(',')
pat = re.compile(sys.argv[2])
b = int(sys.argv[3]) if len(sys.argv) > 3 else 200
a = int(sys.argv[4]) if len(sys.argv) > 4 else 300
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 40
for r in roles:
    t = norm(raw(P[r])); H = list(pat.finditer(t))
    print('== %s: %d hits (of %d chars)' % (r, len(H), len(t)))
    for m in H[:mx]:
        print('  @%d …%s⟦%s⟧%s…' % (m.start(), t[max(0, m.start() - b):m.start()], m.group(0), t[m.end():m.end() + a]))
