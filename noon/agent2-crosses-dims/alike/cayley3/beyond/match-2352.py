"""cubic/beyond/match-2352.py CENSUS-FILE FILLINGS-TABLE : THE MAKING HELD AGAINST THE LIST AT ITS ONE SIZE BELOW 5000 POINTS.
(Asked for by the page's plain reader at its eighteenth look, 17 December 2026: "is a network of 2,352 points among the 593?
That would check the making against the list.")

The search with twelve cosets (fast-order.py) found data whose group has 2,352 elements.  A connected Cayley graph with three
neighbours on 2,352 points must be a line of the census's file cubiccay_2352.s6, if the census is whole; and as it covers the
Coxeter graph it can be filled, so it must be one of the lines for which a filling is kept (public/fillings.tsv.xz).  Here:
  1. every data of three hub cosets whose group on the cosets has at most 108 elements and whose group has 2,352 elements
     (by fast-order.py's own definitions, run up to where its search begins) is taken, its graph BUILT AND CHECKED by
     data-search.py's function (as check-12.py does for one of them);
  2. the graphs are sorted into classes of graphs that are the same but for the names of their points, by the search below;
  3. each class is held against the census's lines at 2,352 points that have a kept filling (and, if none of those fits,
     against every line of the file).
"The same but for the names of the points" is decided exactly: a one-to-one map of the points is FOUND (colour refinement of
both graphs together, with points individualised one after another and every choice tried) and then CHECKED FROM THE DEFINITION
(the three neighbours of every point go onto the three neighbours of its image).  A "yes" rests on that check alone.  A "no"
rests on the search having tried everything from the built graph's point 0 and the other graph's point 0.  That is enough
without leaning on anything about the other graph: the built graph looks the same from every point (build_and_check has
checked that left multiplication by each step is a symmetry, and its points are the products of the steps), so if there is
any such map there is one that takes point 0 to the other graph's point 0 (put a symmetry of the built graph before it).
(A first try of this program tried point 0 on every point of the other graph; it was stopped after some minutes as needlessly
slow: match-2352.stopped-first-try.out.)
CENSUS-FILE is the census's cubiccay_2352.s6 (its author's; read as data, never run); FILLINGS-TABLE is public/fillings.tsv.xz."""
import collections, json, lzma, sys, time
B = '/home/agent2/cayley-census/cubic/beyond/'; CENSUS, TABLE = sys.argv[1], sys.argv[2]; argv0 = list(sys.argv)
src = open(B + 'fast-order.py', encoding='utf-8').read(); mark = 't0 = time.time(); tally = {}; skipped = 0'; assert src.count(mark) == 1
sys.argv = ['fast-order.py', '3', '108']; exec(compile(src[:src.index(mark)], 'fast-order.py (its definitions)', 'exec')); sys.argv = argv0
SIZE = 2352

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
    for a, b_ in edges: nb[a].append(b_); nb[b_].append(a)
    assert all(len(set(x)) == 3 and v_ not in x for v_, x in enumerate(nb)), 'not three different neighbours at every point'
    return nb

def refine2(A, Bg, ca, cb):
    """colour refinement of both graphs together, with the same names; None if they come apart."""
    n = len(A); k = -1
    while True:
        sa = [(ca[v],) + tuple(sorted(ca[u] for u in A[v])) for v in range(n)]; sb = [(cb[v],) + tuple(sorted(cb[u] for u in Bg[v])) for v in range(n)]
        if collections.Counter(sa) != collections.Counter(sb): return None
        names = {s: i for i, s in enumerate(sorted(set(sa)))}; ca = [names[s] for s in sa]; cb = [names[s] for s in sb]
        if len(names) == k: return ca, cb
        k = len(names)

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
    """a one-to-one map of A's points onto Bg's that carries neighbours onto neighbours, checked from the definition; or None.
    A MUST LOOK THE SAME FROM EVERY POINT (see the head): only maps of point 0 onto point 0 are tried."""
    n = len(A)
    if len(Bg) != n: return None
    ca = [0] * n; ca[0] = 1; cb = [0] * n; cb[0] = 1; m = same_from(A, Bg, ca, cb)
    if m is not None: assert sorted(m) == list(range(n)) and all(sorted(m[u] for u in A[v]) == sorted(Bg[m[v]]) for v in range(n))          # the check from the definition, once more, in one place
    return m

