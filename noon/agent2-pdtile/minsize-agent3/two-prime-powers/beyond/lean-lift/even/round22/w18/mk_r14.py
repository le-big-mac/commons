"""W18: the line of Remark 14, from the outputs of exh15.py: for the sizes modulo 5 that a class of eighteen can have inside one full
group (6,4,4,4,4) when it meets all five classes, the largest s_C on Z_15 for the first splits (6,6,6), (10,4,4), (8,6,4)."""
import re, itertools
def table(nm):
    out = {}
    for l in open('exh15-%s.out' % nm):
        mm = re.match(r'\s+\((\d+, \d+, \d+, \d+, \d+)\) (\d+) (\d+) ', l)
        if mm: out[tuple(int(a) for a in mm.group(1).split(', '))] = int(mm.group(2))
    return out
T = {nm: table(nm) for nm in ('666', '1044', '864')}
# the sizes: (6,4,4,4,4) less four elements, all five classes still met
sizes = set()
base = (6, 4, 4, 4, 4)
for take in itertools.combinations_with_replacement(range(5), 4):
    s = list(base)
    for t in take: s[t] -= 1
    if min(s) >= 1: sizes.add(tuple(sorted(s, reverse=True)))
parts = []
for s in sorted(sizes, reverse=True):
    v = [T[nm].get(s, 0) for nm in ('666', '1044', '864')]
    parts.append('%s: %d, %d, %d' % (str(s).replace(' ', ''), v[0], v[1], v[2]))
print('the sizes, with the largest s_C on Z_15 for (6,6,6), (10,4,4), (8,6,4) (0: no signing of S′ at all): ' + '; '.join(parts) + '.')
print('number of lists of sizes:', len(sizes))
