# Pairs of verses of the Hebrew Bible that say the same thing in nearly the same words, found from the lemmas alone (no English is read).
# usage: python3 -I pairs.py DATA_DIR OUT_DIR [MINSIM, default 0.75] [MINW, default 6]   -> OUT_DIR/pairs.tsv, OUT_DIR/pairs.out
# Two verses are a pair when both have MINW words or more, they stand in different chapters, and the longest common subsequence of their lemmas is MINSIM or more of the longer verse.
# The search is exact.  Two such verses always share two neighbouring lemmas: if m words are common in order, the pairs of neighbours among them that are neighbours in both verses
# number at least 3m - 1 - (the two lengths), which is 1 or more whenever m is three quarters of the longer and the longer has six words or more.  So every verse is tried against
# every verse that shares a pair of neighbouring lemmas with it.  (The first finder asked two shared runs of four lemmas and missed one pair in eleven: the checker's design read, M3.)
# Where two or three Hebrew verses share one King James reference: in the Psalms the last is kept (the others are the psalm's title, which the English does not number);
# elsewhere (three places where the English joins two Hebrew verses) none is kept.
# A verse with more than MAXP partners is a formula and is left out with all its pairs.
import sys, os, re, collections, xml.etree.ElementTree as ET
DATA, OUT = sys.argv[1], sys.argv[2]; MINSIM = float(sys.argv[3]) if len(sys.argv) > 3 else 0.75; MINW = int(sys.argv[4]) if len(sys.argv) > 4 else 6; MAXP = 6
NS = '{http://www.bibletechnologies.net/2003/OSIS/namespace}'
BOOKS = 'Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal'.split()
vm = {}; partial = set()
for v in ET.parse(f'{DATA}/VerseMap.xml').getroot().iter('{http://www.APTBibleTools.com/namespace}verse'):
    if v.get('type') == 'full': vm[v.get('wlc')] = v.get('kjv')
    else: partial.add(v.get('wlc'))
ALL = []        # (King James reference, moved by the map?, lemmas, parsings), every verse
for b in BOOKS:
    for v in ET.parse(f'{DATA}/{b}.xml').getroot().iter(NS + 'verse'):
        ref = v.get('osisID')
        if ref in partial: continue
        kb, kc, kv = vm.get(ref, ref).split('.'); ws = [(re.sub(r'\s+', '', w.get('lemma') or ''), w.get('morph') or '') for w in v if w.tag == NS + 'w']
        ALL.append(((kb, int(kc), int(kv)), ref in vm, [l for l, m in ws], [m for l, m in ws]))
seen = collections.Counter(a[0] for a in ALL); doubled = sum(1 for n in seen.values() if n > 1); last = {a[0]: k for k, a in enumerate(ALL)}
keep = lambda k, a: seen[a[0]] == 1 or (a[0][0] == 'Ps' and last[a[0]] == k)
dropped = [a for k, a in enumerate(ALL) if not keep(k, a)]
V = [(a[0], a[2], a[3]) for k, a in enumerate(ALL) if keep(k, a) and len(a[2]) >= MINW]
still = collections.Counter(v[0] for v in V); assert max(still.values()) == 1, 'a King James reference still has two Hebrew verses'
idx = collections.defaultdict(list)
for i, (ref, lem, mor) in enumerate(V):
    for g in set(zip(lem, lem[1:])): idx[g].append(i)
def lcs(x, y):
    prev = [0] * (len(y) + 1)
    for a in x:
        cur = [0]
        for j, b in enumerate(y): cur.append(prev[j] + 1 if a == b else max(prev[j + 1], cur[j]))
        prev = cur
    return prev[-1]
bags = [collections.Counter(lem) for ref, lem, mor in V]; tried = 0; pairs = []
for i, (r1, l1, m1) in enumerate(V):
    cands = set()
    for g in set(zip(l1, l1[1:])): cands.update(j for j in idx[g] if j > i)
    n1 = len(l1); b1 = bags[i]
    for j in cands:
        r2, l2, m2 = V[j]; n2 = len(l2); big = max(n1, n2)
        if (r1[0], r1[1]) == (r2[0], r2[1]) or min(n1, n2) < MINSIM * big: continue
        b2 = bags[j]
        if sum(min(c, b2[l]) for l, c in b1.items()) < MINSIM * big: continue      # the common words, order apart, are an upper limit of the common words in order
        tried += 1; s = lcs(l1, l2) / big
        if s >= MINSIM: pairs.append((i, j, s, l1 == l2, l1 == l2 and m1 == m2))
