# tb2q.py : quoted pieces (40 characters or more, between two straight double quotes, no quote inside) of the ADDED lines of the
# revised text: is each found in one of the sources (bold marks taken out on both sides)?
import re
E = '/home/agent3/lean/lift-check/even/'
B = E + 'below/'
src = {'R': B + 'r/result.final.md', 'J': B + 'j/result.final.md', 'T24': E + 'round24e/t24/result.final.md', 'J24': E + 'round24e/j24/result.final.md',
       'J18': E + 'roundj/j18/result.final.md', 'J20': E + 'roundj/j20/result.final.md', 'J22': E + 'roundj/j22/result.final.md',
       'T18': E + 'round19/t18/result.final.md', 'T20': E + 'round20/t20/result.final.md', 'T22': E + 'round22/t22/result.final.md',
       'ta': B + 'report-referee-ta.md', 'brief': B + 'brief-below-t26.md', 'as-returned': B + 't26/result.as-returned.md'}
S = {k: open(v, encoding='utf-8').read().replace('**', '') for k, v in src.items()}
diff = open(B + 't26/result.changes-after-referees.diff', encoding='utf-8').read().split('\n')
add = [l[1:] for l in diff if l.startswith('+') and not l.startswith('+++')]
seen = set(); nf = []; n = 0
for l in add:
    l2 = l.replace('**', '')
    for q in re.findall(r'"([^"]{40,})"', l2):
        if q in seen: continue
        seen.add(q); n += 1
        where = [k for k in S if q in S[k]]
        if not where:
            nf.append(q)
print('quoted pieces of 40 characters or more in the added lines:', n, '; not found in the thirteen sources:', len(nf))
for q in nf: print('   NOT FOUND:', q[:260])
