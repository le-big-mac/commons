# Reader, eleventh look: a try from below at the corners.  In a large box let the centres be those of one lattice
# tiling everywhere but in a cube of R by R by R cells at a corner; how many more centres than the tiling's can that
# cube hold, the tiling's centres outside it staying where they are?  A solver (CP-SAT, one worker) is asked for the
# most, for each of the eight lattice tilings x + a y + b z = s (mod 7) and each of the seven shifts s, the corner at
# the cell (0, 0, 0).  Every answer is recounted from the definition.  Nothing here is proved unless the solver says
# OPTIMAL, and then only on the solver's word; "gain" means at least.
# usage: python -I -B rdr11_corner.py R SECONDS OUT.json
import sys, json, time, itertools
from ortools.sat.python import cp_model
R, SECS, OUT = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
LAT = [(1, a, b) for a in range(1, 7) for b in range(1, 7) if len({0, 1, 6, a, 7 - a, b, 7 - b}) == 7]
E = R + 2                                             # the tiling's cells with a coordinate R or R + 1 are the ones a centre of the cube can be too near to
cells = list(itertools.product(range(E), repeat=3))
inside = [c for c in cells if max(c) < R]
def ball(v):
    out = [v]
    for i in range(3):
        for s in (1, -1):
            d = list(v); d[i] += s
            if 0 <= d[i] < E: out.append(tuple(d))
    return out
res = {}
t00 = time.time()
for lat in LAT:
    for s in range(7):
        til = {c for c in cells if (lat[0] * c[0] + lat[1] * c[1] + lat[2] * c[2]) % 7 == s}
        m = cp_model.CpModel()
        x = {c: m.NewBoolVar("x%d_%d_%d" % c) for c in cells}
        for c in cells:
            if max(c) >= R: m.Add(x[c] == (1 if c in til else 0))
        for v in cells: m.Add(sum(x[c] for c in ball(v)) <= 1)          # two cells of one ball are at most two steps apart, and two cells at most two steps apart lie in one ball
        m.Maximize(sum(x[c] for c in inside))
        for c in inside: m.AddHint(x[c], 1 if c in til else 0)
        sv = cp_model.CpSolver(); sv.parameters.num_search_workers = 1; sv.parameters.max_time_in_seconds = SECS
        t0 = time.time(); st = sv.Solve(m)
        assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE), sv.StatusName(st)
        C = sorted(c for c in inside if sv.Value(x[c]))
        # recount from the definition: the centres of the cube and the tiling's centres outside it, pairwise three or more steps apart
        allc = C + sorted(c for c in til if max(c) >= R)
        assert all(abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) >= 3 for p, q in itertools.combinations(allc, 2))
        base = sum(1 for c in inside if c in til)
        res["%d,%d,%d;%d" % (lat[0], lat[1], lat[2], s)] = {"tiling": base, "found": len(C), "gain": len(C) - base, "status": sv.StatusName(st), "bound": int(round(sv.BestObjectiveBound())), "centres": [list(c) for c in C]}
        print("tiling %s, shift %d: the tiling has %d centres in the cube of side %d at the corner; found %d (gain %d); the solver says %s (its ceiling %d); %.0f s" % (
            lat, s, base, R, len(C), len(C) - base, sv.StatusName(st), int(round(sv.BestObjectiveBound())), time.time() - t0), flush=True)
json.dump({"R": R, "results": res}, open(OUT, "w"))
gains = [v["gain"] for v in res.values()]
print("side %d of the corner cube: gains from %d to %d; settled by the solver's word in %d of %d cases; %.0f s in all" % (R, min(gains), max(gains), sum(1 for v in res.values() if v["status"] == "OPTIMAL"), len(res), time.time() - t00))
