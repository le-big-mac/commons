"""cubic/covers2/reflections.py CENSUS-FOLDER FILLINGS-TABLE : THE CHECKER'S MAKING, MADE AGAIN BY MY OWN PROGRAM (17 December 2026, the same
hour as its fifth report, reader/check-B-fifth-report.md).

The making is the checker's.  The Coxeter graph Z has symmetries of order two that take point 0 to a neighbour; take three,
a, b, c, one for each of the three neighbours.  Pair them with three reflections of a ring of m points, i -> 0 - i, 1 - i,
2 - i (counted round the ring).  The pairs (a, first), (b, second), (c, third) generate a group G; an element is a symmetry
of Z together with a move of the ring.  The Cayley graph of G with these three steps (from g to g.s, s done first, then g)
covers Z: g goes to the point where its symmetry carries point 0.  So it can be filled.  The checker found that G has
336 x m elements for m = 3 to 30 and gave the reason (the two groups share only the sign).

Here, for every such triple and every m from 3 to 30: the elements listed; their number against 336 x m; three different
neighbours, each step undone by itself; the map a covering of Z by the definition; the filling of Z copied up a perfect
packing by the definition (data-search.py's own `check`), and none with a centre taken away.
For 336 x m below 5000 (m = 3 to 14) the graph must be a line of the census with a kept filling: each is MATCHED EXACTLY
against the census's lines of its size that have a kept filling (a one-to-one map found, then checked from the definition:
the search of beyond/match-2352.py, copied here).  And the graph for m = 15 is matched against the checker's own graph of
5,040 points (reader/check-B-printouts/fifth-look.the-making-with-reflections.printout.txt).
Written: reflections.tsv (triple, m, points, the census's line if below 5000) and the graph for m = 15 of the first triple
with its filling (reflections.5040-points.h-3.packing.json)."""
import collections, json, lzma, os, sys, time
B = '/home/agent2/cayley-census/cubic/beyond/'
src = open(B + 'data-search.py', encoding='utf-8').read(); mark = 't0 = time.time(); tally = {}; example = {}'; assert src.count(mark) == 1
_argv = sys.argv; sys.argv = ['data-search.py', '1']; exec(compile(src[:src.index(mark)], 'data-search.py (its definitions)', 'exec')); sys.argv = _argv
HC = '/home/agent2/cayley-census/cubic/covers2/'; CENSUS, TABLE = _argv[1], _argv[2]          # (set AFTER the exec: data-search.py's definitions have names of their own)
Z = [sorted(x) for x in C]; assert len(autos) == 336

def decode(line):
    s = line.strip().decode('ascii'); assert s[0] == ':', 'not a sparse6 line'; c = [ord(ch) - 63 for ch in s[1:]]
    if c[0] <= 62: n = c[0]; data = c[1:]
    else: n = (c[1] << 12) | (c[2] << 6) | c[3]; data = c[4:]
    kk = max(1, (n - 1).bit_length()); bits = [(y >> i) & 1 for y in data for i in (5, 4, 3, 2, 1, 0)]; v = 0; edges = []; i = 0
    while i + 1 + kk <= len(bits):
        flag = bits[i]; x = 0
        for t in bits[i + 1:i + 1 + kk]: x = (x << 1) | t
        i += 1 + kk
        if flag: v += 1
        if v >= n: break
        if x > v: v = x
        else: edges.append((x, v))
    nb = [[] for _ in range(n)]
    for a_, b_ in edges: nb[a_].append(b_); nb[b_].append(a_)
    assert all(len(set(x)) == 3 and v_ not in x for v_, x in enumerate(nb)); return nb
def refine2(A, Bg, ca, cb):
    n = len(A); kcl = -1
    while True:
        sa = [(ca[v],) + tuple(sorted(ca[u] for u in A[v])) for v in range(n)]; sb = [(cb[v],) + tuple(sorted(cb[u] for u in Bg[v])) for v in range(n)]
        if collections.Counter(sa) != collections.Counter(sb): return None
        names = {s: i for i, s in enumerate(sorted(set(sa)))}; ca = [names[s] for s in sa]; cb = [names[s] for s in sb]
        if len(names) == kcl: return ca, cb
        kcl = len(names)
def same_from(A, Bg, ca, cb):
    r = refine2(A, Bg, ca, cb)
    if r is None: return None
    ca, cb = r; n = len(A); cnt = collections.Counter(ca)
    if len(cnt) == n:
        pos = {c: v for v, c in enumerate(cb)}; m = [pos[c] for c in ca]
        return m if all(sorted(m[u] for u in A[v]) == sorted(Bg[m[v]]) for v in range(n)) else None
    c = min((x for x in cnt if cnt[x] > 1), key=lambda x: (cnt[x], x)); va = ca.index(c); new = n + len(cnt); ca2 = list(ca); ca2[va] = new
    for vb in [v for v in range(n) if cb[v] == c]:
        cb2 = list(cb); cb2[vb] = new; m = same_from(A, Bg, ca2, cb2)
        if m is not None: return m
    return None
