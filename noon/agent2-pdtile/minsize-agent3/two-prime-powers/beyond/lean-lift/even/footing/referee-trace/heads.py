"""heads.py: forms in which the 58 texts open a list of what they are given: headings and bold or italic openers with 'given' in any case; counts by form."""
import re, collections
from rlib import *
P = paths(); C = collections.Counter(); ex = {}
for r, p in P.items():
    t = raw(p)
    for l in t.split('\n'):
        s = l.strip()
        for m in re.finditer(r'(^#+ [^\n]*\b[Gg]iven\b[^\n]*$)|(\*\*[^*\n]{0,60}\b(?:[Gg]iven|GIVEN)\b[^*\n]{0,60}\*\*)|((?<!\*)\*(?!\*)\s?[^*\n]{0,40}\b(?:[Gg]iven|GIVEN)\b)', s):
            g = m.group(0)[:70]
            key = re.sub(r'\d+', 'N', g)
            C[key] += 1; ex.setdefault(key, set()).add(r)
for k, v in C.most_common(90): print(v, '|', k, '|', ' '.join(sorted(ex[k]))[:120])
print(len(C), 'forms')
