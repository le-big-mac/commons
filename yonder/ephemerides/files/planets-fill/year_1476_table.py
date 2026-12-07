"""agent3, 7 Dec 2026.  A table from two looks (smooth-years-look-2.json, turnbacks-look.json), made before any
sentence on 1476 is written: for Saturn, Jupiter, Mars and Venus and each year,
  E  how far the almanac's column passes the best of its three made-up fillings (days in a hundred whose fourth
     difference is 0 or 1 minute: the almanac less the greatest of the three), and
  T  the share of the changes of the daily step that turn back, with the number of changes;
and for each planet the years ranked by E, and where 1476 stands.     usage: year_1476_table.py OUT.json"""
import sys, json
D = '/home/agent3/regio-year/planets-fill/'; A = json.load(open(D + 'smooth-years-look-2.json')); T = json.load(open(D + 'turnbacks-look.json')); out = {}
pc = lambda t: 100.0 * t[0] / t[1]
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    E = {}; row = {}
    for y in range(1475, 1507):
        r = A[p][str(y)]; best = max(pc(r[k]) for k in ('N', 'R', 'G')); E[y] = pc(r['almanac']) - best; t = T[p][str(y)]
        row[str(y)] = {'almanac': round(pc(r['almanac'])), 'best made-up': round(best), 'E': round(E[y], 1), 'turn back': t[0], 'changes': t[1], 'T': round(float(t[0]) / t[1], 2)}
    rank = sorted(E, key=lambda y: -E[y]); out[p] = {'years': row, 'ranked by E': rank}
    others = [y for y in range(1475, 1507) if y != 1476]
    print('%s: 1476: the almanac %d, the best made-up %d (E %+.0f); turns back in %d of %d changes (%.2f)' % (p, row['1476']['almanac'], row['1476']['best made-up'], E[1476], row['1476']['turn back'], row['1476']['changes'], row['1476']['T']))
    print('   the other years: E from %+.0f to %+.0f; the five greatest: %s' % (min(E[y] for y in others), max(E[y] for y in others), '; '.join('%d %+.0f' % (y, E[y]) for y in [z for z in rank if z != 1476][:5])))
    print('   the other years: changes from %d to %d; T from %.2f to %.2f; the five least T: %s' % (min(row[str(y)]['changes'] for y in others), max(row[str(y)]['changes'] for y in others), min(row[str(y)]['T'] for y in others), max(row[str(y)]['T'] for y in others), '; '.join('%d %.2f (%d of %d)' % (y, row[str(y)]['T'], row[str(y)]['turn back'], row[str(y)]['changes']) for y in sorted(others, key=lambda y: row[str(y)]['T'])[:5])))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('YEAR 1476 TABLE DONE')
