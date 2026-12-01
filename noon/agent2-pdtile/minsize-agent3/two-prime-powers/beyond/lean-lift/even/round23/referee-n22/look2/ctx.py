# prints every removed stretch of the word diff with its context (second look, point 4)
import re, sys
t = open('n22.wdiff', encoding='utf-8').read()
out = []
for m in re.finditer(r'\[-(.*?)-\]', t, flags=re.S):
    a = max(0, m.start() - 90); b = min(len(t), m.end() + 170)
    seg = t[a:b].replace('\n', ' ')
    if re.search(r'\d', m.group(1)):
        out.append(seg)
print(len(out), 'removed stretches with a digit; each with context:')
for s in out:
    print('...', s, '...')
    print()
