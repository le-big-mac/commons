# Contexts: Theorem V' in the combination text, its Status words, its table of section 4; the plan's statement 5; other texts of the round that take things of J.
import re, os
E = '/home/agent3/lean/lift-check/even/'
def norm(s):
    return re.sub(r'\s+', ' ', s)
def show(path, pats, w=260, maxn=3):
    with open(path, encoding='utf-8') as f:
        t = norm(f.read())
    print('\n#### ' + path + '  (%d chars)' % len(t))
    for p in pats:
        ms = list(re.finditer(p, t))
        print('  == %r : %d' % (p, len(ms)))
        for m in ms[:maxn]:
            print('       …' + t[max(0, m.start() - w): m.end() + w] + '…')
show(E + 'kpairs/combination-pairs.final.md', [r'Theorem V′', r'1\.186869', r'the four values that P3\'s text does not have', r'0\.013622 \|', r'\| 0\.009271'], w=330, maxn=5)
show(E + 'below/plan/plan-below.md', [r'The descent stays inside', r'\*\*5\.', r'odd sizes'], w=420, maxn=3)
# the table of section 4 of the combination text: print its lines raw
with open(E + 'kpairs/combination-pairs.final.md', encoding='utf-8') as f:
    L = f.read().split('\n')
for i, ln in enumerate(L, 1):
    if ln.startswith('|') or ln.startswith('## '):
        print('comb line %d: %s' % (i, ln[:240]))
