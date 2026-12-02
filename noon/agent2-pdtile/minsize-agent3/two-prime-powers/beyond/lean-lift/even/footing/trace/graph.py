"""The graph "a 'Given' stretch of text A names text B" over the 58 texts, by my own pattern (gv.json stretches):
a role name as a whole token, not straight after a statement word (Theorem R884, Lemma U20, Proposition T24 are statements, not texts)
and not followed by a mark that makes it a statement's name (N22c, R884′, U22c).  Compares with given.json; looks for circles.
Writes graph.json."""
import re, json, sys
from lib58 import *
P = paths(); R = list(P)
G = json.load(open('gv.json', encoding='utf-8'))
names = sorted(R, key=lambda x: -len(x))
KIND = r'(?:Theorem|Theorems|Lemma|Lemmas|Corollary|Remark|Remarks|Proposition|Statement|Fact|Rule|role|Role|roles)'
TOK = re.compile(r'(?<![A-Za-z0-9_/`.])(' + '|'.join(re.escape(n) for n in names) + r')(?![A-Za-z0-9′⁺″‴_*])')
def named(txt, me):
    res = {}
    for m in TOK.finditer(txt):
        x = m.group(1)
        if x == me: continue
        pre = txt[max(0, m.start() - 14):m.start()]
        if re.search(KIND + r'\s$', pre): continue
        res.setdefault(x, []).append(txt[max(0, m.start() - 60):m.end() + 90])
    return res
E = {}
for a, S in G.items():
    for s in S:
        for b, ctxs in named(s['text'], a).items():
            E.setdefault((a, b), []).extend((s['head'][:100], c) for c in ctxs)
mine = set(E)
d = json.load(open('/home/agent3/lean/lift-check/even/footing/given.json', encoding='utf-8'))
theirs = {(e['from'], e['to']) for e in d['edges'] if e['to'] in P}
print('my pattern:', len(mine), 'edges; given.py:', len(theirs), 'edges among the 58 (', len(d['edges']), 'with Q1, Q2, Q3 );', 'both:', len(mine & theirs), '; mine only:', len(mine - theirs), '; theirs only:', len(theirs - mine))
json.dump({'edges': sorted(mine), 'ctx': {a + '>' + b: v for (a, b), v in E.items()}, 'mine_only': sorted(mine - theirs), 'theirs_only': sorted(theirs - mine)}, open('graph.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('mine only:', ' '.join(a + '>' + b for a, b in sorted(mine - theirs)))
print('theirs only:', ' '.join(a + '>' + b for a, b in sorted(theirs - mine)))
def circles(edges):
    adj = {}
    for a, b in edges: adj.setdefault(a, set()).add(b)
    # Kahn: peel texts that name nothing left
    left = set(R); order = []
    while True:
        free = sorted(v for v in left if not (adj.get(v, set()) & left))
        if not free: break
        order += free; left -= set(free)
    pairs = sorted((a, b) for a, b in edges if (b, a) in edges and a < b)
    return left, pairs, order
for nm, ed in (('mine', mine), ('given.py', theirs), ('union', mine | theirs)):
    left, pairs, order = circles(ed)
    print(nm, ': texts left after peeling (in or behind a circle):', sorted(left), '; pairs that name each other:', pairs)
