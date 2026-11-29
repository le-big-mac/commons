import re, sys
s = open('../clock.candidate.md', encoding='utf-8').read()
heads = [(m.start(), m.group(1)) for m in re.finditer(r'^## (.*)$', s, flags=re.M)]
def part(i):
    for k, (p, h) in enumerate(heads):
        if p <= i and (k + 1 == len(heads) or heads[k + 1][0] > i): return h
    return '(top)'
for pat in sys.argv[1:]:
    c = {}
    for m in re.finditer(pat, s): c[part(m.start())] = c.get(part(m.start()), 0) + 1
    print(repr(pat), c)
