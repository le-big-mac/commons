"""para.py ROLE REGEX [MAXCHARS [MAXHITS]]: the paragraphs (blank-line separated) of a text that match REGEX, line breaks taken out, each cut at MAXCHARS."""
import re, sys
from rlib import *
P = paths(); t = raw(P[sys.argv[1]]); pat = re.compile(sys.argv[2]); mx = int(sys.argv[3]) if len(sys.argv) > 3 else 3000
mh = int(sys.argv[4]) if len(sys.argv) > 4 else 30
paras = re.split(r'\n\s*\n', t); n = 0
for k, q in enumerate(paras):
    qq = norm(q)
    m = pat.search(qq)
    if m:
        n += 1
        if n > mh: continue
        s = max(0, m.start() - mx // 3) if len(qq) > mx else 0
        print('--- para %d (%d chars; shown from %d):' % (k, len(qq), s)); print(qq[s:s + mx]); print()
print('paragraphs matched:', n)
