# Second look: small checks.  (a) Tool 1 for seventeen elements; (b) the split of the 133 structures; (c) quotations of my
# report; (d) what changed in the lines that stood as returned (deleted or replaced stretches only).
import io, contextlib, re, difflib, sys
with contextlib.redirect_stdout(io.StringIO()):
    import rtab
from rtab import structures5, tool1, t5

S17 = structures5(17)
t17 = sorted([(tool1(list(k[0]), k[1], nonzero=False), k) for k in S17], reverse=True)
print('(a) seventeen, one level of 5, Tool 1, from the top:', t17[:5])

def kind(k):
    gs, R = k
    if len(gs) == 1 and all(x % 2 == 0 for x in gs[0]):
        g = gs[0]
        if R == 0: return 'heavy'
        if g[0] + g[-1] <= 12: return 'E3'
        return 'v12'
    if len(gs) == 2 and R == 0 and all(x % 2 == 1 for g in gs for x in g):
        return 'vi' if sorted(gs) == sorted([(13, 1, 1, 1, 1), (1, 1, 1, 1, 1)]) else 'E2'
    if sorted(gs) == sorted([(1, 1, 1, 1, 1), (11, 1, 1, 1, 1)]) and R == 2: return 'E4'
    if sorted(gs) == [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1)] and R == 12: return 'E5'
    if len(gs) == 1: return 'one odd full group'
    return 'at least two full groups, left'
cnt = {}
for k, v in t5.items():
    cnt.setdefault(kind(k), []).append(v)
print('(b)', {kk: (len(v), max(v)) for kk, v in sorted(cnt.items())}, 'total', sum(len(v) for v in cnt.values()))

new = open('../u20/result.as-at-second-look.md', encoding='utf-8').read()
old = open('../u20/result.as-returned.md', encoding='utf-8').read()
mine = open('../report-referee-u20b.md', encoding='utf-8').read()
first = open('../report-referee-u20a.md', encoding='utf-8').read()
# (c) every stretch between straight double quotes in a line that names the second referee or "the referee" in parts 0, 1, 8
print('(c) quotations in lines that name the second referee: found in my report / not found')
seen = set()
for ln, line in enumerate(new.split('\n'), 1):
    if 'second referee' in line or 'second report' in line or "second referee's" in line:
        for q in re.findall(r'"([^"]{12,400})"', line):
            if q in seen: continue
            seen.add(q)
            where = 'MINE' if q in mine else ('first referee' if q in first else ('as returned' if q in old else 'NOT FOUND'))
            if where != 'as returned':
                print('   line %d: %s: %s' % (ln, where, q[:110]))
# (d) token-level changes to the lines as returned: deleted or replaced stretches
ol = old.split('\n'); nl = new.split('\n')
sm = difflib.SequenceMatcher(None, ol, nl, autojunk=False)
ndel = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal' or tag == 'insert':
        continue
    for a, b in zip(ol[i1:i2], nl[j1:j2] + [''] * (i2 - i1)):
        ta = re.findall(r'\S+', a); tb = re.findall(r'\S+', b)
        s2 = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
        for t2, a1, a2, b1, b2 in s2.get_opcodes():
            if t2 in ('replace', 'delete'):
                ndel += 1
                print('   old line %d [%s]: %s  ->  %s' % (i1 + 1, a[:28], ' '.join(ta[a1:a2])[:150], ' '.join(tb[b1:b2])[:150]))
print('(d) deleted or replaced stretches:', ndel)
