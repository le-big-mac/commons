# Prints the places of T24 that the new line under (J3) and part 1 quote: (H), Z(r), NU, (R5), (R6); and reads NP and NU from its "Given".
import re, sys
E = '/home/agent3/lean/lift-check/even/'
with open(E + 'round24e/t24/result.final.md', encoding='utf-8') as f:
    lines = f.read().split('\n')
print('lines', len(lines))
for i, ln in enumerate(lines[:40], 1):
    print('LINE', i, 'chars', len(ln), '|', ln[:100].replace('\n', ' '))
def ctx(pat, lo=1, hi=40, w=330, maxn=6):
    n = 0
    for i, ln in enumerate(lines[lo - 1:hi], lo):
        for m in re.finditer(pat, ln):
            n += 1
            if n > maxn:
                return
            print('  [line %d, col %d] …%s…' % (i, m.start(), ln[max(0, m.start() - w): m.end() + w]))
for pat in [r'\(H\)', r'Z\(r\)', r'\(R5\)', r'\(R6\)', r'NU\(r\)', r'NU\(x\+z\)/2', r'NU\(1\)', r'NP\(2\)']:
    print('\n====', pat)
    ctx(pat)
