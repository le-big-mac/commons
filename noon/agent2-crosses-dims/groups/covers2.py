# covers2.py : the same question as covers.py for the graphs it gave up on (and all thirteen again), by a search that keeps for every vertex of
# X the set of Coxeter vertices still open to it and cuts these sets down after every choice (as census-gac.py does for the classes).
import itertools, re, sys
sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read')
sys.setrecursionlimit(100000)
hits = [tuple(int(x) for x in m) for m in re.findall(r'HIT: CVT\[(\d+),(\d+)\]', open('/home/agent2/crosses-dims/groups/census-gac-490.out').read())]
graphs = {(n, idx): nb for n, idx, cay, girth, nb in cr.rows('/home/agent2/crosses-dims-data/cvt-census/main_Graph.first120MB.txt') if (n, idx) in set(hits)}
C = graphs[(28, 6)]; PERMS = [[tuple(1 << x for x in p) for p in itertools.permutations(C[c])] for c in range(28)]
def covering(X):
    n = len(X); FULL = (1 << 28) - 1; dom = [FULL] * n; dom[0] = 1
    def propagate(dom, queue):
        inq = set(queue)
        while queue:
            v = queue.pop(); inq.discard(v)
            a, b, c = X[v]; dv, da, db, dc = dom[v], dom[a], dom[b], dom[c]; nv = na = nb_ = nc = 0
            for c0 in range(28):
                if dv >> c0 & 1:
                    for p in PERMS[c0]:
                        if p[0] & da and p[1] & db and p[2] & dc: nv |= 1 << c0; na |= p[0]; nb_ |= p[1]; nc |= p[2]
            if not nv: return False
            for x, new in ((v, nv), (a, na & da), (b, nb_ & db), (c, nc & dc)):
                if new != dom[x]:
                    dom[x] = new
                    for y in [x] + X[x]:
                        if y not in inq: inq.add(y); queue.append(y)
        return True
    nodes = [0]
    def rec(dom):
        nodes[0] += 1
        if nodes[0] > 200000: raise TimeoutError
        best = -1; bs = 99
        for v in range(n):
            s = bin(dom[v]).count('1')
            if 1 < s < bs: best, bs = v, s
            if bs == 2: break
        if best < 0: return dom
        for c0 in range(28):
            if dom[best] >> c0 & 1:
                d2 = list(dom); d2[best] = 1 << c0
                if propagate(d2, [best] + X[best]):
                    r = rec(d2)
                    if r: return r
        return None
    if not propagate(dom, list(range(n))): return None, nodes[0]
    try: r = rec(dom)
    except TimeoutError: return 'GAVE UP', nodes[0]
    if not r: return None, nodes[0]
    img = [x.bit_length() - 1 for x in r]; assert all(sorted(img[u] for u in X[v]) == sorted(C[img[v]]) for v in range(n))
    return img, nodes[0]
res = []
for key in hits:
    r, nodes = covering(graphs[key]); word = 'GAVE UP' if r == 'GAVE UP' else ('covers the Coxeter graph' if r else 'does NOT cover it'); res.append(word)
    print('CVT[%d,%d]: %s (choices tried: %d)' % (key + (word, nodes)), flush=True)
print('of the %d graphs: %d cover the Coxeter graph, %d do not, %d not decided' % (len(res), sum(1 for r in res if r.startswith('covers')), sum(1 for r in res if 'NOT' in r), sum(1 for r in res if r == 'GAVE UP')))
