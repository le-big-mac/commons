import re, collections
from lib58 import *
P = paths()
C = collections.Counter(); ex = {}
for r, p in P.items():
    t = raw(p)
    for m in re.finditer(r'[Gg]iven|GIVEN', t):
        pre = t[max(0, m.start()-3):m.start()].replace('\n', '⏎'); post = t[m.end():m.end()+2].replace('\n', '⏎')
        key = (re.sub(r'[A-Za-z0-9]', 'a', pre), m.group(0), re.sub(r'[A-Za-z0-9]', 'a', post))
        C[key] += 1; ex.setdefault(key, []).append(r)
for k, v in C.most_common(70):
    print(v, repr(k), sorted(set(ex[k]))[:8])
