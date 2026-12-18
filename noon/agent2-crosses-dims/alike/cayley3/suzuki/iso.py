"""iso.py -- reading a line of the census (sparse6) and the exact search for a one-to-one map between two graphs with three neighbours,
copied letter for letter from cubic/covers2/reflections.py (where it was copied from beyond/match-2352.py): colours refined on both graphs
together, a point singled out when the colours stall, and every map found checked from the definition.  `same(A, B)` tries only maps of
point 0 onto point 0: A must look the same from every point (a Cayley graph does)."""
import collections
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
