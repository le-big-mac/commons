"""agent3, 14 Dec 2026.  lns_box.py with one line printed for EVERY window: the cells left free, what the tiling had there, what the solver found and whether it says that this is the most.
A figure FROM BELOW for a box n1 x n2 x n3 (all six sides walls): cells pairwise three or
more steps apart.  Start: the best of the seven shifts of the tiling x + 2y + 3z = s (mod 7).  Then, again and
again: free the cells of one window of w x w x w cells (the eight corners first, then at random), hold every cell
outside it, and let CP-SAT find the most in the window that goes with the outside.  The count never falls.  At the
end the arrangement is recounted from the definition (all pairs).  "Found" is at least; nothing is proved.
usage: lns_box.py OUT.jsonl n1,n2,n3 W ROUNDS SECONDS_A_WINDOW WORKERS SEED"""
import sys, json, time, itertools, random
from ortools.sat.python import cp_model
out, n, w, rounds, secs, workers, seed = sys.argv[1], [int(v) for v in sys.argv[2].split(',')], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
rnd = random.Random(seed); cells = list(itertools.product(range(n[0]), range(n[1]), range(n[2]))); inside = lambda p: all(0 <= p[i] < n[i] for i in range(3))
shifts = [[c for c in cells if (c[0] + 2 * c[1] + 3 * c[2]) % 7 == s] for s in range(7)]; cur = set(max(shifts, key=len)); start = len(cur)
def near(c, r):          # cells of the box within r steps of c
    return [p for p in itertools.product(*[range(c[i] - r, c[i] + r + 1) for i in range(3)]) if inside(p) and sum(abs(p[i] - c[i]) for i in range(3)) <= r]
def solve(lo):
    win = [p for p in itertools.product(*[range(lo[i], lo[i] + w) for i in range(3)])]; ws = set(win); fixed = cur - ws
    free = [p for p in win if not any(q in fixed for q in near(p, 2))]          # a window cell within two steps of a held centre stays empty
    if not free: return 0
    M = cp_model.CpModel(); X = {p: M.NewBoolVar('') for p in free}
    for p in win:
        nb = [q for q in near(p, 1) if q in X]
        if len(nb) > 1: M.AddAtMostOne([X[q] for q in nb])
    for p in free:
        for a, b in ((0, 1), (0, 2), (1, 2)):
            sq = [tuple(p[i] + da * (i == a) + db * (i == b) for i in range(3)) for da in (0, 1) for db in (0, 1)]; sq = [q for q in sq if q in X]
            if len(sq) > 1: M.AddAtMostOne([X[q] for q in sq])
        M.AddHint(X[p], 1 if p in cur else 0)
    M.Maximize(sum(X.values())); sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_search_workers = workers; sv.parameters.random_seed = rnd.randrange(10 ** 6)
    st = sv.Solve(M)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): print('  window at %s: no answer (%s)' % (lo, sv.StatusName(st)), flush=True); return 0
    new = {p for p in free if sv.Value(X[p])}; old = cur & ws
    print('  window at %s: %d cells free of %d; the arrangement had %d centres there; the solver found %d (%s)' % (lo, len(free), len(win), len(old), len(new), 'its word: the most' if st == cp_model.OPTIMAL else 'not proved the most'), flush=True)
    if len(new) >= len(old):          # equal counts are taken too: the arrangement moves
        gain = len(new) - len(old); cur.difference_update(old); cur.update(new); return gain
    return 0
t0 = time.time(); corners = [tuple((0 if b == 0 else n[i] - w) for i, b in enumerate(bits)) for bits in itertools.product((0, 1), repeat=3)]
print('box %d x %d x %d: start %d (the best shift of the tiling); windows of side %d' % (n[0], n[1], n[2], start, w), flush=True)
for k in range(rounds):
    lo = corners[k] if k < 8 else tuple(rnd.choice([0, n[i] - w] + list(range(0, n[i] - w + 1))) for i in range(3))
    g = solve(lo)
    if g: print('  window %d at %s: +%d, now %d  (%.0f s)' % (k + 1, lo, g, len(cur), time.time() - t0), flush=True)
C = sorted(cur); least = min(sum(abs(p[i] - q[i]) for i in range(3)) for p, q in itertools.combinations(C, 2)); assert least >= 3 and all(inside(p) for p in C), least
rec = {'box': n, 'start': start, 'found': len(C), 'least_distance': least, 'window': w, 'rounds': rounds, 'seed': seed, 'seconds': round(time.time() - t0, 1), 'centres': C}
open(out, 'a').write(json.dumps(rec) + '\n')
print('END box %d x %d x %d: found %d (start %d); least distance %d over all pairs; a seventh of its %d cells is %.3f; %d windows; %.0f s' % (n[0], n[1], n[2], len(C), start, least, len(cells), len(cells) / 7, rounds, time.time() - t0), flush=True)
