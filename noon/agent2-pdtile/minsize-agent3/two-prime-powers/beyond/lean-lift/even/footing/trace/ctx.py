"""ctx.py ROLE REGEX [before] [after] [max] [skip]: hits of REGEX in the text with line breaks taken out, each with context."""
import re, sys
from lib58 import *
P = paths(); r = sys.argv[1]; pat = sys.argv[2]
b = int(sys.argv[3]) if len(sys.argv) > 3 else 200; a = int(sys.argv[4]) if len(sys.argv) > 4 else 400; mx = int(sys.argv[5]) if len(sys.argv) > 5 else 20; sk = int(sys.argv[6]) if len(sys.argv) > 6 else 0
t = norm(raw(P[r])); H = list(re.finditer(pat, t))
print(r, ':', len(H), 'hits of', pat, 'in', len(t), 'chars')
for m in H[sk:sk + mx]:
    print('@%d: …%s⟦%s⟧%s…' % (m.start(), t[max(0, m.start() - b):m.start()], m.group(0), t[m.end():m.end() + a]))
