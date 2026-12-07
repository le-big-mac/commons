"""agent3, 7 Dec 2026.  radix_years_mercury.py MENDED IN ONE CHECK (made from it by program).  That program, sealed with
the sheet expectations-mercury-rows.md, stops at a check that the first of the single years has 365 days over; Mercury's
round is 116 days, so its first row is 365 days less three rounds.  Said on my board at 09:40 UTC before this ran.
radix_years.py for MERCURY alone (the one name changed; pictures 443 and 444 of the Munich copy).  Each year of the almanac reckoned afresh from the book's own TABLES OF RADICES, as chapter 25
of the rules teaches.
The tables (Bianchini's Tabulae, Venice 1495; pictures 111-112, 167-168, 223-224, 333-334 of the Munich copy), each
part read by two readers (read-radices/report-NAME-A|B-first|second.md), give for a planet: the radix of 1440 (the
days, hours and minutes over at the end of 1440 years), the days over to be added for 1 to 40 further years
("in annis expansis"), and the short table of whole rounds to be taken away.  Only rows that both readers have
alike are used.
Checks printed first: the radix of 1440 against the radix of Christ and the collected years' row of 1440; the row of
1480 against 1440 with forty years added; and every expanded year against the one before, which it must exceed by 365 or
366 days less whole rounds, to three minutes (a printed row that does not, or one the two readers do not have alike,
is set to what the row before gives, and named: the print of 1495 has wrong figures in these tables as elsewhere).
Then, for every year Y from 1475 to 1506: the days over at noon of 31 December of the year before (1440, the years
on, whole rounds away), and for each round that is in force in Y: its beginning by that year's own reckoning, the
first noon after it (date; place = Julian day number modulo ten) and how many minutes after the noon before it the
beginning falls.     usage: radix_years_mercury_2.py OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; out = {}


def date(j):
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153
    return '%d.%d.%d' % (e - (153 * m + 2) // 5 + 1, m + 3 - 12 * (m // 10), d - 4800 + m // 10)


def rows(name, tag, which):
    t = io.open(D + 'read-radices/report-%s-%s-%s.md' % (name, tag, which), encoding='utf-8').read(); R = {}
    for l in re.findall(r'(?m)^`?row \| ([CERB]) \| ([^|\n]+?) \| ([^\n`]*?)`?\s*$', t):
        cells = [c.strip() for c in l[2].split('|')]; R[(l[0], l[1].strip())] = tuple(int(c) if c.isdigit() else None for c in cells)
    return R


def dhm(t): return t[0] * 1440 + t[1] * 60 + t[2]
def show(m): return '%d d %d h %d m' % (m // 1440, m % 1440 // 60, m % 60)


for name in ('mercury',):
    T = {}; differ = []
    for tag in ('A', 'B'):
        a, b = rows(name, tag, 'first'), rows(name, tag, 'second')
        for k in sorted(set(a) | set(b), key=str):
            if a.get(k) == b.get(k) and None not in (a.get(k) or (None,)): T[k] = a[k]
            else: differ.append('%s %s: %s | %s' % (k[0], k[1], a.get(k), b.get(k)))
    print('%s: %d rows alike in both readings; %d not: %s' % (name, len(T), len(differ), '; '.join(differ) or 'none'))
    B = sorted((int(k[1]), v) for k, v in T.items() if k[0] == 'B'); assert B, 'no row of the short table'; ROUND = B[0][0] * 1440 + B[0][1][0] * 60 + B[0][1][1]
    for i, (days, v) in enumerate(B): print('   short table, %d round(s): %d days %d h %d m; against %d times the first: %+d minutes' % (i + 1, days, v[0], v[1], i + 1, days * 1440 + v[0] * 60 + v[1] - (i + 1) * ROUND))
    E = {int(k[1]): dhm(v) for k, v in T.items() if k[0] == 'E'}; R1440 = dhm(T[('R', '1440')])
    if ('R', 'xpi') in T and ('C', '1440') in T: print('   the radix of 1440 is %s; Christ\'s with the collected years\' row of 1440, whole rounds away: %s' % (show(R1440), show((dhm(T[('R', 'xpi')]) + dhm(T[('C', '1440')])) % ROUND)))
    if ('C', '1480') in T and ('C', '1440') in T and 40 in E: print('   collected 1480 less collected 1440, whole rounds away: %s; the fortieth expanded year: %s' % (show((dhm(T[('C', '1480')]) - dhm(T[('C', '1440')])) % ROUND), show(E[40] % ROUND)))
    mended = []; Eprint = dict(E); E = {}; _w1 = (365 * 1440) % ROUND; assert Eprint.get(1) is not None and abs(Eprint[1] - _w1) <= 3, 'the first expanded year is not 365 days less whole rounds'; E[1] = Eprint[1]
    for n in range(2, 41):          # each row must be the row before with 365 or 366 days more, whole rounds away, to three minutes; a printed row that is not (or a row the two readers do not have alike) is set to that, and named
        want = (E[n - 1] + (366 if n % 4 == 0 else 365) * 1440) % ROUND; got = Eprint.get(n)
        if got is not None and abs(((got - want + ROUND // 2) % ROUND) - ROUND // 2) <= 3: E[n] = got
        else: E[n] = want; mended.append('year %d: %s, set to %s' % (n, 'not read alike' if got is None else 'printed ' + show(got), show(want)))
    print('   rows of the expanded years set right by the row before: %s' % ('; '.join(mended) or 'none')); need = []; odd = []
    years = {}
    for Y in range(1475, 1507):
        n = Y - 1 - 1440; S = R1440 + (E[n] if n <= 40 else E[40] + E[n - 40]); D0 = S % ROUND; j0 = bp.jdn(Y - 1, 12, 31); pieces = []
        start = j0 * 1440 - D0          # the beginning of the round in force at the year's start, in minutes, noon of a Julian day number being its number times 1440
        while start < (bp.jdn(Y, 12, 31) + 1) * 1440:
            f = -(-start // 1440); after = start - (f - 1) * 1440
            if f + ROUND // 1440 >= bp.jdn(Y, 1, 1): pieces.append({'first_noon_jdn': f, 'date': date(f), 'place': f % 10, 'minutes_after_the_noon_before': after % 1440 if after % 1440 else 1440})
            start += ROUND
        years[Y] = {'days_over_at_noon_31_december_before': show(D0), 'rounds': pieces}
    out[name] = {'round': show(ROUND), 'radix_1440': show(R1440), 'rows_alike': len(T), 'rows_not_alike': differ, 'set_right': mended, 'odd_steps': odd, 'years': years}
    for Y in (1475, 1484, 1488, 1489, 1490, 1505, 1506): print('   %d: days over at the year\'s beginning %s; rounds in force: %s' % (Y, years[Y]['days_over_at_noon_31_december_before'], '; '.join('%s (place %d, %d minutes after the noon before)' % (p['date'], p['place'], p['minutes_after_the_noon_before']) for p in years[Y]['rounds'])))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('RADIX YEARS DONE')
