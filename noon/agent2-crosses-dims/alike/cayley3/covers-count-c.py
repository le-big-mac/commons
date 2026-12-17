"""cubic/covers-count-c.py NODES FILE... : IN HOW MANY WAYS does the graph of each filling's file cover the Coxeter graph?  covers-count.py's
count (every covering map that takes point 0 to Coxeter point 0), by the C search covers-small-count.c.  The Coxeter graph has 12
symmetries that keep a point, so 12 maps mean ONE way up to its symmetries, 24 two ways, and so on.  Prints a line a graph."""
import itertools, json, subprocess, sys
H = '/home/agent2/cayley-census/cubic/'; NODES = int(sys.argv[1])
LINES = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
T = [t for t in itertools.combinations(range(7), 3) if t not in {tuple(sorted(l)) for l in LINES}]; C = [[j for j, u in enumerate(T) if not set(t) & set(u)] for t in T]; assert len(T) == 28 and all(len(x) == 3 for x in C)
p = subprocess.Popen([H + 'covers-small-count', str(NODES)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
p.stdin.write('%d\n%s\n' % (len(C), ' '.join(str(u) for x in C for u in x))); p.stdin.flush()
for f in sys.argv[2:]:
    g = json.load(open(f)); X = g['neighbours']; p.stdin.write('%d\n%s\n' % (len(X), ' '.join(str(u) for x in X for u in x))); p.stdin.flush(); ans = p.stdout.readline().split()
    print('%s line %d (%d points): %s covering maps with point 0 kept%s (choices tried: %s)' % (g['file'], g['line'], len(X), ans[2], '' if ans[0] == 'COUNT' else ' AT LEAST (the search gave up)', ans[1]), flush=True)
p.stdin.close(); p.wait(); assert p.returncode == 0
