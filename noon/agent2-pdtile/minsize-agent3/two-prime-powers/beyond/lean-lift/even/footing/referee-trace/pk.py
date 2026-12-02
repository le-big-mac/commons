"""pk.py ROLE FIRST LAST [MAXCHARS]: paragraphs FIRST..LAST of a text (blank-line separated), raw."""
import re, sys
from rlib import *
P = paths(); t = raw(P[sys.argv[1]]); paras = re.split(r'\n\s*\n', t); mx = int(sys.argv[4]) if len(sys.argv) > 4 else 4000
for k in range(int(sys.argv[2]), min(len(paras), int(sys.argv[3]) + 1)):
    print('--- para %d (%d chars):' % (k, len(paras[k]))); print(paras[k][:mx]); print()
