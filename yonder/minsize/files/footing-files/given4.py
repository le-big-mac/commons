"""agent3, 2 December 2026.  The "Given" lines of the final texts under even/, read by program: for each final text the
stretches in italics that begin "Given", the statement each stands under, the other texts that each names, and the
sentences of a "Given" that name one of the three joined values (for eighteen, twenty, twenty-two elements).
Writes given4.json and prints a summary.  It reads names; it does not read what a statement needs.
Second version (given.py is kept as the brief of the role "trace" names it): a text is also counted as named where a
"Given" has a statement that carries its name ("Theorem R1444 (i)", as the joining texts write), unless the text that
is read has a statement of that name itself ("Theorem R884" in T20, "Proposition T24" in N24).
Third version, after the look-up of the role "trace" showed what the pattern missed: a text is also named by
"From T21 (…)", by its name before a path in backticks, by its name in quotation marks and by a range ("T12 to
T17"); a stretch may begin "GIVEN" in capitals; and a stretch in italics no longer ends at a bold inside it.
Fourth version, after the look-up's author met the same limit in its own program: a line written "*Given:*" with
the content after the closing star is read to the end of its paragraph (the look-up's author counted 17 such lines in 11 texts;
this program reads 19 on: the reader of the numbers of section 49 counted them by its rule).
usage: given4.py"""
import glob, io, json, os, re
E = os.path.expanduser('~/lean/lift-check/even/')
SKIP = ('keven', 'kodd', 'kodd2', 'kodd3', 'kodd4', 'kpairs', 'kwall', 'footing')
files = [f for f in sorted(glob.glob(E + '*/*/result.final.md')) if f[len(E):].split('/')[0] not in SKIP]
ROLE = {f: f[len(E):].split('/')[1].upper().replace('R14A', 'R14a').replace('R16A', 'R16a').replace('R16B', 'R16b').replace('R18A', 'R18a').replace('R18B', 'R18b').replace('R20A', 'R20a').replace('R20B', 'R20b').replace('R20H', 'R20h').replace('Z20B', 'Z20b') for f in files}
NAMES = sorted(set(ROLE.values()) | {'Q3', 'Q1', 'Q2'}, key=lambda x: -len(x)); assert len(set(ROLE.values())) == len(files), 'two texts with one role name'
PAT = re.compile(r'(?<![A-Za-z0-9])(' + '|'.join(re.escape(n) for n in NAMES) + r')(?:[’\']s\b)|(?:From|from) (' + '|'.join(re.escape(n) for n in NAMES) + r')(?=[:,])')   # a text is named as an owner ("T18's Lemma"), or "From T21:", not as a bare word (statements carry texts' names: "Theorem R884" of T20, "Proposition T24" of N24)
KIND = r'(?:Theorems?|Lemmas?|Propositions?|Corollar(?:y|ies)|Statements?|Remarks?)'
PAT2 = re.compile(r'(?:([A-Z][A-Za-z0-9]*)[’\']s )?(' + KIND + r') (' + '|'.join(re.escape(n) for n in NAMES) + r')(?![A-Za-z0-9’\'′″‴⁺])')
def heads(t):   # the statements that a text heads in bold under a text's name, outside quoted blocks (lines that begin with '>')
    hs = set()
    for l in t.split('\n'):
        if l.lstrip().startswith('>'): continue
        for k, n in re.findall(r'\*\*(?:\d+\. )?(' + KIND + r') (' + '|'.join(re.escape(x) for x in NAMES) + r')(?![A-Za-z0-9])', l): hs.add((k.rstrip('s'), n))
    return hs
