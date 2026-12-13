# covers.py : do the thirteen census graphs with a perfect code times P_3 (up to 490 vertices) all COVER the Coxeter graph?  A covering is a map
# of vertices under which the three neighbours of each vertex go one-to-one onto the three neighbours of its image.  If X covers the Coxeter
# graph, the Coxeter graph's four classes lift to X; the question is whether the thirteen arise in no other way.
# A plain search: vertex 0 goes to vertex 0 (both graphs are vertex-transitive), and the map is grown along the edges.
import itertools, re, sys
sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read')
sys.setrecursionlimit(100000)
hits = [tuple(int(x) for x in m) for m in re.findall(r'HIT: CVT\[(\d+),(\d+)\]', open('/home/agent2/crosses-dims/groups/census-gac-490.out').read())]
graphs = {(n, idx): nb for n, idx, cay, girth, nb in cr.rows('/home/agent2/crosses-dims-data/cvt-census/main_Graph.first120MB.txt') if (n, idx) in set(hits)}
C = graphs[(28, 6)]
def covering(X, C):
    n = len(X); img = [None] * n; img[0] = 0; seq = [0]; steps = [0]
    def ok(v):
        # the images of v's mapped neighbours are different neighbours of v's image
        ims = [img[u] for u in X[v] if img[u] is not None]
        return len(set(ims)) == len(ims) and all(i in C[img[v]] for i in ims)
    def rec(ptr):
        steps[0] += 1
        if steps[0] > 2000000: raise TimeoutError
        while ptr < len(seq) and all(img[u] is not None for u in X[seq[ptr]]): ptr += 1
        if ptr == len(seq): return True
        v = seq[ptr]; free = [u for u in X[v] if img[u] is None]; rest = [c for c in C[img[v]] if c not in [img[u] for u in X[v] if img[u] is not None]]
        if len(rest) != len(free): return False
        for perm in itertools.permutations(rest):
            for u, c in zip(free, perm): img[u] = c
            if all(ok(u) and all(img[x] is None or ok(x) for x in X[u]) for u in free):
                seq.extend(free)
                if rec(ptr): return True
                del seq[len(seq) - len(free):]
            for u in free: img[u] = None
        return False
    try: found = rec(0)
    except TimeoutError: return 'GAVE UP'
    if not found or any(i is None for i in img): return None
    assert all(sorted(img[u] for u in X[v]) == sorted(C[img[v]]) for v in range(n))
    return img
res = []
for key in hits:
    r = covering(graphs[key], C); res.append((key, 'GAVE UP' if r == 'GAVE UP' else ('covers the Coxeter graph' if r else 'does NOT cover it')))
    print('CVT[%d,%d]: %s' % (key + (res[-1][1],)), flush=True)
print('of the %d graphs: %d cover the Coxeter graph, %d do not, %d not decided' % (len(res), sum(1 for r in res if r[1].startswith('covers')), sum(1 for r in res if 'NOT' in r[1]), sum(1 for r in res if r[1] == 'GAVE UP')))
