"""looks_model.py REAL-BEES.json -- looks at the model's bees made AFTER the sheet was scored (none of them is on the sheet): the
thousand bees of the sheet (the pentagon, the start of 2013, factor 2, the rule "no longer"), trip by trip and beside the seven real
bees; and the same thousand bee numbers under other readings of the papers (the rule "shorter" of 2012's words; the flight home not
strengthened; factors 1.5 and 4; the start of 2012 as I read it; 65 trips).  A line beginning FIG is read by make-numbers.py."""
import json, statistics, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import sim
D = sim.dist(sim.pentagon()); T2 = sim.start_square(D); OPT, WHO = sim.shortest_round(D); N = 1000
is_opt = lambda t: t[2] and abs(t[1] - OPT) < 1e-6
def run(T0=T2, trips=40, **kw): return [sim.bee(s, D, T0, trips=trips, **kw) for s in range(1, N + 1)]
def first(r): return next((k + 1 for k, t in enumerate(r) if is_opt(t)), None)
def summary(runs, trips):
    f = [first(r) for r in runs]; got = sorted(x for x in f if x is not None); late = [t for r in runs for t in r[trips - 10:]]
    same = [r for r in runs if len(set(tuple(t[0]) for t in r[trips - 5:])) == 1]; so = sum(1 for r in same if is_opt(r[-1])); sn = sum(1 for r in same if r[-1][2] and not is_opt(r[-1]))
    return dict(found=len(got), median=(statistics.median(got) if got else None), late=100 * sum(1 for t in late if is_opt(t)) / len(late), settled_short=so, settled_other=sn, whole_late=100 * sum(1 for t in late if t[2]) / len(late))
base = run(); f = [first(r) for r in base]; got = sorted(x for x in f if x is not None)
print('the thousand bees of the sheet: %d fly a shortest round at least once in 40 trips' % len(got)); print('FIG m_found %d' % len(got))
if got:
    q = statistics.quantiles(got, n=4) if len(got) >= 4 else [got[0], statistics.median(got), got[-1]]; print('their first shortest round: a quarter by trip %g, half by trip %g, three quarters by trip %g' % (q[0], q[1], q[2])); print('FIG m_first_q1 %g' % q[0]); print('FIG m_first_median %g' % q[1]); print('FIG m_first_q3 %g' % q[2])
for k in (5, 10, 15, 20, 25, 30, 35, 40):
    c = sum(1 for x in got if x <= k); print('by trip %2d: %4d of %d bees have flown a shortest round (%.0f in 100)' % (k, c, N, 100 * c / N)); print('FIG m_by_%d %.0f' % (k, 100 * c / N))
for a, b in ((1, 5), (16, 20), (36, 40)):
    ts = [t for r in base for t in r[a - 1:b]]; w = [t for t in ts if t[2]]
    print('trips %d to %d: on every flower %.0f in 100; shortest rounds %.0f in 100; landings a trip %.2f; landings again on a flower already visited %.2f; mean length of the trips on every flower %.0f m' % (a, b, 100 * len(w) / len(ts), 100 * sum(1 for t in ts if is_opt(t)) / len(ts), sum(len(t[0]) - 2 for t in ts) / len(ts), sum(sim.revisits(t[0]) for t in ts) / len(ts), sum(t[1] for t in w) / max(len(w), 1)))
    print('FIG m_whole_%d %.0f' % (a, 100 * len(w) / len(ts))); print('FIG m_short_%d %.0f' % (a, 100 * sum(1 for t in ts if is_opt(t)) / len(ts))); print('FIG m_landings_%d %.1f' % (a, sum(len(t[0]) - 2 for t in ts) / len(ts))); print('FIG m_revisits_%d %.2f' % (a, sum(sim.revisits(t[0]) for t in ts) / len(ts)))
s = summary(base, 40); print('in their last five trips: %d bees fly one and the same shortest round; %d one and the same longer round on every flower' % (s['settled_short'], s['settled_other'])); print('FIG m_settled_short %d' % s['settled_short']); print('FIG m_settled_other %d' % s['settled_other'])
# beside the real bees
J = json.load(open(sys.argv[1], encoding='utf-8')); real = {k: [x['seq'] for x in v if not x['second_phase']] for k, v in J['bees'].items()}
rf = sorted(next(i + 1 for i, q in enumerate(v) if q in ('12345', '54321')) for v in real.values()); rm = statistics.median(rf)
print('the real bees\' first exact rounds: %s (middle %g); model bees that have flown one by trip %g: %d of %d; by trip %d (the slowest real bee): %d' % (rf, rm, rm, sum(1 for x in got if x <= rm), N, rf[-1], sum(1 for x in got if x <= rf[-1])))
print('FIG m_by_real_median %.0f' % (100 * sum(1 for x in got if x <= rm) / N)); print('FIG m_by_real_slowest %.0f' % (100 * sum(1 for x in got if x <= rf[-1]) / N)); print('FIG real_slowest %d' % rf[-1])
rl = [len(q) for v in real.values() for q in v[:5]]; print('landings a trip in the first five trips: real bees %.1f; model bees %.1f' % (sum(rl) / len(rl), sum(len(t[0]) - 2 for r in base for t in r[:5]) / (5 * N))); print('FIG real_landings_first %.1f' % (sum(rl) / len(rl)))
# other readings
print('other readings (the same thousand bee numbers; bees that fly a shortest round in the trips given; the middle first trip among them; shortest rounds in 100 of the last ten trips; bees settled on one shortest round, on one longer round):')
for name, key, kw, T0, trips in (('the sheet\'s reading', 'sheet', {}, T2, 40), ('the rule "shorter" (2012\'s words)', 'shorter', dict(rule='shorter'), T2, 40), ('the flight home not strengthened', 'nohome', dict(home_leg=False), T2, 40), ('factor 1.5', 'f15', dict(factor=1.5), T2, 40), ('factor 4', 'f4', dict(factor=4.0), T2, 40),
                                 ('the start of 2012 as I read it', 'round', {}, sim.start_round(), 40), ('65 trips, a day\'s work in the second paper', 'day', {}, T2, 65)):
    s = summary(base if key == 'sheet' else run(T0, trips, **kw), trips)
    print('   %-44s %4d | %4s | %3.0f | %4d | %4d' % (name, s['found'], '-' if s['median'] is None else '%g' % s['median'], s['late'], s['settled_short'], s['settled_other']))
    print('ALT | %s | %d | %s | %.0f | %d | %d' % (name, s['found'], '-' if s['median'] is None else '%g' % s['median'], s['late'], s['settled_short'], s['settled_other'])); print('FIG alt_%s_found %d' % (key, s['found'])); print('FIG alt_%s_late %.0f' % (key, s['late']))
