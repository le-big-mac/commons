"""agent3, 13 Dec 2026.  The reader's figures for beams (a by b columns, unbounded one way), held against a solver of
mine FOR THE NAMED PERIOD ONLY: the most cells three steps apart in a beam a x b that repeats with period L along
the beam.  This can confirm that an arrangement with the reader's count exists and that no better one has THAT
period; it says nothing about other periods (the reader's bounds for all periods rest on its program alone).
Model: one 0/1 variable a cell; for every cell, at most one centre among it and its neighbours in the beam (the
third coordinate counted round; L >= 3).  The arrangement found is recounted from the definition.
usage: beams_mine.py OUT.jsonl SECONDS WORKERS a,b,L,expected [a,b,L,expected ...]"""
import sys, json, time
from fractions import Fraction as Fr
from ortools.sat.python import cp_model
out, secs, workers = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
for spec in sys.argv[4:]:
    a, b, L, exp = [int(v) for v in spec.split(',')]; assert L >= 3
    M = cp_model.CpModel(); X = {(x, y, z): M.NewBoolVar('') for x in range(a) for y in range(b) for z in range(L)}
    for (x, y, z) in X:
        nb = {(x, y, z), (x, y, (z + 1) % L), (x, y, (z - 1) % L)} | {(x + d, y, z) for d in (-1, 1) if 0 <= x + d < a} | {(x, y + d, z) for d in (-1, 1) if 0 <= y + d < b}
        M.Add(sum(X[c] for c in nb) <= 1)
    M.Maximize(sum(X.values())); sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_search_workers = workers; t0 = time.time(); st = sv.Solve(M)
    C = sorted(c for c in X if sv.Value(X[c])); wr = lambda d: min(d % L, L - d % L)
    least = min(abs(p[0] - q[0]) + abs(p[1] - q[1]) + wr(p[2] - q[2]) for i, p in enumerate(C) for q in C[:i])
    # copies of one cell L apart along the beam: L steps; fine when L >= 3
    rec = {'a': a, 'b': b, 'period': L, 'found': len(C), 'proved_for_this_period': st == cp_model.OPTIMAL, 'ceiling': sv.BestObjectiveBound(), 'expected': exp, 'least_distance': least, 'seconds': round(time.time() - t0, 1), 'centres': C}
    open(out, 'a').write(json.dumps(rec) + '\n')
    print('beam %d x %d, period %d: found %d (%s for this period; ceiling %.1f); the reader\'s count %d: %s; least distance %d; a layer %s against a seventh %s; %.1f s'
          % (a, b, L, len(C), 'proved the most' if rec['proved_for_this_period'] else 'NOT proved', rec['ceiling'], exp, 'the same' if len(C) == exp else 'DIFFERENT', least, Fr(len(C), L), Fr(a * b, 7), time.time() - t0), flush=True)
