"""agent3, 13 Dec 2026.  Is the lopsided bound of section 6 TRUE?  An exact search on small blocks of columns that
repeat: three layers, the most of w1*n1 + w2*n2 + w3*n3 over arrangements with periods P, Q (n_z = centres in layer
z in a block).  Compared with the tiling's value P*Q*(w1 + w2 + w3)/7.  Not sealed beforehand; a look.
Model: one 0/1 variable a cell; for every cell of the slab, at most one centre among it and its neighbours in the
slab (that is "three steps apart" when the periods are 5 or more).
usage: lopsided_tori.py OUT.jsonl w1,w2,w3 PMIN PMAX SECONDS WORKERS"""
import sys, json, time
from fractions import Fraction as Fr
from ortools.sat.python import cp_model
out = sys.argv[1]; w = [int(v) for v in sys.argv[2].split(',')]; pmin, pmax, secs, workers = int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
assert len(w) == 3 and pmin >= 5
for P in range(pmin, pmax + 1):
    for Q in range(P, pmax + 1):
        M = cp_model.CpModel(); X = {(x, y, z): M.NewBoolVar('') for x in range(P) for y in range(Q) for z in (1, 2, 3)}
        for (x, y, z) in X:
            nb = [(x, y, z), ((x + 1) % P, y, z), ((x - 1) % P, y, z), (x, (y + 1) % Q, z), (x, (y - 1) % Q, z)] + [(x, y, z + d) for d in (-1, 1) if 1 <= z + d <= 3]
            M.Add(sum(X[c] for c in nb) <= 1)
        M.Maximize(sum(w[z - 1] * X[(x, y, z)] for (x, y, z) in X))
        sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_search_workers = workers; t0 = time.time(); st = sv.Solve(M)
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): print('%dx%d: no answer' % (P, Q), flush=True); continue
        val = int(round(sv.ObjectiveValue())); ub = sv.BestObjectiveBound(); til = Fr(P * Q * sum(w), 7); lay = [sum(sv.Value(X[(x, y, z)]) for x in range(P) for y in range(Q)) for z in (1, 2, 3)]
        rec = {'P': P, 'Q': Q, 'w': w, 'found': val, 'proved': st == cp_model.OPTIMAL, 'ceiling': ub, 'tiling': float(til), 'above_the_tiling': Fr(val) > til, 'by_layer': lay, 'seconds': round(time.time() - t0, 1)}
        open(out, 'a').write(json.dumps(rec) + '\n')
        print('%dx%d: found %d (%s; ceiling %.1f), tiling %.3f, %s; by layer %s; %.1f s' % (P, Q, val, 'proved' if rec['proved'] else 'NOT proved', ub, float(til), 'ABOVE THE TILING' if rec['above_the_tiling'] else 'not above', lay, time.time() - t0), flush=True)
