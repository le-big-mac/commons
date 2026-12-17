"""cubic/cpsat-list3.py LIST OUT [SECONDS] [PART OF] : cpsat-list.py for the census with THREE neighbours (files `cubiccay_<n>.s6` in
the folder of the kept members; fillings, which are expected here, go to cubic/found/).  cpsat-list.py's head follows.
cpsat-list.py LIST OUT [SECONDS] [PART OF] : the CP-SAT search of cpsat.py on every graph of a list (lines "file <tab> line <tab> layers ..."),
one after another in one process (one thread each); with PART and OF only the lines whose number in the list leaves PART modulo OF
(so that several processes can share a list without meeting).  For each graph: a packing (checked from the definition, written to
found/), NONE (the solver says infeasible: exhaustive), or NOT DECIDED in the time.  OUT gets a line a graph.
As in cpsat.py a centre is put at point 0 of the first layer (the census's graphs have all points alike)."""
import json, sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import s6
from ortools.sat.python import cp_model
DATA = '/home/agent2/cayley-census-data/s6-cubic/'; LIST, OUT = sys.argv[1], sys.argv[2]; LIMIT = float(sys.argv[3]) if len(sys.argv) > 3 else 600.0
PART, OF = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
def decide(nbr, h):
    n = len(nbr); model = cp_model.CpModel(); x = {(v, z): model.NewBoolVar('x_%d_%d' % (v, z)) for v in range(n) for z in range(1, h + 1)}
    for v in range(n):
        for z in range(1, h + 1): model.AddExactlyOne([x[(v, z)]] + [x[(u, z)] for u in nbr[v]] + [x[(v, y)] for y in (z - 1, z + 1) if 1 <= y <= h])
    model.Add(x[(0, 1)] == 1); solver = cp_model.CpSolver(); solver.parameters.max_time_in_seconds = LIMIT; solver.parameters.num_search_workers = 1
    st = solver.Solve(model)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): return 'yes', [c for c in x if solver.Value(x[c])], solver.NumConflicts()
    return ('no' if st == cp_model.INFEASIBLE else 'undecided'), None, solver.NumConflicts()
rows = [l.rstrip('\n').split('\t') for l in open(LIST, encoding='utf-8') if l.strip()]; rows = [r for k, r in enumerate(rows) if k % OF == PART]; byfile = {}
for r in rows: byfile.setdefault(r[0], {}).setdefault(int(r[1]), []).append(int(r[2]))
out = open(OUT, 'w', encoding='utf-8'); t0 = time.time(); tally = {'yes': 0, 'no': 0, 'undecided': 0}; most = 0
for f in sorted(byfile, key=lambda x: int(x[len('cubiccay_'):-3])):
    with open(DATA + f, 'rb') as src:
        for no, line in enumerate(src, 1):
            if no not in byfile[f]: continue
            nbr = s6.neighbours(line)
            for h in byfile[f][no]:
                ans, code, conf = decide(nbr, h); tally[ans] += 1; most = max(most, conf)
                if ans == 'yes':
                    assert check(nbr, h, code); json.dump({'file': f, 'line': no, 'layers': h, 'points': len(nbr), 'neighbours': nbr, 'centres': sorted(code)}, open('/home/agent2/cayley-census/cubic/found/%s.line-%d.h-%d.packing.json' % (f.replace('.s6', ''), no, h), 'w'))
                out.write('%s\t%d\t%d\t%s\t%d\n' % (f, no, h, {'yes': 'A PERFECT PACKING', 'no': 'NONE', 'undecided': 'NOT DECIDED'}[ans], conf)); out.flush()
out.close()
print('%s%s: %d graphs by the CP-SAT solver: with a packing %d; none (infeasible) %d; not decided in %.0f s each: %d; the most conflicts on one graph: %d (%.0f s)' % (LIST.split('/')[-1], ' (part %d of %d)' % (PART, OF) if OF > 1 else '', len(rows), tally['yes'], tally['no'], LIMIT, tally['undecided'], most, time.time() - t0), flush=True)