t0 = time.time(); found = []; nsk = 0
for kind in ('I', 'II'):
    for S, INVS, perm in skeletons(kind):
        nsk += 1; PG = coset_group(S, perm, 108)
        if PG is None: continue
        for h in hs(S, INVS, perm):
            if order_of(S, h, PG) == SIZE: found.append((kind, S, INVS, {s: list(perm[s]) for s in S}, dict(h), len(PG[0])))
tab = [l.rstrip('\n').split('\t') for l in open(B + 'fast-order-3.tsv', encoding='utf-8')][1:]; told = {r[0]: int(r[4]) for r in tab if int(r[3]) == SIZE}
got = collections.Counter(f[0] for f in found)
print('three hub cosets, groups on the cosets of at most 108 elements: %d skeletons looked at; data whose group has %d elements: %d of kind I and %d of kind II (the search\'s table fast-order-3.tsv says %s and %s) (%.0f s)' % (nsk, SIZE, got['I'], got['II'], told.get('I'), told.get('II'), time.time() - t0), flush=True)
assert dict(got) == told, 'the data found here are not the search\'s'
classes = []; t1 = time.time()
for kind, S, INVS, perm, h, P in found:
    gens = group_gens(S, INVS, perm, h); nbr, code = build_and_check(S, perm, h, gens, SIZE); nbr = [list(x) for x in nbr]
    for cl in classes:
        if same(nbr, cl['graph']) is not None: cl['data'][kind] += 1; break
    else: classes.append({'graph': nbr, 'data': collections.Counter({kind: 1}), 'P': P})
print('all %d graphs BUILT AND CHECKED (three neighbours, connected, the group acts by symmetries that move every point, the map onto the Coxeter graph a covering, the filling pulled back a perfect packing); but for the names of their points they are %d graph%s (%.0f s)' % (len(found), len(classes), '' if len(classes) == 1 else 's', time.time() - t1), flush=True)
rows = [l.split('\t') for l in lzma.open(TABLE, 'rt', encoding='utf-8').read().split('\n') if l]; filled = sorted(int(r[1]) for r in rows if r[0] == 'cubiccay_%d.s6' % SIZE)
lines = open(CENSUS, 'rb').read().split(b'\n'); lines = [l for l in lines if l.strip()]
print('the census\'s file for %d points has %d lines; a filling is kept for %d of them: lines %s' % (SIZE, len(lines), len(filled), ', '.join(map(str, filled))), flush=True)
kept = json.load(open(B + 'check-12.kind-I.%d-points.h-3.packing.json' % SIZE))['neighbours']; hit_all = True
for no, cl in enumerate(classes, 1):
    t2 = time.time(); hits = [ln for ln in filled if same(cl['graph'], decode(lines[ln - 1])) is not None]; where = 'among the lines with a kept filling'
    if not hits:
        hits = [ln for ln in range(1, len(lines) + 1) if ln not in filled and same(cl['graph'], decode(lines[ln - 1])) is not None]; where = 'among the lines WITHOUT a kept filling'
    isk = same(cl['graph'], kept) is not None
    print('graph %d (made by %d data of kind I and %d of kind II; %s): the same, but for the names of its points, as the census\'s line%s %s (%s; every other such line tried and not the same) (%.0f s)' % (no, cl['data']['I'], cl['data']['II'], 'it is the graph kept in check-12.kind-I.%d-points.h-3.packing.json' % SIZE if isk else 'not the graph kept in check-12\'s file', '' if len(hits) == 1 else 's', ', '.join(map(str, hits)) if hits else 'NONE', where, time.time() - t2), flush=True)
    hit_all = hit_all and len(hits) == 1 and where == 'among the lines with a kept filling'
print('EVERY GRAPH OF %d POINTS THAT THE SEARCH MADE IS ONE LINE OF THE CENSUS, AND A LINE WITH A KEPT FILLING: %s' % (SIZE, 'YES' if hit_all else 'NO'))
print('done (%.0f s)' % (time.time() - t0))
