# Referee j22a, second look: which quotations of the revised text are not whole in the copy as
# at the second looks of the text they stand in (blocks and curly quotations; the cut heads
# with "…" of the text's own list left out).
import re, os
E = '/home/agent3/lean/lift-check/even/'
def norm(s): return re.sub(r'\s+', ' ', s).strip()
def rd(p): return open(p, encoding='utf-8').read()
dirs = {'T22': 'round22/t22/', 'R18a': 'round22/r18a/', 'R1444': 'round22/r1444/', 'R1264': 'round22/r1264/',
 'R1084': 'round22/r1084/', 'R1066': 'round22/r1066/', 'R886': 'round22/r886/', 'N22': 'round23/n22/',
 'T18': 'round19/t18/', 'T20': 'round20/t20/', 'R10': 'rows18/r10/', 'R14a': 'rows18/r14a/', 'R8': 'rows18/r8/',
 'T14': 'fifteen/t14/', 'R16a': 'round20/r16a/', 'R1064': 'round20/r1064/', 'R866': 'round20/r866/', 'R18b': 'round22/r18b/'}
F = {}; S = {}
for k, d in dirs.items():
    F[k] = norm(rd(E + d + 'result.final.md'))
    p = E + d + 'result.as-at-second-look.md'
    S[k] = norm(rd(p)) if os.path.exists(p) else None
print('texts held with a copy as at the second looks:', [k for k in S if S[k] is not None], '; without:', [k for k in S if S[k] is None])
J = rd(E + 'roundj/j22/result.as-at-second-look.md').split('\n')
lo = [i for i, l in enumerate(J, 1) if l.startswith('**Newer than the second looks**')][0]
hi = [i for i, l in enumerate(J, 1) if l.startswith('## 5.')][0]
n = 0; bad = []
seen = set()
for i, l in enumerate(J, 1):
    if lo <= i < hi: continue                      # the text's own list (it quotes clauses again)
    qs = []
    if l.startswith('> '): qs.append(norm(l[2:]))
    for m in re.finditer(r'“([^”]*)”', l): qs.append(norm(m.group(1)))
    for q in qs:
        if q in seen or len(q) < 12: continue
        where = [k for k in F if q in F[k] and S[k] is not None]
        if not where: continue
        seen.add(q); n += 1
        if all(q not in S[k] for k in where):
            bad.append((i, where, q))
print('different quotations (12 characters or more, outside the text\'s own list) that stand in a final text with such a copy:', n)
print('of them whole in NO second-look copy of a text they stand in:', len(bad))
for i, w, q in bad:
    print('  line %3d %-12s «%s»' % (i, ','.join(w)[:12], q[:120]))
