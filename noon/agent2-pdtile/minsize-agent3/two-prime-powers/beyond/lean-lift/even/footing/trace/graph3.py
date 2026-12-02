"""As graph.py, with one more exclusion: a role name inside a list of statement names after a plural statement word
("Propositions T24 and P24", "Lemmas S24, F24, Propositions P24, A24′").  Prints the strongly connected groups and the edges inside them. Writes graph3.json."""
import re, json, sys
from lib58 import *
P = paths(); R = list(P)
G = json.load(open('gv.json', encoding='utf-8'))
names = sorted(R, key=lambda x: -len(x))
KIND = r'(?:Theorem|Lemma|Corollary|Corollaries|Remark|Proposition|Statement|Fact|Rule|[Rr]ole|Tool)s?'
TOK = re.compile(r'(?<![A-Za-z0-9_/`.])(' + '|'.join(re.escape(n) for n in names) + r')(?![A-Za-z0-9′⁺″‴_*])')
LIST = re.compile(r"(?:" + KIND + r"\s|(?:Theorems|Lemmas|Corollaries|Remarks|Propositions|Statements|Facts|Rules|Tools)\s(?:[^\s,;.()\"]+(?:,| and|, and| or)\s)*)$")
def named(txt, me):
    res = {}
    for m in TOK.finditer(txt):
        x = m.group(1)
        if x == me: continue
        if not re.match(r"['’]s\b| \(`", txt[m.end():m.end() + 3]) and LIST.search(txt[max(0, m.start() - 80):m.start()]): continue
        res.setdefault(x, []).append(txt[max(0, m.start() - 70):m.end() + 110])
    return res
E = {}
for a, S in G.items():
    for s in S:
        for b, ctxs in named(s['text'], a).items():
            E.setdefault((a, b), []).extend((s['kind'], s['head'][:100], c) for c in ctxs)
mine = set(E)
d = json.load(open('/home/agent3/lean/lift-check/even/footing/given.json', encoding='utf-8'))
theirs = {(e['from'], e['to']) for e in d['edges'] if e['to'] in P}
print('my pattern:', len(mine), 'edges; given.py:', len(theirs), 'among the 58 (', len(d['edges']), 'with the three older texts); both:', len(mine & theirs), '; mine only:', len(mine - theirs), '; given.py only:', len(theirs - mine))
print('given.py only:', sorted(theirs - mine))
print('mine only:', ' '.join(a + '>' + b for a, b in sorted(mine - theirs)))
json.dump({'edges': sorted(mine), 'ctx': {a + '>' + b: v for (a, b), v in E.items()}, 'mine_only': sorted(mine - theirs), 'theirs_only': sorted(theirs - mine)}, open('graph3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
adj = {}
for a, b in mine: adj.setdefault(a, set()).add(b)
idx = {}; low = {}; st = []; on = set(); comps = []; c = [0]
def sc(v):
    idx[v] = low[v] = c[0]; c[0] += 1; st.append(v); on.add(v)
    for w in sorted(adj.get(v, ())):
        if w not in idx: sc(w); low[v] = min(low[v], low[w])
        elif w in on: low[v] = min(low[v], idx[w])
    if low[v] == idx[v]:
        comp = []
        while True:
            w = st.pop(); on.discard(w); comp.append(w)
            if w == v: break
        if len(comp) > 1: comps.append(sorted(comp))
for v in R:
    if v not in idx: sc(v)
print('groups that name each other in a circle:', comps)
for comp in comps:
    print('edges inside', comp, ':', sorted((a, b) for a, b in mine if a in comp and b in comp))
print('pairs that name each other:', sorted((a, b) for a, b in mine if (b, a) in mine and a < b))