HEADS = {}
JV = re.compile(r'β\((18|20|22)\)|\bb\((18|20|22)\)|\b(57604|219190|836930)\b|as the briefs? gives?|joined value')
def norm(s): return re.sub(r'\s+', ' ', s)
ALT = '|'.join(re.escape(n) for n in NAMES)
PAT3 = re.compile(r'(?:From|from) (' + ALT + r')(?![A-Za-z0-9′″‴⁺])|(?<![A-Za-z0-9])(' + ALT + r') \(`|["“](' + ALT + r')["”]')
RANGE = re.compile(r'(?<![A-Za-z0-9])T(\d\d) to T(\d\d)(?![A-Za-z0-9])')
out = {'texts': [], 'edges': [], 'joined': []}; OWN = {}; NSHORT = [0]
for f in files: HEADS[ROLE[f]] = heads(io.open(f, encoding='utf-8').read())
for f in files:
    t = io.open(f, encoding='utf-8').read(); me = ROLE[f]; title = t.split('\n', 1)[0].lstrip('# ').strip()
    paras = [p for p in re.split(r'\n\s*\n', t)]
    own = HEADS[me]
    if own: OWN[me] = sorted('%s %s' % h for h in own)
    def names(gtxt):
        got = set(u or v for u, v in PAT.findall(gtxt)) | {a or b or c for a, b, c in PAT3.findall(gtxt)}
        for lo, hi in RANGE.findall(gtxt): got |= {'T%d' % k for k in range(int(lo), int(hi) + 1) if 'T%d' % k in ROLE.values()}
        got.discard(me)
        for owner, k, x in PAT2.findall(gtxt):   # a statement that carries a text's name and has no owner before it: that text's, if that text heads it and this text does not
            k = k.rstrip('s')
            if not owner and x != me and (k, x) in HEADS.get(x, ()) and (k, x) not in own: got.add(x)
        return sorted(got)
    ng = 0; named = {}
    for p in paras:
        q = norm(p).replace('**', '\x01')
        for m in list(re.finditer(r'\*Given[^*:]{0,80}:(.*?)\*', q)) + list(re.finditer(r'(?<![A-Za-z])GIVEN ([^.;:]{10,400})[.;:]', q)):
            ng += 1; g = m.group(1)
            if len(g.strip()) < 3 and m.group(0).startswith('*Given'): g = q[m.end():]; NSHORT[0] += 1   # "*Given:*" with its content after the star: the rest of the paragraph
            head = re.findall(r'\x01([^\x01*]{2,120}?)\x01', q[:m.start()]); st = head[-1].strip().rstrip('.') if head else '(no head in its paragraph)'
            g = g.replace('\x01', '')
            for x in names(g):
                if x != me: named.setdefault(x, []).append(st)
            if JV.search(g):
                for s in re.split(r'(?<=[.;]) ', g):
                    if JV.search(s): out['joined'].append({'text': me, 'statement': st, 'sentence': s.strip()[:600]})
    # the text's own list of what it is given: a paragraph that begins with a bold "Given", with the list lines after it; and plain "Given:" in list lines
    L = t.split('\n'); nl = 0
    for i, l in enumerate(L):
        blocks = []
        if re.match(r'\s*\*\*Given\b', l):
            j = i + 1
            while j < len(L) and (L[j].strip() == '' or L[j].lstrip().startswith(('- ', '* ', '  '))) and j - i < 80: j += 1
            blocks.append(('the text\'s list of what it is given', norm(' '.join(L[i:j]))))
        elif re.match(r'\s*- ', l) and re.search(r'(?<!\*)\bGiven: ', l):
            hd = re.findall(r'\*\*([^*]{2,100}?)\*\*', l); blocks.append((hd[0].strip() if hd else '(a list line)', norm(l[l.index('Given: '):])))
        for st, gtxt in blocks:
            nl += 1
            for x in names(gtxt):
                if x != me: named.setdefault(x, []).append(st)
            if JV.search(gtxt):
                for sn in re.split(r'(?<=[.;]) ', gtxt):
                    if JV.search(sn): out['joined'].append({'text': me, 'statement': st, 'sentence': sn.strip()[:600]})
    # a joining text heads each statement that it joins with a line "(k) The row …: ROLE, Statement …": its theorem is given these
    nj = 0
    if me.startswith('J'):
        for k, x in re.findall(r'(?m)^\*\*\((\d+)[′]*\) [^:\n]*: ([A-Z][A-Za-z0-9]*), ', t):
            assert x in ROLE.values(), (me, k, x); named.setdefault(x, []).append('the statement (%s) that it joins' % k); nj += 1
        assert nj >= 5, (me, nj)
    out['texts'].append({'role': me, 'path': f[len(E):], 'words': len(t.split()), 'title': title[:200], 'given_stretches': ng, 'given_lists': nl, 'joined_blocks': nj})
    full = norm(t)
    for mm in re.finditer(r'[^.;]*(?:β\((?:18|20|22)\)|\bb\((?:18|20|22)\))[^.;]*[.;]', full): out.setdefault('anywhere', []).append({'text': me, 'sentence': mm.group(0).strip()[:500]})
    for x, sts in sorted(named.items()): out['edges'].append({'from': me, 'to': x, 'statements': sorted(set(sts))[:12], 'count': len(sts)})
out['own_names'] = OWN
json.dump(out, open('given4.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out['texts']), 'texts;', sum(x['given_stretches'] for x in out['texts']), '"Given" stretches in italics and', sum(x['given_lists'] for x in out['texts']), 'lists or list lines;', [x['role'] for x in out['texts'] if x['given_lists'] == 0], 'have no list;', len(out['edges']), 'edges (a "Given" of the first names the second);', len(out['joined']), 'sentences of a "Given" that name a joined value or its number')
print('lines "*Given:*" read to the end of their paragraph:', NSHORT[0])
roles = [x['role'] for x in out['texts']]; known = set(roles)
print('named but not among the texts read:', sorted({e['to'] for e in out['edges']} - known))
# a circle?  (a text is older than every text that names it, if the names are of statements taken)
adj = {}
for e in out['edges']:
    if e['to'] in known: adj.setdefault(e['from'], set()).add(e['to'])
both = sorted((a, b) for a in adj for b in adj[a] if a in adj.get(b, ()) and a < b); print('pairs that name each other:', both)
by = {}
for j in out['joined']: by.setdefault(j['text'], 0); by[j['text']] += 1
print('texts with such sentences:', sorted(by.items()))
aw = {}
for j in out.get('anywhere', []): aw[j['text']] = aw.get(j['text'], 0) + 1
print('sentences ANYWHERE in a text with β(18), β(20), β(22) or b(18), b(20), b(22):', sorted(aw.items()))
# strongly connected parts of the graph of names
import sys; sys.setrecursionlimit(10000)
idx = {}; low = {}; st = []; on = set(); comps = []; c = [0]
def sc(v):
    idx[v] = low[v] = c[0]; c[0] += 1; st.append(v); on.add(v)
    for w in adj.get(v, ()):
        if w not in idx: sc(w); low[v] = min(low[v], low[w])
        elif w in on: low[v] = min(low[v], idx[w])
    if low[v] == idx[v]:
        comp = []
        while True:
            w = st.pop(); on.discard(w); comp.append(w)
            if w == v: break
        if len(comp) > 1: comps.append(sorted(comp))
for v in sorted(known):
    if v not in idx: sc(v)
print('groups of texts that name each other in a circle:', comps)
