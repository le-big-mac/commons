"""made_up.py -- the ruler: the model's steps and the scorer's lines tried on things whose answer is known beforehand.  NOTHING here
runs the pentagon's bees.  Prints one line for each case and how many came out as expected."""
import math, subprocess, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import sim, score
ok = 0; n = 0
def case(name, got, want):
    global ok, n
    n += 1; good = got == want; ok += good; print('%s  %s: %s%s' % ('as expected' if good else 'NOT AS EXPECTED', name, got, '' if good else ' (expected %s)' % (want,)))
# 1. the pentagon's measures, from the paper: 50 m sides, 311.8 m the shortest round, two ways
D = sim.dist(sim.pentagon()); L, who = sim.shortest_round(D)
case('the pentagon: sides, nest to flowers 1 and 5, a diagonal, the shortest round and its ways', (round(D[1][2], 1), round(D[4][5], 1), round(D[5][1], 1), round(D[0][1], 1), round(D[0][5], 1), round(D[1][3], 1), round(L, 1), sorted(who)), (50.0, 50.0, 50.0, 55.9, 55.9, 80.9, 311.8, [(1, 2, 3, 4, 5), (5, 4, 3, 2, 1)]))
case('the nest is farther from flowers 2, 3 and 4 than from 1 and 5', D[0][2] > D[0][1] and D[0][4] > D[0][1] and D[0][3] > D[0][2], True)
# 2. the two starts sum to 1 at every place
case('both starts sum to 1 at each place', (all(abs(sum(r) - 1) < 1e-12 for r in sim.start_square(D)), all(abs(sum(r) - 1) < 1e-12 for r in sim.start_round())), (True, True))
T = sim.start_square(D); case('the start of 2013 from flower 1: flowers 2 and 5 alike, then the nest, then 3 and 4 alike', (abs(T[1][2] - T[1][5]) < 1e-12, T[1][2] > T[1][0] > T[1][3], abs(T[1][3] - T[1][4]) < 1e-12, round(T[1][2], 3)), (True, True, True, round((1 / 2500) / (2 / 2500 + 1 / D[0][1] ** 2 + 2 / D[1][3] ** 2), 3)))
# 3. one flower: every trip is nest, flower, nest
D1 = sim.dist([(0, 0), (0, 10)]); r = sim.bee(1, D1, sim.start_square(D1), trips=5); case('one flower: five trips', [(t[0], t[1], t[2]) for t in r], [([0, 1, 0], 20.0, True)] * 5)
# 4. two flowers in a line: each trip on both is 40 m long whichever way; a trip that turns back early is 20 or 40 m and not whole
D2 = sim.dist([(0, 0), (0, 10), (0, 20)]); rs = [t for s in range(1, 201) for t in sim.bee(s, D2, sim.start_square(D2), trips=10)]
case('two flowers in a line: whole trips are at least 40 m, and a trip is whole exactly when it has both flowers', (min(t[1] for t in rs if t[2]), all(t[2] == ({1, 2} <= set(t[0])) for t in rs), all(t[0][0] == 0 and t[0][-1] == 0 for t in rs)), (40.0, True, True))
# 5. no learning with factor 1: the rule makes no difference
a = sim.bee(7, D, T, trips=20, factor=1.0, rule='no longer'); b = sim.bee(7, D, T, trips=20, factor=1.0, rule='shorter'); case('with factor 1 the two rules give the same trips', a == b, True)
c = sim.bee(7, D, T, trips=20); d = sim.bee(7, D, T, trips=20); e = sim.bee(8, D, T, trips=20); case('one bee twice is the same bee; another bee is another', (c == d, c == e), (True, False))
# 6. a made-up learner: after one whole trip with a huge factor the bee repeats that trip
f = sim.bee(3, D, T, trips=12, factor=1e9); k = next(i for i, t in enumerate(f) if t[2]); legs = lambda t: set(zip(t[0][:-1], t[0][1:]))
case('with a huge factor, after the first whole trip the bee uses only flights of that trip (and its flight home)', all(legs(t) <= legs(f[k]) for t in f[k + 1:]), True)
# 7. landings on a flower already visited
case('revisits of nest 1 2 1 3 1 nest', sim.revisits([0, 1, 2, 1, 3, 1, 0]), 2)
# 8. the random numbers are the page's: the first three of seed 1, by node
js = 'function m(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};var r=m(1);console.log([r(),r(),r()].join(" "))'
try: jsout = subprocess.run(['node', '-e', js], capture_output=True, text=True, timeout=60).stdout.split()
except Exception as ex: jsout = [str(ex)]
py = sim.mulberry32(1); case('the first three random numbers of seed 1 are the same here and in node', [repr(py()) for _ in range(3)], [repr(float(x)) for x in jsout])
# 9. the scorer's lines on made-up runs: 100 bees that fly the shortest round from trip 11 on, half each way; before that a long whole trip with a revisit
O = L; up = [0, 1, 2, 3, 4, 5, 0]; down = [0, 5, 4, 3, 2, 1, 0]; long_ = ([0, 1, 2, 1, 3, 4, 5, 0], O + 200.0, True)
runs = [[long_] * 10 + [((up if s % 2 else down), O, True)] * 30 for s in range(100)]; out = score.lines(runs, O, 40)
case('made-up bees that all learn: lines 1 to 8', [out[k][0] for k in range(1, 9)], ['HELD', 'HELD', 'HELD', 'HELD', 'HELD', 'FAILED', 'HELD', 'FAILED'])
# 10. made-up bees that never learn: every trip is nest, 1, nest
runs = [[([0, 1, 0], 2 * D[0][1], False)] * 40 for s in range(100)]; out = score.lines(runs, O, 40)
case('made-up bees that never leave flower 1: lines 1 to 8', [out[k][0] for k in range(1, 9)], ['FAILED', 'NO VERDICT', 'FAILED', 'NO VERDICT', 'FAILED', 'HELD', 'NO VERDICT', 'FAILED'])
# 11. made-up bees stuck on one longer round, all the same from the first trip
stuck = ([0, 1, 2, 3, 5, 4, 0], O + 30.0, True); runs = [[stuck] * 40 for s in range(100)]; out = score.lines(runs, O, 40)
case('made-up bees stuck on a longer round: lines 1 to 8', [out[k][0] for k in range(1, 9)], ['FAILED', 'NO VERDICT', 'FAILED', 'FAILED', 'FAILED', 'FAILED', 'NO VERDICT', 'HELD'])
print('RULER: %d cases; %d as expected' % (n, ok))
