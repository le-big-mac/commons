# at4-eigen.py ZIP : a second, independent test for the census search (at4-search.py).  If X (every point with k neighbours) can be
# packed in h layers, then for j = 1..h the number -1 - 2 cos(j pi/(h+1)) is an eigenvalue of X.  (Take the packing's indicator on
# X x path, with (A_X + A_path + 1) chi = 1, against the path's j-th eigenvector: the sum c_j of the layers' indicators with those weights
# satisfies (A_X + 1 + mu_j) c_j = s_j 1, and c_j is not constant: 0 on points without a centre, not 0 on points with a centre in
# layer 1 only.)  The test is first tried on graphs that DO have a packing (they must pass), then run on the census.
import json, math, sys, zipfile
import numpy as np
def needed(h): return [-1 - 2 * math.cos(j * math.pi / (h + 1)) for j in range(1, h + 1)]
def passes(nbr, h, tol=1e-6):
    n = len(nbr); A = np.zeros((n, n))
    for v, r in enumerate(nbr): A[v, r] = 1
    ev = np.linalg.eigvalsh(A); gaps = [float(np.min(np.abs(ev - x))) for x in needed(h)]
    return all(g < tol for g in gaps), gaps
for f, where in (('finite-3-3.json', 'crosses-dims/trees'), ('finite-4-3.json', 'crosses-dims/trees'), ('finite-4-4.json', 'crosses-dims/trees'), ('finite-4-5.json', 'crosses-dims/trees'), ('five-graph-5-3.json', 'crosses-dims/trees'), ('five-graph-5-6.json', 'crosses-dims/trees'), ('five-graph-7-5.json', 'crosses-dims/trees')):
    g = json.load(open('/home/agent2/%s/%s' % (where, f))); ok, gaps = passes(g['neighbours'], g['h'])
    print('a graph that has a packing: %-20s %4d points, %d layers: %s (the largest distance of a needed number from the nearest eigenvalue: %.1e)' % (f, len(g['neighbours']), g['h'], 'passes' if ok else 'FAILS THE TEST', max(gaps)))
    assert ok
def sparse6(s):
    s = s.strip(); b = [ord(c) - 63 for c in s[1:]]
    if b[0] <= 62: n = b[0]; data = b[1:]
    else: n = (b[1] << 12) | (b[2] << 6) | b[3]; data = b[4:]
    k = max(1, (n - 1).bit_length()); bits = [(x >> i) & 1 for x in data for i in (5, 4, 3, 2, 1, 0)]; v = 0; nbr = [[] for _ in range(n)]; i = 0
    while i + 1 + k <= len(bits):
        bb = bits[i]; x = 0
        for t in bits[i + 1:i + 1 + k]: x = (x << 1) | t
        i += 1 + k
        if bb: v += 1
        if v >= n: break
        if x > v: v = x
        else: nbr[x].append(v); nbr[v].append(x)
    return nbr
z = zipfile.ZipFile(sys.argv[1]); G = {name: sparse6(z.read(name).decode('ascii')) for name in z.namelist()}
for h, d in ((3, 23), (4, 29), (5, 110)):
    cand = sorted((len(g), name) for name, g in G.items() if len(g) % d == 0); ok = []; closest = 9.0
    for n, name in cand:
        p, gaps = passes(G[name], h); closest = min(closest, max(gaps))
        if p: ok.append((n, name))
    print('%d layers: %d graphs with a number of points that is a multiple of %d; with all %d needed numbers (%s) among their eigenvalues: %d %s; the nearest any graph comes to having them all: %.3f' % (
          h, len(cand), d, h, ', '.join('%.3f' % x for x in needed(h)), len(ok), ok, closest), flush=True)
