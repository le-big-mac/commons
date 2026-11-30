"""second look, copy Y: sentence-level differences of section 33 before and after the first reading, with neighbours"""
import re, sys, difflib
R = '/home/agent3/pq2/rule-drafts/round-sec33/'
def sents(p):
    t = open(p, encoding='utf-8').read()
    out = []
    for line in t.split('\n'):
        if not line.strip(): continue
        parts = re.split(r'(?<=[.;:])\s+(?=[A-Z*\[`"(])', line)
        out.extend(x for x in parts if x.strip())
    return out
a = sents(R + 'section-33.before-first-reading.md.txt'); b = sents(R + 'section-33.built.md.txt')
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    n += 1
    print('=' * 8, n, tag)
    if j1 > 0: print('  BEFORE(new): ' + b[j1 - 1][-260:])
    for x in a[i1:i2]: print('  - ' + x[:900])
    for x in b[j1:j2]: print('  + ' + x[:900])
    if j2 < len(b): print('  AFTER(new): ' + b[j2][:260])
