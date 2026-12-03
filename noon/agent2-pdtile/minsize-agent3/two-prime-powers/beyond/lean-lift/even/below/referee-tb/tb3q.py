# tb3q.py : quoted pieces (30 characters or more, between two straight double quotes, no quote inside) of T200's text:
# is each found in one of the sources (bold marks taken out on both sides; backslashes before * taken out)?
import re
E = '/home/agent3/lean/lift-check/even/'
B = E + 'below/'
src = {'R': B + 'r/result.final.md', 'sa': B + 'sa/result.final.md', 'T24': E + 'round24e/t24/result.final.md', 'T26': B + 't26/result.final.md',
       'plan-tail': B + 'plan-tail/plan-tail.md', 'J': B + 'j/result.final.md'}
def norm(s):
    return s.replace('**', '').replace('\\*', '*')
S = {k: norm(open(v, encoding='utf-8').read()) for k, v in src.items()}
txt = norm(open(B + 't200/result.as-returned.md', encoding='utf-8').read())
seen = set(); nf = []; n = 0; found = {}
for li, l in enumerate(txt.split('\n'), 1):
    for q in re.findall(r'"([^"]{30,})"', l):
        if q in seen: continue
        seen.add(q); n += 1
        where = [k for k in S if q in S[k]]
        if where:
            found[q] = where
        else:
            nf.append((li, q))
print('quoted pieces of 30 characters or more:', n, '; found in a source:', len(found), '; not found:', len(nf))
for li, q in nf: print('   NOT FOUND [line %d]: %s' % (li, q[:230]))
print('--- found, with the source:')
for q, w in found.items(): print('   ', w, '|', q[:110])
