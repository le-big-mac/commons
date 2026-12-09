"""looks_ties.py -- a look made after the three sheets were scored (not on any sheet): the first paper's start in the pentagon ("the
nearest flower (or the nest if this is nearest) with probability 0.6, and ... any of the more distant ... with probability 0.1"; from the
nest 0.8 to flower 1 and 0.2 to flower 5) under three ways of saying which of two equally near flowers is "the nearest", each with the
first paper's rule ("less than the shortest so far") and with the second's ("no longer"); 1,000 bees, 40 trips.
  round: the next flower round (1 to 2, 2 to 3, 3 to 4, 4 to 5; from 5, flower 4)      low: the lower-numbered of the two
  high: the higher-numbered of the two                                                   A line beginning FIG is read by make-numbers.py."""
import statistics, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import sim
D = sim.dist(sim.pentagon()); OPT, WHO = sim.shortest_round(D); is_opt = lambda t: t[2] and abs(t[1] - OPT) < 1e-6
def start(tie):
    T = [[0.0] * 6 for _ in range(6)]; T[0][1] = 0.8; T[0][5] = 0.2
    for i in range(1, 6):
        d = min(D[i][j] for j in range(6) if j != i); near = [j for j in range(6) if j != i and abs(D[i][j] - d) < 1e-9]
        pick = (i + 1 if i < 5 else 4) if tie == 'round' else min(near) if tie == 'low' else max(near); assert pick in near
        for j in range(6):
            if j != i: T[i][j] = 0.6 if j == pick else 0.1
    return T
print('the first paper\'s start, by the way "the nearest" of two equally near flowers is taken, and by the rule (1,000 bees, 40 trips): bees that fly a shortest round | the middle first trip | shortest rounds in 100 of the last ten trips | settled on one shortest round | on one longer round')
for tie in ('round', 'low', 'high'):
    for rule in ('shorter', 'no longer'):
        runs = [sim.bee(s, D, start(tie), trips=40, rule=rule) for s in range(1, 1001)]; first = sorted(k + 1 for r in runs for k in [next((i for i, t in enumerate(r) if is_opt(t)), None)] if k is not None); late = [t for r in runs for t in r[30:]]
        same = [r for r in runs if len(set(tuple(t[0]) for t in r[35:])) == 1]; so = sum(1 for r in same if is_opt(r[-1])); sn = sum(1 for r in same if r[-1][2] and not is_opt(r[-1]))
        print('   %-6s %-10s %4d | %4s | %3.0f | %4d | %4d' % (tie, rule, len(first), '-' if not first else '%g' % statistics.median(first), 100 * sum(1 for t in late if is_opt(t)) / len(late), so, sn))
        print('TIE | %s | %s | %d | %s | %.0f | %d | %d' % (tie, rule, len(first), '-' if not first else '%g' % statistics.median(first), 100 * sum(1 for t in late if is_opt(t)) / len(late), so, sn)); print('FIG tie_%s_%s_found %d' % (tie, rule.replace(' ', '_'), len(first))); print('FIG tie_%s_%s_median %s' % (tie, rule.replace(' ', '_'), '-' if not first else '%g' % statistics.median(first)))
