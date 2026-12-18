"""fill.py NAME RANKS-FILE [SECONDS] [all] -- for the Cayley graphs of adj-NAME.txt (the graphs themselves, not coset graphs): can each be
filled (a perfect code of the graph times a path of three points)?

RANKS-FILE is the print-out of ranks.c on adj-NAME.txt.  A graph with full rank of A + I or of A^2 + 2A - I lacks an eigenvalue that every
filled graph has, so it cannot be filled; with "all" the solver is asked about those too (a test of the eigenvalue test: it must say
none for each of them).  The others go to the CP-SAT solver of OR-tools (one thread, SECONDS each, default 600): the model of
cubic/cpsat-list3.py, a centre at point 0 in the first layer (a Cayley graph looks the same from every point).  Every filling found is
checked from the definition by `check`.  If the census has a file for this number of points (CENSUS folder below), every graph is also
matched exactly against its lines (iso.py; only lines with as many points at each distance from a point are tried), and a filled one against
the lines of the study's table of kept fillings.
Writes fill-NAME.tsv (a line a graph) and found-NAME/graph-K.h-3.packing.json; prints a tally."""
import json, lzma, os, sys, time, collections
sys.path.insert(0, '/home/agent2/cayley-census/cubic/suzuki')
import iso
from ortools.sat.python import cp_model
D = '/home/agent2/cayley-census/cubic/suzuki/'; CENSUS = '/home/agent2/cayley-census-data/s6-cubic/'; TABLE = '/home/agent2/cayley-census/cubic-public/fillings.tsv.xz'
name, ranks = sys.argv[1], sys.argv[2]; LIMIT = float(sys.argv[3]) if len(sys.argv) > 3 else 600.0; ALL = len(sys.argv) > 4 and sys.argv[4] == 'all'
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
def decide(nbr, h=3):
    n = len(nbr); model = cp_model.CpModel(); x = {(v, z): model.NewBoolVar('x_%d_%d' % (v, z)) for v in range(n) for z in range(1, h + 1)}
    for v in range(n):
        for z in range(1, h + 1): model.AddExactlyOne([x[(v, z)]] + [x[(u, z)] for u in nbr[v]] + [x[(v, y)] for y in (z - 1, z + 1) if 1 <= y <= h])
    model.Add(x[(0, 1)] == 1); solver = cp_model.CpSolver(); solver.parameters.max_time_in_seconds = LIMIT; solver.parameters.num_search_workers = 1
    st = solver.Solve(model)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): return 'yes', [c for c in x if solver.Value(x[c])]
    return ('no' if st == cp_model.INFEASIBLE else 'undecided'), None
S = json.load(open(D + 'sets-%s.json' % name))['sets']; graphs = []
for l in open(D + 'adj-%s.txt' % name):
    t = list(map(int, l.split())); n, d = t[0], t[1]; assert d == 3 and len(t) == 2 + 3 * n; nbr = [t[2 + 3 * v:5 + 3 * v] for v in range(n)]
    assert all(len(set(x)) == 3 and v not in x for v, x in enumerate(nbr)) and all(v in nbr[u] for v in range(n) for u in nbr[v]); graphs.append(nbr)
R = {}
for l in open(ranks):
    k, n, r1, r2 = map(int, l.split()); R[k] = (n - r1, n - r2)
assert len(graphs) == len(S) == len(R) and sorted(R) == list(range(len(S)))
def profile(nbr):
    """how many points lie at each distance from point 0 (the same from every point in a graph whose points are all alike): a quick test before the exact match"""
    dist = {0: 0}; layer = [0]; sizes = [1]
    while layer:
        nxt = []
        for v in layer:
            for u in nbr[v]:
                if u not in dist: dist[u] = dist[v] + 1; nxt.append(u)
        if nxt: sizes.append(len(nxt))
        layer = nxt
    return tuple(sizes)
n = len(graphs[0]); cfile = CENSUS + 'cubiccay_%d.s6' % n; census = [iso.decode(l) for l in open(cfile, 'rb')] if os.path.isfile(cfile) else None
cprof = [profile(c) for c in census] if census is not None else None
kept = sorted(int(r[1]) for r in (l.split('\t') for l in lzma.open(TABLE, 'rt', encoding='utf-8').read().split('\n') if l) if int(r[2]) == n)
os.makedirs(D + 'found-%s' % name, exist_ok=True); out = open(D + 'fill-%s.tsv' % name, 'w'); tally = collections.Counter(); t0 = time.time(); lines_seen = collections.Counter(); filled_lines = set()
for k, nbr in enumerate(graphs):
    n1, n2 = R[k]; passed = n1 > 0 and n2 > 0
    if passed or ALL:
        ans, code = decide(nbr)
        if ans == 'yes':
            assert check(nbr, 3, code) and not check(nbr, 3, code[1:]); json.dump({'group': name, 'graph': k, 'set': S[k]['set'], 'layers': 3, 'points': n, 'neighbours': nbr, 'centres': sorted(code)}, open(D + 'found-%s/graph-%d.h-3.packing.json' % (name, k), 'w'))
        assert passed or ans == 'no', 'graph %d lacks an eigenvalue and the solver did not say none: %s' % (k, ans)
    else: ans = 'no (an eigenvalue is missing)'
    line = ''
    if census is not None:
        pr = profile(nbr); hits = [i + 1 for i, c in enumerate(census) if cprof[i] == pr and iso.same(nbr, c) is not None]; assert len(hits) == 1, 'graph %d is on %d lines of the census' % (k, len(hits)); line = str(hits[0]); lines_seen[hits[0]] += 1
        if ans == 'yes': filled_lines.add(hits[0])
        assert (ans == 'yes') == (hits[0] in kept) or ans == 'undecided', 'graph %d: the solver says %s, the study\'s table of fillings says %s for line %d' % (k, ans, hits[0] in kept, hits[0])
    tally[('passes both tests: ' if passed else 'fails a test: ') + ans.split(' (')[0]] += 1
    out.write('%d\t%s\t%s\t%d\t%d\t%s\t%s\n' % (k, S[k]['kind'], ' '.join(map(str, S[k]['orders'])), n1, n2, ans, line)); out.flush()
out.close()
print('%s: %d Cayley graphs of %d points; %s (%.0f s)' % (name, len(graphs), n, '; '.join('%s: %d' % kv for kv in sorted(tally.items())), time.time() - t0))
if census is not None:
    print('the census has %d graphs of %d points, %d of them with a kept filling (lines %s); these %d graphs are %d different lines of it; the filled ones are lines %s' % (len(census), n, len(kept), kept, len(graphs), len(lines_seen), sorted(filled_lines)))