def same(A, Bg):
    """a one-to-one map of A's points onto Bg's that carries neighbours onto neighbours, checked from the definition; or None.  A MUST LOOK THE SAME FROM EVERY POINT (a Cayley graph built here does): only maps of point 0 onto point 0 are tried."""
    n = len(A)
    if len(Bg) != n: return None
    ca = [0] * n; ca[0] = 1; cb = [0] * n; cb[0] = 1; m = same_from(A, Bg, ca, cb)
    if m is not None: assert sorted(m) == list(range(n)) and all(sorted(m[u] for u in A[v]) == sorted(Bg[m[v]]) for v in range(n))
    return m

ident = tuple(range(28)); invs = [al for al in autos if tuple(al) != ident and all(al[al[i]] == i for i in range(28))]
triples = [(a, b, c) for a in invs if a[0] == Z[0][0] for b in invs if b[0] == Z[0][1] for c in invs if c[0] == Z[0][2]]
print('the Coxeter graph: %d symmetries, %d of order two; triples of them that take point 0 to its three neighbours, one each: %d' % (len(autos), len(invs), len(triples)), flush=True)
rows = [l.split('\t') for l in lzma.open(TABLE, 'rt', encoding='utf-8').read().split('\n') if l]; filled = collections.defaultdict(list)
for r in rows: filled[int(r[2])].append(int(r[1]))
def build(tr, m):
    gens = [tuple(tr[j]) + tuple(28 + (j - i) % m for i in range(m)) for j in range(3)]; e = tuple(range(28 + m)); index = {e: 0}; elems = [e]; nbr = []
    for x in elems:
        row = []
        for s in gens:
            y = tuple(x[w] for w in s)          # s first, then x
            if y not in index: index[y] = len(elems); elems.append(y)
            row.append(index[y])
        nbr.append(row)
    n = len(elems); assert all(len(set(row)) == 3 and v not in row for v, row in enumerate(nbr)) and all(nbr[nbr[v][s]][s] == v for v in range(n) for s in range(3))
    p = [x[0] for x in elems]; assert set(p) == set(range(28)) and all(sorted(p[u] for u in nbr[v]) == Z[p[v]] for v in range(n))          # a covering, by the definition
    code = sorted((v, layer[p[v]]) for v in range(n) if p[v] in layer); assert check(nbr, 3, code) and not check(nbr, 3, code[1:])
    return nbr, code, p
t0 = time.time(); out = []; lines_cache = {}; orders_ok = True; first15 = None
ck = [l for l in open('/home/agent2/cayley-census/cubic/reader/check-B-printouts/fifth-look.the-making-with-reflections.printout.txt', encoding='utf-8').read().split('\n') if l.startswith('C3GRAPH ')]
theirs = json.loads(ck[0][len('C3GRAPH '):]); assert theirs['points'] == 5040 and theirs['m'] == 15
for ti, tr in enumerate(triples):
    for m in range(3, 31):
        nbr, code, p = build(tr, m); n = len(nbr); orders_ok = orders_ok and n == 336 * m; where = ''
        if n < 5000:
            if n not in lines_cache: lines_cache[n] = [l for l in open(os.path.join(CENSUS, 'cubiccay_%d.s6' % n), 'rb').read().split(b'\n') if l.strip()]
            hits = [ln for ln in filled[n] if same(nbr, decode(lines_cache[n][ln - 1])) is not None]; where = ','.join(map(str, hits)) if hits else 'NONE'
        if m == 15:
            where = 'the checker\'s graph' if same(nbr, theirs['neighbours']) is not None else 'not the checker\'s graph'
            if first15 is None: first15 = (ti, nbr, code, p, tr)
        out.append((ti, m, n, where))
    print('   triple %d: m = 3 to 30 done (%.0f s)' % (ti, time.time() - t0), flush=True)
with open(HC + 'reflections.tsv', 'w', encoding='utf-8') as f:
    f.write('triple\tm\tpoints\twhere\n')
    for r in out: f.write('%d\t%d\t%d\t%s\n' % r)
below = [r for r in out if r[2] < 5000]; lines_hit = collections.defaultdict(set)
for r in below: lines_hit[r[2]].add(r[3])
print('every group has 336 x m elements (%d triples, m = 3 to 30): %s; every map a covering and every copied filling a perfect packing by the definition (the program stops otherwise)' % (len(triples), orders_ok))
print('below 5000 points (m = 3 to 14): %d graphs; each is ONE line of the census with a kept filling: %s; the lines, by size: %s' % (len(below), all(r[3] != 'NONE' and ',' not in r[3] for r in below), {n: sorted(v) for n, v in sorted(lines_hit.items())}))
print('m = 15 (5,040 points): %s' % collections.Counter(r[3] for r in out if r[1] == 15).most_common())
ti, nbr, code, p, tr = first15
json.dump({'what': 'the checker\'s making with a ring of 15 points, made again by covers2/reflections.py (triple %d): a Cayley graph on %d points; the neighbours of a point in the order of the three steps' % (ti, len(nbr)), 'layers': 3, 'points': len(nbr), 'neighbours': nbr, 'centres': code, 'image of each point in the Coxeter graph': p, 'coxeter graph: the three neighbours of each of its 28 points': Z, 'a, b, c on the 28 points': [list(x) for x in tr], 'm': 15}, open(HC + 'reflections.5040-points.h-3.packing.json', 'w'))
print('done (%.0f s)' % (time.time() - t0))
