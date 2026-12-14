# Reader, third look: the solver's jobs that ended without an arrangement, asked again with more time; an answer
# without an arrangement is not written.   usage: python -I -B rdr3_solver_b.py OUT.json SECONDS
import sys, os, json
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rdr3_solver.py")).read()
head = src.split("\njobs = [")[0]
argv_keep = sys.argv[:]
exec(head)          # the functions of rdr3_solver.py (solve and the objectives), nothing else
import ortools.sat.python.cp_model as cpm
jobs = [((10, 10, 10), obj_count, "most"), ((10, 10, 11), obj_count, "most"), ((10, 11, 12), obj_count, "most"), ((12, 12, 12), obj_count, "most"),
        ((60, 10, 10), obj_one_edge, "one-edge"), ((10, 10, 24), obj_corner_columns, "corner-columns"), ((13, 13, 13), obj_corner_columns, "corner-columns"),
        ((10, 10, 30), obj_surplus_near_edges, "near-edges")]
recs = []
for (dims, obj, name) in jobs:
    r = solve(dims, obj, name)
    C = set(tuple(c) for c in r["centres"])
    ok = all(abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) >= 3 for p in C for q in C if p < q) if len(C) < 900 else False
    if ok:
        recs.append(r); json.dump(recs, open(OUT, "w"))
    else:
        print("   no arrangement came: not written")
print("written", len(recs), "arrangements to", OUT)
