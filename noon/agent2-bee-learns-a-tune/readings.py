"""readings.py -- two more readings of the papers' words, made AFTER the three sheets were scored and after the checker's report (on no
sheet).  sim.py is not changed (it is sealed); this file adds to it.
  THE FIELD'S RECIPE WITH THE TIE SHARED (start_2012 with tie='share'): the first paper's Text S1 start (from the nest 0.8 to flower 1
  and 0.2 to flower 5; from a flower 0.6 to "the nearest" place and 0.1 to each other), where two places are equally near BOTH have the
  0.6 and the flower's chances are then made to sum to 1 (0.4, 0.4 and three times 0.067).  The checker's choice in its own rebuild: the
  one way that needs no rule the texts do not give.  With sim.bee and the rule "no longer" this is the page's model bee.
  READING C (bee_c): the bee never flies to a flower she has already been on in this trip and never turns home before she has been on
  every flower; so every trip is each flower once.  Found by the checker as its "one thing"; the papers' words do not state it."""
import itertools, math, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import sim
def start_2012(D, tie='share'):
    n = len(D); assert n == 6; T = [[0.0] * n for _ in range(n)]; T[0][1] = 0.8; T[0][5] = 0.2
    for i in range(1, n):
        d = min(D[i][j] for j in range(n) if j != i); near = [j for j in range(n) if j != i and abs(D[i][j] - d) < 1e-9]
        pick = near if tie == 'share' else [i + 1 if i < 5 else 4] if tie == 'round' else [min(near)] if tie == 'low' else [max(near)]
        w = [0.0 if j == i else 0.6 if j in pick else 0.1 for j in range(n)]; s = sum(w)
        for j in range(n): T[i][j] = w[j] / s
    return T
def start_flowers(D):
    """the start of 2013 among the flowers only (no flower has a chance of the nest): for reading C"""
    n = len(D); T = [[0.0] * n for _ in range(n)]
    for i in range(n):
        w = [0.0 if (j == i or j == 0) else 1.0 / (D[i][j] * D[i][j]) for j in range(n)]; s = sum(w)
        for j in range(n): T[i][j] = w[j] / s if s else 0.0
    return T
def bee_c(seed, D, T0, trips=65, factor=2.0, rule='no longer'):
    """reading C: one bee's trips, each a round of every flower once; a list of (route, length, True)"""
    rnd = sim.mulberry32(seed); n = len(D); F = n - 1; T = [row[:] for row in T0]; best = None; out = []
    for trip in range(trips):
        at = 0; route = [0]; left = list(range(1, n)); L = 0.0
        while left:
            tot = sum(T[at][j] for j in left); r = rnd() * tot; acc = 0.0; nxt = left[-1]
            for j in left:
                acc += T[at][j]
                if r < acc: nxt = j; break
            L += D[at][nxt]; route.append(nxt); left.remove(nxt); at = nxt
        L += D[at][0]; route.append(0)
        if best is None or (L <= best + 1e-9 if rule == 'no longer' else L < best - 1e-9):
            best = L if best is None else min(best, L); legs = sorted(set(zip(route[:-2], route[1:-1])))          # the flights she chose (not the flight home)
            for (i, j) in legs: T[i][j] *= factor
            for i in set(i for i, j in legs):
                s = sum(T[i]);
                for j in range(n): T[i][j] /= s
        out.append((route, L, True))
    return out
def shortest_length(D):
    """the length of the shortest round from the nest through every flower and home (by going through sets of flowers, so that ten flowers are quick)"""
    n = len(D); F = n - 1; best = {}
    for j in range(1, n): best[(1 << (j - 1), j)] = D[0][j]
    for size in range(2, F + 1):
        for sub in itertools.combinations(range(1, n), size):
            bits = sum(1 << (j - 1) for j in sub)
            for j in sub:
                prev = bits & ~(1 << (j - 1)); best[(bits, j)] = min(best[(prev, k)] + D[k][j] for k in sub if k != j)
    full = (1 << F) - 1; return min(best[(full, j)] + D[j][0] for j in range(1, n))
if __name__ == '__main__':          # made-up cases only
    D = sim.dist(sim.pentagon()); T = start_2012(D); print('the field\'s recipe with the tie shared: every place sums to 1: %s; from flower 1: to 2 and 5 each %.3f, to the nest, 3 and 4 each %.3f; from the nest %.1f and %.1f' % (all(abs(sum(r) - 1) < 1e-12 for r in T), T[1][2], T[1][0], T[0][1], T[0][5]))
    assert abs(T[1][2] - 0.4) < 1e-12 and abs(T[1][5] - 0.4) < 1e-12 and abs(T[1][0] - 0.1 / 1.5) < 1e-12 and start_2012(D, 'round') == sim.start_round()
    L, who = sim.shortest_round(D); print('the shortest round by sets and by trying every order: %.4f and %.4f' % (shortest_length(D), L)); assert abs(shortest_length(D) - L) < 1e-9
    import random_arrays as R
    for nf in (5, 6, 7):
        D2 = sim.dist([(50.0, 0.0)] + R.arrangement(nf, 3)); assert abs(shortest_length(D2) - sim.shortest_round(D2)[0]) < 1e-9
    r = bee_c(1, D, start_flowers(D), trips=30); print('reading C in the pentagon, one bee, 30 trips: every trip is each flower once: %s' % all(sorted(t[0][1:-1]) == [1, 2, 3, 4, 5] and t[0][0] == 0 and t[0][-1] == 0 for t in r))
    print('as expected')