deg = collections.Counter()
for i, j, *_ in pairs: deg[i] += 1; deg[j] += 1
formula = {i for i, d in deg.items() if d > MAXP}; kept = [p for p in pairs if p[0] not in formula and p[1] not in formula]
W = set(BOOKS[:12]); C = set(BOOKS[12:22]); co = lambda b: 'W' if b in W else 'C' if b in C else 'O'
BISH = {}
for name, bs in (('Parker', 'Gen Exod'), ('Pierson', 'Lev Num Job Prov'), ('Alley', 'Deut'), ('Davies', 'Josh Judg Ruth 1Sam 2Sam'), ('Sandys', '1Kgs 2Kgs 1Chr 2Chr'), ('unnamed (Ezra, Nehemiah, Esther)', 'Ezra Neh Esth'),
                 ('T.B. (Psalms)', 'Ps'), ('Perne', 'Eccl Song'), ('Horne', 'Isa Jer Lam'), ('Bentham', 'Ezek Dan'), ('Grindal', 'Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal')):
    for b in bs.split(): BISH[b] = name
order = lambda p: (BOOKS.index(V[p[0]][0][0]), V[p[0]][0][1], V[p[0]][0][2], BOOKS.index(V[p[1]][0][0]), V[p[1]][0][1], V[p[1]][0][2])
with open(f'{OUT}/pairs.tsv', 'w') as f:
    f.write('book1\tch1\tv1\tbook2\tch2\tv2\twords1\twords2\tsim\tsame_lemmas\tsame_forms\tkjv1\tkjv2\tbish1\tbish2\n')
    for i, j, s, e1, e2 in sorted(kept, key=order):
        (r1, l1, m1), (r2, l2, m2) = V[i], V[j]; f.write('\t'.join(str(x) for x in (*r1, *r2, len(l1), len(l2), f'{s:.3f}', int(e1), int(e2), co(r1[0]), co(r2[0]), BISH[r1[0]], BISH[r2[0]])) + '\n')
# groups: pairs of chapters that share a chapter, joined on (the ranges are drawn group by group)
par = {}
def find(x):
    while par.setdefault(x, x) != x: par[x] = par[par[x]]; x = par[x]
    return x
for i, j, *_ in kept: par[find((V[i][0][0], V[i][0][1]))] = find((V[j][0][0], V[j][0][1]))
grp = collections.Counter(find((V[i][0][0], V[i][0][1])) for i, j, *_ in kept); chp = set((V[i][0][0], V[i][0][1], V[j][0][0], V[j][0][1]) for i, j, *_ in kept)
out = [f'King James references given to two Hebrew verses: {doubled}; Hebrew verses left out for that (the title of a psalm, or both halves of a joined verse): {len(dropped)}, of which with {MINW} words or more: {sum(1 for a in dropped if len(a[2]) >= MINW)}',
       f'verses with {MINW} words or more: {len(V)}; pairs of verses tried in full: {tried}; pairs at {MINSIM} or more: {len(pairs)}; verses with more than {MAXP} partners, left out as formulas: {len(formula)}; pairs kept: {len(kept)}',
       f'pairs of chapters: {len(chp)}; groups of pairs of chapters that share a chapter: {len(grp)}; the largest groups, in pairs of verses: ' + ', '.join(str(n) for g, n in grp.most_common(6))]
cells = collections.Counter(); bk = collections.Counter(); ident = collections.Counter(); clusters = collections.defaultdict(set); books = collections.Counter(); identb = collections.Counter()
for i, j, s, e1, e2 in kept:
    r1, r2 = V[i][0], V[j][0]; k = 'one company' if co(r1[0]) == co(r2[0]) else 'two companies'; b = 'one reviser' if BISH[r1[0]] == BISH[r2[0]] else 'two revisers'; o = 'one book' if r1[0] == r2[0] else 'two books'
    cells[(k, b)] += 1; bk[tuple(sorted((r1[0], r2[0]), key=BOOKS.index))] += 1; ident[k] += e1; clusters[(k, b)].add((r1[0], r1[1], r2[0], r2[1])); books[(k, b, o)] += 1; identb[(k, o)] += e1
for (k, b), n in sorted(cells.items()): out.append(f'   King James {k}; Bishops\' {b}: {n} pairs in {len(clusters[(k, b)])} pairs of chapters; ' + ', '.join(f'{o} {books[(k, b, o)]}' for o in ('one book', 'two books')))
out.append('   with the very same lemmas: ' + '; '.join(f'{k}, {o}: {n}' for (k, o), n in sorted(identb.items())))
out.append('   by pair of books (ten pairs or more): ' + '; '.join(f'{a}-{b} {n}' for (a, b), n in bk.most_common() if n >= 10))
out.append('   pairs of one company in two books, by pair of books: ' + '; '.join(f'{a}-{b} {n}' for (a, b), n in bk.most_common() if a != b and co(a) == co(b)))
open(f'{OUT}/pairs.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
