# hinge-55.py : the test that the search on 55 points rests on, tried where it must come out.  The sieve of rings.py and rings2.py asks that
# the numbers -1 - 2 cos(i pi/(h+1)), i = 1..h, be eigenvalues of a graph that can be packed in h layers.  If one of them were NOT needed,
# "no graph passes" would prove nothing (the referee's answer, at its sixteenth look, to "one thing that could make it false").  So here is
# a graph on 55 points with six neighbours at every point that CAN be packed in four layers: graph-55-6-4.json, built by the recipe of the
# part on five neighbours or more (trees/five-configs.py 6 4, then trees/five-build.py).  This program checks its packing from the
# definition, and looks for the four numbers among its eigenvalues; and the same for three kept graphs with other numbers of neighbours and
# layers.  It also tells the points of the graph on 55 apart by their surroundings: first by the numbers of closed walks of 3 to 10 steps
# from a point back to itself (a symmetry keeps these), then by a point's class and the classes of its neighbours, again and again.  If all
# 55 come apart, the graph has no symmetry but the identity, as it must have none of order 11 if no graph of five rings of 11 passes the sieve.
import json, math, os, numpy as np
D = os.path.dirname(os.path.abspath(__file__)) + '/'
for name in ('graph-55-6-4.json', '../trees/finite-4-4.json', '../trees/five-graph-7-5.json', '../trees/five-graph-5-3.json'):
    d = json.load(open(D + name)); k, h, nb = d['k'], d['h'], d['neighbours']; n = len(nb); A = np.zeros((n, n))
    for v, r in enumerate(nb):
        assert len(r) == k and len(set(r)) == k and v not in r
        for u in r: A[v, u] = 1
    assert (A == A.T).all(); ev = np.linalg.eigvalsh(A); need = [-1 - 2 * math.cos(i * math.pi / (h + 1)) for i in range(1, h + 1)]
    code = {(v, z) for v, zs in enumerate(d['layers_with_a_code_vertex']) for z in zs}
    ok = all(sum(1 for c in [(v, z)] + [(u, z) for u in nb[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(n) for z in range(1, h + 1))
    far = max(float(np.min(np.abs(ev - x))) for x in need)
    print('%s: %d points, %d neighbours, %d layers, %d centres; every point of every layer covered exactly once: %s; the %d needed numbers %s: the farthest of them from an eigenvalue: %.1e' % (os.path.basename(name), n, k, h, len(code), ok, h, ', '.join('%.6f' % x for x in need), far))
    assert ok and far < 1e-9
    if n == 55:
        Pw = np.eye(n); walks = [[] for _ in range(n)]
        for r in range(1, 11):
            Pw = Pw @ A
            if r >= 3:
                for v in range(n): walks[v].append(int(round(Pw[v, v])))
        names = {s_: i for i, s_ in enumerate(sorted(set(map(tuple, walks))))}; col = [names[tuple(w)] for w in walks]
        for step in range(n):
            sig = [(col[v], tuple(sorted(col[u] for u in nb[v]))) for v in range(n)]; names = {s: i for i, s in enumerate(sorted(set(sig)))}; new = [names[s] for s in sig]
            if len(set(new)) == len(set(col)): break
            col = new
        print('   its points, told apart by their surroundings: %d classes of %d points%s' % (len(set(col)), n, ': no symmetry but the identity, so no symmetry of order 11' if len(set(col)) == n else ' (this does not decide whether it has a symmetry)'))
