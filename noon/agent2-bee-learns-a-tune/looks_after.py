"""looks_after.py REAL-BEES.json -- looks made after the three sheets and after the checker's report (on no sheet), by my own program.
 (1) READING C (readings.bee_c: every trip is each flower once) on flowers scattered at random, held against Figure 3 of the second paper
     as the checker and I read it off the picture: 100 arrangements (the same as on the second sheet), 100 bees, 65 trips; counted on each
     bee's LAST trip (the checker's way, which fits the figure) and on her best trip (the sheets' way).
 (2) THE PAGE'S MODEL BEE (the first paper's recipe with the tie shared, sim.bee, the rule "no longer"): 1,000 bees, 40 trips in the
     pentagon; and held against the first paper's Table 1 as the checker reads it: for each real bee the table gives a share (0.91, 0.95,
     0.84, 0.97, 0.73, 0.91, 0.81 for bees 1 to 7, read off the picture), which rises with the trip on which that bee's round first came
     (first landings in order, revisits left out) and so reads as the share of the authors' model bees that had flown a round by that trip.
A line beginning FIG is read by make-numbers.py; a line beginning C3 or T1 is a row of a table."""
import json, statistics, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import sim, readings as Rd, random_arrays as R, score
FIGB = {5: 0.61, 6: 0.53, 7: 0.46, 8: 0.36, 9: 0.24, 10: 0.15}; FIGO = {5: 0.91, 6: 0.88, 7: 0.86, 8: 0.81, 9: 0.70, 10: 0.49}; FIGC = {5: 1.025, 6: 1.035, 7: 1.05, 8: 1.065, 9: 1.09, 10: 1.17}
print('(1) reading C on random flowers (the nest at the middle of one side; 100 arrangements, 100 bees, 65 trips)')
worst = 0.0
for n in (5, 6, 7, 8, 9, 10):
    last = near = best = tot = 0; ratios = []; lastc = 0
    for a in range(1, 101):
        D = sim.dist([(50.0, 0.0)] + R.arrangement(n, a)); T0 = Rd.start_flowers(D); L = Rd.shortest_length(D); Dc = sim.dist([(50.0, 50.0)] + R.arrangement(n, a)); Tc = Rd.start_flowers(Dc); Lc = Rd.shortest_length(Dc)
        for s in range(1, 101):
            r = Rd.bee_c(s, D, T0, trips=65); tot += 1; e = r[-1][1]; last += abs(e - L) < 1e-6; near += e <= 1.1 * L + 1e-9; ratios.append(e / L); best += abs(min(t[1] for t in r) - L) < 1e-6
            rc = Rd.bee_c(s, Dc, Tc, trips=65); lastc += abs(rc[-1][1] - Lc) < 1e-6
    f, o, c, b = last / tot, near / tot, sum(ratios) / len(ratios), best / tot; worst = max(worst, abs(f - FIGB[n]), abs(o - FIGO[n]), abs(c - FIGC[n]))
    print('   %2d flowers: last trip a shortest round %.2f (the figure about %.2f); last trip within a tenth %.2f (%.2f); mean of last trip over shortest %.3f (%.3f); a shortest round at least once %.2f; with the nest at the centre, last trip a shortest round %.2f' % (n, f, FIGB[n], o, FIGO[n], c, FIGC[n], b, lastc / tot))
    print('C3 | %d | %.2f | %.2f | %.2f | %.2f | %.3f | %.3f | %.2f' % (n, FIGB[n], f, FIGO[n], o, FIGC[n], c, b)); print('FIG c_last_%d %.2f' % (n, f)); print('FIG c_best_%d %.2f' % (n, b)); print('FIG c_centre_%d %.2f' % (n, lastc / tot)); print('FIG fig_%d %.2f' % (n, FIGB[n]))
print('the largest distance of my eighteen figures from the picture\'s: %.2f' % worst); print('FIG c_worst %.2f' % worst)
# ---- (2) the page's model bee
D = sim.dist(sim.pentagon()); OPT, WHO = sim.shortest_round(D); is_opt = lambda t: t[2] and abs(t[1] - OPT) < 1e-6
def loose(t):
    if not t[2]: return False
    o = []
    for p in t[0][1:-1]:
        if p not in o: o.append(p)
    return o in ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1])
J = json.load(open(sys.argv[1], encoding='utf-8')); real = {k: [x['seq'] for x in v if not x['second_phase']] for k, v in J['bees'].items()}
def rloose(q):
    o = []
    for c in q:
        if c not in o: o.append(c)
    return ''.join(o) in ('12345', '54321')
