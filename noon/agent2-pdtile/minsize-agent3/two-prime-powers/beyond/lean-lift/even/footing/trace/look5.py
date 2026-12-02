import re
from lib58 import *
P = paths(); t = norm(raw(P['R20h']))
pos = [m.start() for m in re.finditer(r'Statement 12', t)]; print('positions of "Statement 12":', pos)
i = max(p for p in pos if p < 63502 and t[p - 2:p] == '**'); j = t.index('(ii) rests on the second sentence', i)
seg = t[i - 2:j]; print('from the head to the sentence on (ii): %d chars; "T20" stands %d times in it; texts named: %s' % (len(seg), seg.count('T20'), sorted(set(re.findall(r"(?<![A-Za-z0-9])(?:[TRZUHNPWK]\d+[a-z]?)(?![A-Za-z0-9′])", seg)))))
print(seg[:900]); print(' […] '); print(seg[-700:])
