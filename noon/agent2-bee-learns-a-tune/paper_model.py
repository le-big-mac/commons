"""paper_model.py PAPER-COUNT.out -- the model bees counted as the first row of the paper's Table 1 counts ("Number of bouts to first appearance of an
optimal sequence"; in the paper's Table S1 an "optimal bout", the shortest possible sequence visiting all flowers once, is printed yellow).  For the
page's model bee and for the recipe with "the nearest" taken as the next flower round, 1,000 bees and 40 trips each in the pentagon (the same bees
as looks_after.py flies): the share that by trip N had flown a trip that is exactly the shortest round, at the trips N on which the seven real bees
first flew a yellow trip (read from PAPER-COUNT.out), beside the paper's Table 1.  A model bee never lands on the flower she has just left, so for
her "the round and nothing else" needs no landing left out.  Prints PM rows for a table and FIG lines."""
import statistics, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import sim, readings as Rd
trips = None
for line in open(sys.argv[1], encoding='utf-8'):
    if line.startswith('FIG yellow_first_trips '): trips = [int(x) for x in line.split()[2:]]
assert trips and len(trips) == 7
TAB = [0.91, 0.95, 0.84, 0.97, 0.73, 0.91, 0.81]                       # the paper's Table 1, first row, bees 1 to 7, as looks_after.py has it
D = sim.dist(sim.pentagon()); OPT, WHO = sim.shortest_round(D)
def optimal(t):
    f = t[0][1:-1]; assert all(a != b for a, b in zip(f, f[1:])); ok = t[2] and abs(t[1] - OPT) < 1e-6; assert ok == (f in ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]))
    return ok
SH = {}
for key, T0 in (('page', Rd.start_2012(D, 'share')), ('round', Rd.start_2012(D, 'round'))):
    runs = [sim.bee(s, D, T0, trips=40) for s in range(1, 1001)]
    fl = [next((i + 1 for i, t in enumerate(r) if optimal(t)), 99) for r in runs]; got = sorted(x for x in fl if x < 99)
    SH[key] = [sum(1 for x in fl if x <= b) / 1000 for b in trips]; gap = [a - b for a, b in zip(SH[key], TAB)]
    print('%s: %d of 1,000 model bees fly such a trip in 40; the middle one first on trip %g; by the real bees\' trips %s: %s; less the table\'s: %s' % (key, len(got), statistics.median(got), trips, ', '.join('%.2f' % x for x in SH[key]), ', '.join('%+.2f' % x for x in gap)))
    print('FIG pm_%s_lo %.2f' % (key, min(SH[key]))); print('FIG pm_%s_hi %.2f' % (key, max(SH[key]))); print('FIG pm_%s_found %d' % (key, len(got)))
    print('FIG pm_%s_gap_smallest %.2f' % (key, min(abs(x) for x in gap))); print('FIG pm_%s_gap_largest %.2f' % (key, max(abs(x) for x in gap))); print('FIG pm_%s_gap_largest_at_trip %d' % (key, trips[max(range(7), key=lambda i: abs(gap[i]))]))
    print('FIG pm_%s_within_0_05_from_trip %s' % (key, min((b for b in sorted(set(trips)) if all(abs(g) < 0.05 for g, t in zip(gap, trips) if t >= b)), default='none')))
for i in range(7): print('PM | %d | %d | %.2f | %.2f | %.2f' % (i + 1, trips[i], TAB[i], SH['page'][i], SH['round'][i]))
# how many standard errors apart the next-flower bee and the table are, row by row, if each rests on 1,000 bees (the paper: "The distribution was based on 1,000 simulation runs")
import math
z = [(SH['round'][i] - TAB[i]) / math.sqrt(SH['round'][i] * (1 - SH['round'][i]) / 1000 + TAB[i] * (1 - TAB[i]) / 1000) for i in range(7)]
print('standard errors apart, bees 1 to 7: ' + ', '.join('%.1f' % x for x in z)); early = [z[i] for i in range(7) if trips[i] < 19]; print('FIG pm_round_early_rows %d' % len(early)); print('FIG pm_round_early_se_lo %.0f' % min(early)); print('FIG pm_round_early_se_hi %.0f' % max(early)); print('FIG pm_round_late_se_hi %.1f' % max(z[i] for i in range(7) if trips[i] >= 19))
