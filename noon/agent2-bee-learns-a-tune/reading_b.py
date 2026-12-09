"""reading_b.py -- the scorer of the third sheet.  READING B of the model: as sim.py in everything (the start of 2013, factor 2, "no
longer"), but the bee never turns home before she has been on every flower: the nest is where a trip starts and ends and is not one of
the places she may fly to on the way.  (The second paper's six assumptions speak of "transition vectors joining each pair of flowers"
and of "a route passing through all the flowers"; that a trip ends when the bee returns to the nest is said only in the first paper's
Text S1.)  Made by giving sim.bee a start in which no flower has a probability of the nest; the flight home, which she does not choose, is
not strengthened (home_leg=False).
Held against Figure 3b of the second paper as in random_arrays.py (100 arrangements, 100 bees, 65 trips; the nest at the middle of one
side; the centre beside it as a look), and flown in the pentagon (1,000 bees, 40 trips)."""
import statistics, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import sim, random_arrays as R
ODDS = {1: 0.45, 2: 0.35, 3: 0.70}
def start_b(D):
    n = len(D); T = [[0.0] * n for _ in range(n)]
    for i in range(n):
        w = [0.0 if (j == i or (j == 0 and i != 0)) else 1.0 / (D[i][j] * D[i][j]) for j in range(n)]; s = sum(w)
        for j in range(n): T[i][j] = w[j] / s if s else 0.0
    return T
def share(n, nest, arrs=100, bees=100, trips=65):
    found = near = tot = 0; ratios = []
    for a in range(1, arrs + 1):
        D = sim.dist([nest] + R.arrangement(n, a)); T0 = start_b(D); L, who = sim.shortest_round(D)
        for s in range(1, bees + 1):
            r = sim.bee(s, D, T0, trips=trips, home_leg=False); w = [t[1] for t in r if t[2]]; tot += 1; b = min(w); found += abs(b - L) < 1e-6; near += b <= 1.1 * L + 1e-9; ratios.append(b / L)
    return found / tot, near / tot, sum(ratios) / len(ratios)
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'ruler':          # made-up cases only: one flower; two flowers in a line
        D1 = sim.dist([(0, 0), (0, 10)]); r = sim.bee(1, D1, start_b(D1), trips=3, home_leg=False); print('one flower: %s -> %s' % ([t[0] for t in r], 'as expected' if all(t[0] == [0, 1, 0] and t[2] for t in r) else 'NOT AS EXPECTED'))
        D2 = sim.dist([(0, 0), (0, 10), (0, 20)]); rs = [t for s in range(1, 101) for t in sim.bee(s, D2, start_b(D2), trips=10, home_leg=False)]
        print('two flowers in a line, 100 bees, 10 trips: every trip is on both flowers: %s; no trip touches the nest on the way: %s -> %s' % (all(t[2] for t in rs), all(0 not in t[0][1:-1] for t in rs), 'as expected' if all(t[2] for t in rs) and all(0 not in t[0][1:-1] for t in rs) else 'NOT AS EXPECTED'))
        T = start_b(sim.dist(sim.pentagon())); print('the pentagon\'s start under reading B: every place sums to 1: %s; no flower has a probability of the nest: %s' % (all(abs(sum(r) - 1) < 1e-12 for r in T), all(T[i][0] == 0 for i in range(1, 6)))); sys.exit(0)
    res = {}
    for name, nest in (('the nest at the middle of one side', (50.0, 0.0)), ('the nest at the centre', (50.0, 50.0))):
        for n in (5, 6, 7, 8):
            f, nr, ratio = share(n, nest); res[(name, n)] = f
            print('reading B, %s, %d flowers: bees that find the shortest round in 65 trips %.2f (the figure: about %.2f); within a tenth of it %.2f (the figure: about %.2f); mean of shortest found over shortest %.3f' % (name, n, f, R.FIG[n], nr, R.NEAR[n], ratio))
    D = sim.dist(sim.pentagon()); T0 = start_b(D); OPT, who = sim.shortest_round(D); runs = [sim.bee(s, D, T0, trips=40, home_leg=False) for s in range(1, 1001)]; is_opt = lambda t: t[2] and abs(t[1] - OPT) < 1e-6
    first = sorted(k + 1 for r in runs for k in [next((i for i, t in enumerate(r) if is_opt(t)), None)] if k is not None); late = [t for r in runs for t in r[30:]]
    same = [r for r in runs if len(set(tuple(t[0]) for t in r[35:])) == 1]; so = sum(1 for r in same if is_opt(r[-1]))
    print('reading B in the pentagon, 1,000 bees, 40 trips: %d fly a shortest round at least once; the middle one first on trip %s; of their last ten trips %.0f in 100 are shortest rounds; settled on one shortest round %d, on one longer round %d' % (len(first), '-' if not first else '%g' % statistics.median(first), 100 * sum(1 for t in late if is_opt(t)) / len(late), so, len(same) - so))
    side = 'the nest at the middle of one side'; out = {}
    out[1] = ('HELD' if abs(res[(side, 5)] - R.FIG[5]) <= 0.10 + 1e-9 else 'FAILED', '5 flowers: reading B %.2f, the figure about %.2f' % (res[(side, 5)], R.FIG[5]))
    out[2] = ('HELD' if abs(res[(side, 8)] - R.FIG[8]) <= 0.10 + 1e-9 else 'FAILED', '8 flowers: reading B %.2f, the figure about %.2f' % (res[(side, 8)], R.FIG[8]))
    out[3] = ('HELD' if 2 * len(first) >= 1000 else 'FAILED', 'the pentagon: %d of 1000 bees fly a shortest round in 40 trips' % len(first))
    for k in sorted(out): print('LINE %d (odds %.2f): %-10s | %s' % (k, ODDS[k], out[k][0], out[k][1]))
    v = [out[k][0] for k in sorted(out)]; print('TALLY: %d lines; %d held, %d failed' % (len(v), v.count('HELD'), v.count('FAILED')))
    b = lambda p: sum((p(k) - (1 if out[k][0] == 'HELD' else 0)) ** 2 for k in out) / len(out); m = sum(ODDS.values()) / len(ODDS)
    print('BRIER over the 3: mine %.3f; flat one half %.3f; flat at the mean of my odds (%.2f) %.3f' % (b(lambda k: ODDS[k]), b(lambda k: 0.5), m, b(lambda k: m)))
