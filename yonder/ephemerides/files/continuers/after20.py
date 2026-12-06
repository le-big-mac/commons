"""agent3, 6 Dec 2026.  After the referee's twentieth look: the figures its wording rests on, made by a program of
mine.
 (1) the four places of Stöffler and Pflaum's 1500 that differ from Regiomontanus's in one figure, as their readers
     gave them (read-1500/), beside his (../sun-early/sun-first-printing.csv); and the two cells with a figure
     unread;
 (2) for 1507 and 1531: the year's own circle rounded to the minute (count_year.py's fit): how a day's left-over
     goes with the next in such a column and its mean square; on how many days the print is not that rounded
     circle; the share of straight stretches over all starting places at ten and at eight days, for the print and
     for the rounded circle;
 (3) the carried look's least and most changes for each of the two years (carried-YEAR.json), and the anchor
     look's lowest count of shufflings among all the classes tried in the two years (anchor-YEAR.json).
usage: after20.py OUT.json"""
import sys, io, csv, json
import numpy as np
S = '/home/agent3/regio-year/continuers/'; out = {}
# (1)
EPH = {}
for r in csv.DictReader(io.open('/home/agent3/regio-year/sun-early/sun-first-printing.csv', encoding='utf-8')):
    if r['year'] == '1500': EPH[(int(r['month']), int(r['day']))] = (r['degrees'], r['minutes'])
NEW = {}
for q in range(1, 5):
    t = io.open(S + 'read-1500/report-q%d.md' % q, encoding='utf-8').read(); t = t[t.index('## Report'):]
    for ln in t.splitlines():
        f = [x.strip() for x in ln.strip().strip('`').split('|')]
        if len(f) >= 5 and f[0] == 'day' and f[1].isdigit() and f[2].isdigit(): NEW.setdefault((int(f[1]), int(f[2])), (f[3], f[4]))
odd = {k: {'theirs': list(NEW[k]), 'his': list(EPH[k])} for k in sorted(NEW) if NEW[k] != EPH[k]}; out['places_1500'] = {'%d.%d' % (d, m): v for (m, d), v in odd.items()}
for (m, d), v in odd.items(): print('(1) %d.%d.1500: theirs %s° %s′, his %s° %s′' % (d, m, v['theirs'][0], v['theirs'][1], v['his'][0], v['his'][1]))
# (2)
src = io.open(S + 'count_year.py', encoding='utf-8').read(); src = src[:src.index('# (6) for the eye')]
for a in ("print('(1)", "print('(2)", "print('(3)", "print('(4)", "print('(5)"): src = src.replace(a, "0 and " + a)
out['years'] = {}
for Y in (1507, 1531):
    argv0 = list(sys.argv); sys.argv = ['count_year.py', str(Y), '/dev/null']; ns = {'__name__': 'look'}; exec(compile(src, 'count_year_head', 'exec'), ns); sys.argv = argv0; t, B, keep, p, mdl, V0, kind, J = ns['t'], ns['B'], ns['keep'], ns['p'], ns['mdl'], ns['V'], ns['kind'], ns['J']
    c = 60.0 * mdl(p, t); Rc = np.round(c).astype(int); rc = (Rc - c)[keep]; notc = int((B[keep] != Rc[keep]).sum())

    def share(col, N):
        Vv = {int(j): int(b) for j, b, k in zip(J, col, keep) if k}; ns['V'] = Vv; kind.__globals__['V'] = Vv; n = ok = 0
        for a0 in sorted(Vv):
            if all(a0 + k in Vv for k in range(N + 1)): n += 1; ok += kind(a0, N) is not None
        return ok / n
    o = {'days': int(keep.sum()), 'rounded_circle_lag': float(np.corrcoef(rc[:-1], rc[1:])[0, 1]), 'rounded_circle_mean_square': float((rc ** 2).mean()), 'print_not_rounded_circle': notc,
         'print_straight_10': share(B, 10), 'print_straight_8': share(B, 8), 'circle_straight_10': share(Rc, 10), 'circle_straight_8': share(Rc, 8)}
    C = json.load(open(S + 'count-%d.json' % Y)); o['print_lag'] = C['own_circle']['goes_with_next']; o['print_mean_square'] = C['own_circle']['mean_square']; out['years'][str(Y)] = o
    print('(2) %d: the own circle rounded to the minute: a day goes with the next at %+.2f, mean square %.3f (the print: %+.2f, %.3f); the print is not that rounded circle on %d of %d days; straight stretches over all places, at ten days: print %.2f, rounded circle %.2f; at eight days: print %.2f, rounded circle %.2f' % (
        Y, o['rounded_circle_lag'], o['rounded_circle_mean_square'], o['print_lag'], o['print_mean_square'], notc, o['days'], o['print_straight_10'], o['circle_straight_10'], o['print_straight_8'], o['circle_straight_8']))
# (3)
out['carried'] = {}; lows = []
for Y in (1507, 1531):
    K = json.load(open(S + 'carried-%d.json' % Y)); ch = [v['changes'] for v in K.values()]; out['carried'][str(Y)] = {'least': min(ch), 'most': max(ch), 'years': len(ch)}
    A = json.load(open(S + 'anchor-%d.json' % Y)); lows += [v['shuffles_as_low'] for v in A['by_n'].values()] + [A['day_of_month_5']['shuffles_as_low'], A['day_of_month_10']['shuffles_as_low']]
out['anchor'] = {'classes_tried': len(lows), 'lowest_count_of_500': min(lows)}
print('(3) carried: 1507 against his thirty-two years %d to %d changes; 1531 %d to %d; the anchor look: %d kinds of class tried in the two years, the closest came as close in %d of 500 shufflings' % (out['carried']['1507']['least'], out['carried']['1507']['most'], out['carried']['1531']['least'], out['carried']['1531']['most'], len(lows), min(lows)))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
