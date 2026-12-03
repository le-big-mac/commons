# What lines 32-38 and 72-82 of the copy of the second looks are (referee ja did not read them in place); numbers of the whole text old-only / new-only.
import re
from collections import Counter
J = '/home/agent3/lean/lift-check/even/below/j/'
o = open(J + 'result.as-at-second-look.md', encoding='utf-8').read()
n = open(J + 'result.final.md', encoding='utf-8').read()
L = o.split('\n')
for a, b in ((32, 38), (72, 82)):
    for i in range(a, b + 1):
        print('old line %d: %s' % (i, L[i - 1][:110]))
num = lambda t: Counter(re.findall(r'\d+\.\d+|\d{4,}', t))
co, cn = num(o), num(n)
print('numbers (with a point or of four digits) in the old copy only:', sorted(set(co) - set(cn)))
print('numbers in the final text only:', sorted(set(cn) - set(co)))
# small whole numbers in the added sentences: count words/numerals of the part-7 clause
i = n.index('by referee ja')
print('…' + n[n.index('by referee ja\'s second report a program'):][:120])
# the list "Sentences outside the numbered changes that I altered" whole
i = n.index('*Sentences outside the numbered changes that I altered.*')
print(n[i:i + 900])
