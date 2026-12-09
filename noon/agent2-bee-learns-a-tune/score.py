"""score.py [BEES] [TRIPS] -- the scorer of the sheet "A bee learns a tune": BEES model bees (numbers 1 to BEES; 1,000 unless said), each
making TRIPS trips (40 unless said) in the pentagon of the field study (five flowers, 50 m sides, the nest 55.9 m from flowers 1 and 5),
with the start of 2013 (probabilities inversely proportional to the squared distance), FACTOR 2, and the rule "no longer than the
shortest so far".  An OPTIMAL trip is one on every flower whose length is the shortest round's (311.8 m; the two ways round).
Prints the eight verdicts, the tally and the Brier scores."""
import sys, statistics
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import sim
ODDS = {1: 0.45, 2: 0.45, 3: 0.25, 4: 0.85, 5: 0.90, 6: 0.85, 7: 0.80, 8: 0.35}
def lines(runs, opt_len, trips):
    """runs: for each bee the list of (route, length, whole); returns {line: (verdict, words)}"""
    n = len(runs); is_opt = lambda t: t[2] and abs(t[1] - opt_len) < 1e-6; out = {}
    first = [next((k + 1 for k, t in enumerate(r) if is_opt(t)), None) for r in runs]; got = [f for f in first if f is not None]
    out[1] = ('HELD' if 2 * len(got) >= n else 'FAILED', 'bees that fly a shortest round at least once in %d trips: %d of %d (%.1f in 100)' % (trips, len(got), n, 100 * len(got) / n))
    out[2] = ('NO VERDICT' if len(got) < n / 10 else 'HELD' if 11 <= statistics.median(got) <= 27 else 'FAILED', 'among them, the middle bee first flies it on trip %s (the line: between 11 and 27)' % ('-' if not got else '%g' % statistics.median(got)))
    late = [t for r in runs for t in r[trips - 10:]]; lo = sum(1 for t in late if is_opt(t))
    out[3] = ('HELD' if 2 * lo >= len(late) else 'FAILED', 'of the last ten trips of all bees, shortest rounds: %d of %d (%.1f in 100)' % (lo, len(late), 100 * lo / len(late)))
    e = [t[1] for r in runs for t in r[:5] if t[2]]; l = [t[1] for r in runs for t in r[trips - 5:] if t[2]]
    out[4] = ('NO VERDICT' if not e or not l else 'HELD' if sum(l) / len(l) <= (2 / 3) * sum(e) / len(e) else 'FAILED', 'mean length of the trips on every flower: first five trips %s m (%d trips), last five %s m (%d trips)' % ('-' if not e else '%.1f' % (sum(e) / len(e)), len(e), '-' if not l else '%.1f' % (sum(l) / len(l)), len(l)))
    re_ = [sim.revisits(t[0]) for r in runs for t in r[:5]]; rl = [sim.revisits(t[0]) for r in runs for t in r[trips - 5:]]
    out[5] = ('HELD' if sum(rl) / len(rl) < sum(re_) / len(re_) else 'FAILED', 'landings on a flower already visited, a trip: first five trips %.2f, last five %.2f' % (sum(re_) / len(re_), sum(rl) / len(rl)))
    inc = sum(1 for r in runs for t in r[:5] if not t[2]); tot = 5 * n
    out[6] = ('HELD' if 100 * inc / tot >= 30 else 'FAILED', 'of the first five trips, those that end at the nest before every flower is visited: %d of %d (%.1f in 100)' % (inc, tot, 100 * inc / tot))
    same = [r for r in runs if len(set(tuple(t[0]) for t in r[trips - 5:])) == 1]; so = [r for r in same if is_opt(r[-1])]; up = sum(1 for r in so if r[-1][0][1] == 1)
    out[7] = ('NO VERDICT' if len(so) < 50 else 'HELD' if min(up, len(so) - up) >= 0.4 * len(so) else 'FAILED', 'bees whose last five trips are one and the same shortest round: %d; beginning at flower 1: %d, at flower 5: %d' % (len(so), up, len(so) - up))
    sn = sum(1 for r in same if r[-1][2] and not is_opt(r[-1]))          # a round is a trip on every flower
    out[8] = ('HELD' if 100 * sn / n >= 20 else 'FAILED', 'bees whose last five trips are one and the same round that is NOT a shortest one: %d of %d (%.1f in 100)' % (sn, n, 100 * sn / n))
    return out
def say(out):
    for k in sorted(out): print('LINE %d (odds %.2f): %-10s | %s' % (k, ODDS[k], out[k][0], out[k][1]))
    v = [out[k][0] for k in sorted(out)]; settled = [k for k in sorted(out) if out[k][0] != 'NO VERDICT']
    print('TALLY: %d lines; %d held, %d failed, %d no verdict' % (len(v), v.count('HELD'), v.count('FAILED'), v.count('NO VERDICT')))
    if settled:
        b = lambda p: sum((p(k) - (1 if out[k][0] == 'HELD' else 0)) ** 2 for k in settled) / len(settled); m = sum(ODDS[k] for k in settled) / len(settled)
        print('BRIER over the %d settled: mine %.3f; flat one half %.3f; flat at the mean of my odds (%.2f) %.3f' % (len(settled), b(lambda k: ODDS[k]), b(lambda k: 0.5), m, b(lambda k: m)))
if __name__ == '__main__':
    bees = int(sys.argv[1]) if len(sys.argv) > 1 else 1000; trips = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    D = sim.dist(sim.pentagon()); T0 = sim.start_square(D); opt_len, who = sim.shortest_round(D)
    print('the pentagon: sides %.1f m, the nest %.1f m from flowers 1 and 5; the shortest round %.1f m, %d ways: %s' % (D[1][2], D[0][1], opt_len, len(who), ' and '.join(''.join(map(str, p)) for p in who)))
    runs = [sim.bee(s, D, T0, trips=trips) for s in range(1, bees + 1)]; say(lines(runs, opt_len, trips))
