"""cubic/covers-cox-c.py NODES FILE... : does the graph of each filling's file cover the COXETER GRAPH?  covers-target.py's search in C
(covers-small.c: the same sets of open images, the same six patterns a point, the same order of trying) for the graphs on which the
Python search takes half an hour.  The Coxeter graph is built here from the Fano plane (as in covers3.py, where it is held
against CVT[28,6] of the other census).  A map that the C program finds is CHECKED here from the definition of a covering.
Prints a line a graph in covers-target.py's own form, so that the same programs read both."""
import itertools, json, subprocess, sys
H = '/home/agent2/cayley-census/cubic/'; NODES = int(sys.argv[1])
LINES = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
T = [t for t in itertools.combinations(range(7), 3) if t not in {tuple(sorted(l)) for l in LINES}]; assert len(T) == 28
C = [[j for j, u in enumerate(T) if not set(t) & set(u)] for t in T]; assert all(len(x) == 3 for x in C)
p = subprocess.Popen([H + 'covers-small', str(NODES)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
p.stdin.write('%d\n%s\n' % (len(C), ' '.join(str(u) for x in C for u in x))); p.stdin.flush()
for f in sys.argv[2:]:
    g = json.load(open(f)); X = g['neighbours']; n = len(X)
    p.stdin.write('%d\n%s\n' % (n, ' '.join(str(u) for x in X for u in x))); p.stdin.flush(); ans = p.stdout.readline().split()
    if ans[0] == 'COVERS':
        img = [int(x) for x in ans[2:]]; assert len(img) == n and all(sorted(img[u] for u in X[v]) == sorted(C[img[v]]) for v in range(n)) and set(img) == set(range(28))
        word = 'covers CVT[28,6]'
    else: assert ans[0] in ('NONE', 'LIMIT'); word = 'does NOT cover CVT[28,6]' if ans[0] == 'NONE' else 'GAVE UP CVT[28,6]'
    print('%s line %d (%d points): %s (choices tried: %s)' % (g['file'], g['line'], n, word, ans[1]), flush=True)
p.stdin.close(); p.wait(); assert p.returncode == 0, p.returncode
