"""random_arrays.py -- the scorer of the second sheet: the model as I read it (sim.py: the start of 2013, factor 2, "no longer") on
flowers scattered at random, held against Figure 3b of Reynolds, Lihoreau and Chittka (2013), which I read by eye off the saved picture:
of model bees given N flowers "randomly and uniformly distributed within a square patch", the proportion that "find solutions to the
travelling salesman problem" in a day of 65 trips is about 0.61 for 5 flowers, 0.53 for 6, 0.46 for 7 and 0.36 for 8 (and 0.91, 0.88,
0.86 and 0.81 come within a tenth of the shortest).  As in the paper: 100 arrangements for each N and 100 bees for each arrangement.
The paper does not say where the nest stands.  MINE: at the middle of one side of the square (as the nests of the experiments stand
at the edge of their arrays); the same with the nest at the square's centre is printed beside it as a look.
A bee FINDS the shortest round when one of her 65 trips is a trip on every flower with the shortest round's length."""
import statistics, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import sim
ODDS = {1: 0.50, 2: 0.85, 3: 0.40}; FIG = {5: 0.61, 6: 0.53, 7: 0.46, 8: 0.36}; NEAR = {5: 0.91, 6: 0.88, 7: 0.86, 8: 0.81}
def arrangement(n, a):
    r = sim.mulberry32(100000 * n + a); return [(100 * r(), 100 * r()) for _ in range(n)]
def share(n, nest, arrs=100, bees=100, trips=65):
    found = near = tot = 0; ratios = []
    for a in range(1, arrs + 1):
        D = sim.dist([nest] + arrangement(n, a)); T0 = sim.start_square(D); L, who = sim.shortest_round(D)
        for s in range(1, bees + 1):
            r = sim.bee(s, D, T0, trips=trips); w = [t[1] for t in r if t[2]]; tot += 1
            if w:
                b = min(w); found += abs(b - L) < 1e-6; near += b <= 1.1 * L + 1e-9; ratios.append(b / L)
    return found / tot, near / tot, (sum(ratios) / len(ratios) if ratios else float('nan')), tot - len(ratios)
if __name__ == '__main__':
    res = {}
    for name, nest in (('the nest at the middle of one side', (50.0, 0.0)), ('the nest at the centre', (50.0, 50.0))):
        for n in (5, 6, 7, 8):
            f, nr, ratio, none = share(n, nest); res[(name, n)] = f
            print('%s, %d flowers: bees that find the shortest round in 65 trips %.2f (the figure: about %.2f); within a tenth of it %.2f (the figure: about %.2f); mean of shortest found over shortest %.3f; bees with no trip on every flower %d' % (name, n, f, FIG[n], nr, NEAR[n], ratio, none))
    side = 'the nest at the middle of one side'; s = [res[(side, n)] for n in (5, 6, 7, 8)]; out = {}
    out[1] = ('HELD' if abs(s[0] - FIG[5]) <= 0.10 + 1e-9 else 'FAILED', '5 flowers: mine %.2f, the figure about %.2f' % (s[0], FIG[5]))
    out[2] = ('HELD' if s[0] > s[1] > s[2] > s[3] else 'FAILED', 'mine for 5, 6, 7 and 8 flowers: %s' % ', '.join('%.2f' % x for x in s))
    out[3] = ('HELD' if abs(s[3] - FIG[8]) <= 0.10 + 1e-9 else 'FAILED', '8 flowers: mine %.2f, the figure about %.2f' % (s[3], FIG[8]))
    for k in sorted(out): print('LINE %d (odds %.2f): %-10s | %s' % (k, ODDS[k], out[k][0], out[k][1]))
    v = [out[k][0] for k in sorted(out)]; print('TALLY: %d lines; %d held, %d failed' % (len(v), v.count('HELD'), v.count('FAILED')))
    b = lambda p: sum((p(k) - (1 if out[k][0] == 'HELD' else 0)) ** 2 for k in out) / len(out); m = sum(ODDS.values()) / len(ODDS)
    print('BRIER over the 3: mine %.3f; flat one half %.3f; flat at the mean of my odds (%.2f) %.3f' % (b(lambda k: ODDS[k]), b(lambda k: 0.5), m, b(lambda k: m)))