rl = [next(i + 1 for i, q in enumerate(real[k]) if rloose(q)) for k in sorted(real)]; TAB = [0.91, 0.95, 0.84, 0.97, 0.73, 0.91, 0.81]; rx = [next(i + 1 for i, q in enumerate(real[k]) if q in ('12345', '54321')) for k in sorted(real)]; SH = {}
print('(2) the pentagon, 1,000 bees, 40 trips; the real bees\' rounds first came (revisits left out) on trips %s; the paper\'s Table 1 gives %s' % (rl, TAB))
for name, key, T0, kw in (('the page\'s model bee: the first paper\'s recipe, the tie shared, "no longer"', 'page', Rd.start_2012(D, 'share'), {}), ('the same with "the nearest" taken as the next flower round', 'round', Rd.start_2012(D, 'round'), {}), ('the first sheet\'s reading (the second paper\'s start)', 'sheet', sim.start_square(D), {})):
    runs = [sim.bee(s, D, T0, trips=40, **kw) for s in range(1, 1001)]; fe = sorted(k + 1 for r in runs for k in [next((i for i, t in enumerate(r) if is_opt(t)), None)] if k is not None); fl = [next((i + 1 for i, t in enumerate(r) if loose(t)), 99) for r in runs]
    late = [t for r in runs for t in r[30:]]; same = [r for r in runs if len(set(tuple(t[0]) for t in r[35:])) == 1]; so = sum(1 for r in same if is_opt(r[-1])); sn = sum(1 for r in same if r[-1][2] and not is_opt(r[-1])); up = sum(1 for r in same if is_opt(r[-1]) and r[-1][0][1] == 1)
    sh = [sum(1 for x in fl if x <= b) / 1000 for b in rl]; e5 = [t for r in runs for t in r[:5]]; SH[key] = sh; shx = [sum(1 for x in fe if x <= b) / 1000 for b in rx]
    print('   %s: %d bees fly exactly the shortest round at least once, the middle one first on trip %g; of the last ten trips %.0f in 100 are that round; in their last five trips %d fly one and the same shortest round (%d beginning at flower 1) and %d one and the same longer round; first five trips: %.0f in 100 end before every flower is visited, %.1f landings a trip' % (name, len(fe), statistics.median(fe), 100 * sum(1 for t in late if is_opt(t)) / len(late), so, up, sn, 100 * sum(1 for t in e5 if not t[2]) / len(e5), sum(len(t[0]) - 2 for t in e5) / len(e5)))
    print('      by the trips on which the seven real bees\' rounds first came, model bees that had flown a round (revisits left out): %s; mean %.2f (the table: mean %.2f)' % (', '.join('%.2f' % x for x in sh), sum(sh) / 7, sum(TAB) / 7))
    for k, v in (('found', len(fe)), ('first', '%g' % statistics.median(fe)), ('late', '%.0f' % (100 * sum(1 for t in late if is_opt(t)) / len(late))), ('set_short', so), ('set_up', up), ('set_other', sn), ('early_home', '%.0f' % (100 * sum(1 for t in e5 if not t[2]) / len(e5))), ('landings_first', '%.1f' % (sum(len(t[0]) - 2 for t in e5) / len(e5))), ('t1_lo', '%.2f' % min(sh)), ('t1_hi', '%.2f' % max(sh)), ('t1_mean', '%.2f' % (sum(sh) / 7))): print('FIG %s_%s %s' % (key, k, v))
    if key == 'page':
        print('      by the EXACT count, at the trips on which the real bees first flew exactly the round (%s): %s' % (rx, ', '.join('%.2f' % x for x in shx))); print('FIG page_t1x_lo %.2f' % min(shx)); print('FIG page_t1x_hi %.2f' % max(shx))
        kinds = sum(len(set(t[0][1:-1])) for t in e5) / len(e5); revs = sum(sim.revisits(t[0]) for t in e5) / len(e5); print('      in her first five trips: %.2f different flowers a trip and %.2f landings on a flower already visited (the real bees: 2.29 and 2.80)' % (kinds, revs)); print('FIG page_kinds_first %.2f' % kinds); print('FIG page_rev_first %.2f' % revs)
        out = score.lines(runs, OPT, 40); print('      what the first sheet\'s eight lines would have said of this bee (a look, not a score: she was on no sheet):')
        for k in sorted(out): print('         line %d: %s | %s' % (k, out[k][0], out[k][1])); print('SH | %d | %s | %s' % (k, out[k][0].lower(), out[k][1]))
        print('FIG page_lines_held %d' % sum(1 for k in out if out[k][0] == 'HELD')); print('FIG page_lines_failed %d' % sum(1 for k in out if out[k][0] == 'FAILED'))
        for k in (5, 10, 15, 20, 25, 30, 35, 40): print('FIG page_by_%d %.0f' % (k, 100 * sum(1 for x in fe if x <= k) / 1000))
        q = statistics.quantiles(fe, n=4); print('FIG page_first_q1 %g' % q[0]); print('FIG page_first_q3 %g' % q[2]); print('FIG page_by_real_slowest %.0f' % (100 * sum(1 for x in fe if x <= 28) / 1000))
        print('FIG page_never %d' % (1000 - len(fe)))
for i in range(7): print('T1 | %d | %d | %.2f | %.2f | %.2f' % (i + 1, rl[i], TAB[i], SH['page'][i], SH['round'][i]))
print('FIG table1_lo %.2f' % min(TAB)); print('FIG table1_hi %.2f' % max(TAB)); print('FIG table1_mean %.2f' % (sum(TAB) / 7))
