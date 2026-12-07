"""agent3, 7 Dec 2026.  What the book's own lengths of the rounds foretell for Saturn and Jupiter in the years of
Regiomontanus's Ephemerides that are not read yet.
The rules printed with Bianchini's tables (chapter 14) give Saturn's round as 378 days 2 hours 12 minutes and
Jupiter's as 398 days 21 hours 12 minutes; by chapter 25 a table's day falls some hours before the noon it is set
against, so a round's first reckoned day is the first noon after the table's own moment.  If round n's moment is
m0 + n * P, its first day is the first whole day at or after it, and the place (that day's Julian day number modulo
ten) goes back by 2 from round to round for Saturn (by 1 for Jupiter) but for one step in about eleven (about nine),
which is 1 (2).  WHICH steps those are hangs on the hours of the first round, which the six rounds read (1484 to
1489: outer-2-all-six.json) leave partly open.  This program takes every thousandth of a day
for those hours, keeps the ones that give the six places as read, and prints the cases that are left: for each,
the place of every round that begins in the book's years.
usage: outer_rule.py OUT.json"""
import sys, json, io, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; SIX = json.load(open(D + 'outer-2-all-six.json'))['planets']
P = {'Saturn': 378 + (2 + 12 / 60.0) / 24.0, 'Jupiter': 398 + (21 + 12 / 60.0) / 24.0}; J0, J1 = bp.jdn(1475, 1, 1), bp.jdn(1506, 12, 31); out = {}


def date(j):
    # Julian calendar from the Julian day number
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153
    return '%d.%d.%d' % (e - (153 * m + 2) // 5 + 1, m + 3 - 12 * (m // 10), d - 4800 + m // 10)


assert date(bp.jdn(1484, 1, 10)) == '10.1.1484' and date(bp.jdn(1506, 12, 31)) == '31.12.1506' and date(bp.jdn(1475, 3, 1)) == '1.3.1475'
for p in ('Saturn', 'Jupiter'):
    R = SIX[p]['rounds']; assert len(R) == 6; seen = [r['place_with_the_most'] for r in R]
    F0 = R[0]['begins_jdn'] + ((seen[0] - R[0]['begins_place']) % 10); assert F0 % 10 == seen[0] and 0 <= F0 - R[0]['begins_jdn'] <= 2          # the first read round's first day in the almanac
    ns = [n for n in range(-12, 26) if J0 - 200 <= F0 + n * P[p] <= J1]; cases = {}
    for k in range(1000):
        h = k / 1000.0; first = lambda n: -int(-(F0 - h + n * P[p]) // 1)          # the first whole day at or after the moment
        if [first(n) % 10 for n in range(6)] != seen: continue
        key = tuple(first(n) for n in ns); cases.setdefault(key, []).append(h)
    out[p] = {'round_days': round(P[p], 4), 'first_read_round_first_day': F0, 'rounds': ns, 'cases': []}
    print('%s: round %.4f days by chapter 14; the six rounds read show the places %s; hours of the first read round before noon that give them: %.3f to %.3f of a day; cases left: %d' % (p, P[p], ' '.join(map(str, seen)), min(min(v) for v in cases.values()), max(max(v) for v in cases.values()), len(cases)))
    for i, (key, hs) in enumerate(sorted(cases.items(), key=lambda kv: min(kv[1]))):
        pl = [f % 10 for f in key]; st = [(a - b) % 10 for a, b in zip(pl, pl[1:])]; odd = [ns[j + 1] for j, s in enumerate(st) if s != (2 if p == 'Saturn' else 1)]
        out[p]['cases'].append({'hours_from': min(hs), 'hours_to': max(hs), 'first_days': list(key), 'places': pl, 'odd_step_into_round': odd})
        print('  case %s (hours %.3f to %.3f): places of rounds %d to %d: %s; the odd step is the one INTO round %s' % ('abcdefghijklmnopqrstuvwxyz'[i], min(hs), max(hs), ns[0], ns[-1], ' '.join(map(str, pl)), ', '.join(map(str, odd))))
    print('  rounds and the day each begins by the middle case: ' + '; '.join('%d: %s' % (n, date(f)) for n, f in zip(ns, sorted(cases.items(), key=lambda kv: min(kv[1]))[len(cases) // 2][0])))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('OUTER RULE DONE')
