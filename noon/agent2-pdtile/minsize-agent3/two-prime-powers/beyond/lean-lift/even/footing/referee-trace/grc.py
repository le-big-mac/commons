"""gr.py: the referee's graph "a 'Given' of text A names text B" from gx.json (kinds italic, list, plain), with the form of each naming:
 own  : B's / B’s           from : From B / from B        path : B (`…`)        quot : "B"        head : B: at the head of a list part
 stmt : a statement word + B where B's own text heads a statement of that name and A's does not (given2's rule)
 bare : any other whole-word B that does not stand after a statement word or in a plural list of statement names
Compares with the author's graph3.json and with given2.json.  Writes gr.json."""
import re, json
from rlib import *
P = paths(); R = list(P); G = json.load(open('gx.json', encoding='utf-8'))
names = sorted(R, key=lambda x: -len(x)); ALT = '|'.join(re.escape(n) for n in names)
TOK = re.compile(r'(?<![A-Za-z0-9_/`.\-])(' + ALT + r')(?![A-Za-z0-9′⁺″‴_\-])')
KIND = r'(?:Theorem|Lemma|Corollary|Remark|Proposition|Statement|Fact|Rule|Tool)'
PLUR = re.compile(r'(?:Theorems|Lemmas|Corollaries|Remarks|Propositions|Statements|Facts|Rules|Tools)\s(?:[^\s,;.()"]+(?:,| and|, and| or)\s)*$')
SING = re.compile(KIND + r'\s$')
HEADS = {}
for r, p in P.items():
    hs = set()
    for l in raw(p).split('\n'):
        if l.lstrip().startswith('>'): continue
        for k, n in re.findall(r'\*\*(?:\d+\. )?(' + KIND + r')s? (' + ALT + r')(?![A-Za-z0-9])', l): hs.add((k, n))
    HEADS[r] = hs
import sys; KINDS = ('italic', 'list', 'plain', 'clause'); E = {}
for a, S in G.items():
    for s in S:
        if s['kind'] not in KINDS: continue
        txt = s['text']
        for m in TOK.finditer(txt):
            b = m.group(1)
            if b == a: continue
            pre = txt[max(0, m.start() - 90):m.start()]; post = txt[m.end():m.end() + 6]
            ms = re.search(r'(' + KIND + r')s?\s$', pre)
            if re.match(r"['’]s\b", post): form = 'own'
            elif re.search(r'\b[Ff]rom $', pre): form = 'from'
            elif post.startswith(' (`'): form = 'path'
            elif pre.endswith(('"', '“')) and post[:1] in ('"', '”'): form = 'quot'
            elif post.startswith(':') and re.search(r'(?:^|[-;.)] |\*\* ?)$', pre): form = 'head'
            elif ms or PLUR.search(pre):
                k = ms.group(1) if ms else None
                if ms and (k, b) in HEADS.get(b, ()) and (k, b) not in HEADS.get(a, ()): form = 'stmt'
                else: continue
            else: form = 'bare'
            E.setdefault((a, b), []).append((form, s['kind'], s['head'][:80], txt[max(0, m.start() - 110):m.end() + 150]))
mine_all = set(E); strict = {e for e, v in E.items() if any(f != 'bare' for f, *_ in v)}
g3 = json.load(open('/home/agent3/lean/lift-check/even/footing/trace/graph3.json', encoding='utf-8')); auth = {tuple(e) for e in g3['edges']}
d2 = json.load(open('/home/agent3/lean/lift-check/even/footing/given2.json', encoding='utf-8')); c2all = {(e['from'], e['to']) for e in d2['edges']}; c2 = {e for e in c2all if e[1] in P and e[0] in P}
d1 = json.load(open('/home/agent3/lean/lift-check/even/footing/given.json', encoding='utf-8')); c1all = {(e['from'], e['to']) for e in d1['edges']}; c1 = {e for e in c1all if e[1] in P and e[0] in P}
print('mine, every form:', len(mine_all), '| mine without the bare form:', len(strict))
print("author's graph3:", len(auth), '| given2: %d edges, %d among the 58' % (len(c2all), len(c2)), '| given: %d edges, %d among the 58' % (len(c1all), len(c1)))
def cmp(n1, A, n2, B): print('  %s and %s: both %d, %s only %d, %s only %d' % (n1, n2, len(A & B), n1, len(A - B), n2, len(B - A)))
cmp('mine(all)', mine_all, 'author', auth); cmp('mine(all)', mine_all, 'given2', c2); cmp('author', auth, 'given2', c2); cmp('mine(strict)', strict, 'author', auth); cmp('mine(strict)', strict, 'given2', c2); cmp('author', auth, 'given', c1); cmp('given2', c2, 'given', c1)
allthree = mine_all & auth & c2; anyone = mine_all | auth | c2
print('in all three:', len(allthree), '; in at least one:', len(anyone), '; on which two of the three differ:', len(anyone - allthree))
def scc(edges):
    adj = {}
    for a, b in edges: adj.setdefault(a, set()).add(b)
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
    return comps
for nm, ed in (('mine(all)', mine_all), ('mine(strict)', strict), ('author', auth), ('given2', c2)):
    print('groups in a circle,', nm, ':', scc(ed), '| pairs both ways:', sorted((a, b) for a, b in ed if (b, a) in ed and a < b))
diff = sorted(anyone - allthree)
json.dump({'edges_all': sorted(mine_all), 'edges_strict': sorted(strict), 'ctx': {a + '>' + b: v for (a, b), v in E.items()}, 'diff': [[a, b, (a, b) in mine_all, (a, b) in strict, (a, b) in auth, (a, b) in c2] for a, b in diff]}, open('gr_clause.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('DIFF (edge: mine-all, mine-strict, author, given2):')
for a, b in diff: print('  %s>%s %d%d%d%d' % (a, b, (a, b) in mine_all, (a, b) in strict, (a, b) in auth, (a, b) in c2), end='')
print()
