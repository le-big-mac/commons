"""wherep.py ROLE PHRASE: in which paragraph (number, first 160 chars) a phrase stands; with 300 chars before and 500 after."""
import re, sys
from rlib import *
P = paths(); t = raw(P[sys.argv[1]]); paras = re.split(r'\n\s*\n', t); ph = sys.argv[2]
for k, q in enumerate(paras):
    qq = norm(q); i = qq.find(ph)
    while i >= 0:
        print('para %d of %d (%d chars), begins: %s' % (k, len(paras), len(qq), qq[:160])); print('   …%s⟦%s⟧%s…' % (qq[max(0, i - 300):i], ph, qq[i + len(ph):i + len(ph) + 500]))
        i = qq.find(ph, i + 1)
