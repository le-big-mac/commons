# cross_check.py (the reader's own): the same question as break_search.py by ANOTHER method, to test that program:
# for every abelian group of order NMIN..NMAX, every step set, and h = 1..HMAX: is there a perfect packing of Cay(G, S) x path(h)?
# Here: one 0/1 unknown a cell, one equation a cell (the cell and its neighbours hold exactly one centre), given to CP-SAT (one worker).
# Prints, a group, the same three counts as break_search.py (degree >= 2: step sets packable with one layer, two, three or more).
import sys, itertools
from ortools.sat.python import cp_model
NMIN, NMAX, HMAX = (int(x) for x in sys.argv[1:4])
def types(N):
    out = []
    def rec(rem, last, cur):
        if rem == 1: out.append(tuple(cur)); return
        for d in range(2, rem + 1):
            if rem % d == 0 and d % last == 0: rec(rem // d, d, cur + [d])
    rec(N, 1, []); return out
def exists(el, t, S, h):
    m = cp_model.CpModel(); N = len(el); ix = {e: i for i, e in enumerate(el)}
    x = [[m.NewBoolVar('') for z in range(h)] for i in range(N)]
    for i, e in enumerate(el):
        nbrs = set(ix[tuple((a + b) % d for a, b, d in zip(e, s, t))] for s in S); assert i not in nbrs and len(nbrs) == len(S)
        for z in range(h):
            terms = [x[i][z]] + [x[j][z] for j in nbrs]
            if z > 0: terms.append(x[i][z - 1])
            if z < h - 1: terms.append(x[i][z + 1])
            m.Add(sum(terms) == 1)
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = 120
    st = sv.Solve(m); assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE), st
    return st != cp_model.INFEASIBLE
tot = 0
for N in range(NMIN, NMAX + 1):
    for t in types(N):
        el = list(itertools.product(*[range(d) for d in t])); zero = el[0]
        neg = lambda e: tuple((-a) % d for a, d in zip(e, t))
        atoms = sorted(set(tuple(sorted((e, neg(e)))) for e in el if e != zero))
        h1 = h2 = h3 = 0; k1 = {}; n = 0
        for r in range(1, len(atoms) + 1):
            for sub in itertools.combinations(atoms, r):
                S = sorted(set(s for at in sub for s in at)); k = len(S); n += 1
                found = tuple(h for h in range(1, HMAX + 1) if exists(el, t, S, h)); tot += HMAX
                if k >= 2:
                    h1 += 1 in found; h2 += 2 in found; h3 += any(h >= 3 for h in found)
                else: k1[found] = k1.get(found, 0) + 1
        print('order %d, group Z_%s: %d step sets; degree >= 2: packable with one layer %d, with two %d, with three or more (up to %d) %d; degree 1: %s' % (N, ' x Z_'.join(map(str, t)), n, h1, h2, HMAX, h3, k1 or '-'), flush=True)
print('solver calls: %d' % tot)
