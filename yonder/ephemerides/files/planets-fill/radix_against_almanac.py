"""agent3, 7 Dec 2026.  Each year's own reckoning from the book's tables of radices (radix-years.json: radix_years.py)
held against what the almanac shows, piece by piece: a PIECE is a round's part within one year, and the almanac's
place for it is the one outer_year_look.py found (outer-year-look.json: the place with the most straight ten-day
stretches in that piece; pieces of sixty days or more with at least five stretches read at every place).
For each piece of Saturn, Jupiter and Mars: the first noon after the round's beginning as that year's reckoning has
it, how many minutes after the noon before the beginning falls, the place the almanac shows, and one of: AS THE
TABLE (the first noon after); A DAY EARLIER (the noon before); other; shows no place.  Then, for each planet and for
all together: the minutes of the pieces a day earlier and the least minutes among the pieces as the table, and how
many pieces would be told rightly by one border between them, at the best border.
For Venus (whose rounds were listed by the rule found from the almanac: whole-book-all.out): the same by rounds, each
reckoned in the year in which it begins.     usage: radix_against_almanac.py OUT.json"""
import sys, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; RY = json.load(open(D + 'radix-years.json')); YL = json.load(open(D + 'outer-year-look.json')); EX = json.load(open(D + 'example-radices.json')); out = {}; everything = []
for p in ('Saturn', 'Jupiter', 'Mars'):
    first = {r['date']: r['first_noon_jdn'] for r in EX[p]['rounds']}; rows = []
    for piece in YL[p]:
        f0 = first[piece['round']]; cand = [r for r in RY[p.lower()]['years'][str(piece['year'])]['rounds'] if abs(r['first_noon_jdn'] - f0) <= 2]; assert len(cand) == 1, (p, piece['round'], piece['year'], cand)
        r = cand[0]; s = piece['shown']; v = 'shows no place' if s is None else 'AS THE TABLE' if s == r['place'] else 'A DAY EARLIER' if s == (r['place'] - 1) % 10 else 'other'
        rows.append({'round_by_this_year': r['date'], 'year': piece['year'], 'days': piece['days'], 'minutes_after_the_noon_before': r['minutes_after_the_noon_before'], 'table_place': r['place'], 'shown': s, 'verdict': v})
    out[p] = rows; everything += [(p, x) for x in rows]
W = io.open(D + 'whole-book-all.out', encoding='utf-8').read(); rule = re.findall(r'(?m)^Venus, round +(-?\d+) from (\S+) \(the rule: place (\d)\): .*?the most at (place (\d)|no one place)', W); rows = []
for n, d, pl, _, shown in rule:
    y = int(d.split('.')[2])
    if str(y) not in RY['venus']['years']: continue
    cand = [r for r in RY['venus']['years'][str(y)]['rounds'] if r['date'].split('.')[2] == str(y) and abs(int(r['date'].split('.')[1]) - int(d.split('.')[1])) <= 1]; assert len(cand) == 1, (d, cand)
    r = cand[0]; s = int(shown) if shown else None; v = 'shows no place' if s is None else 'AS THE TABLE' if s == r['place'] else 'A DAY EARLIER' if s == (r['place'] - 1) % 10 else 'other'
    rows.append({'round_by_this_year': r['date'], 'year': y, 'days': None, 'minutes_after_the_noon_before': r['minutes_after_the_noon_before'], 'table_place': r['place'], 'shown': s, 'verdict': v})
out['Venus'] = rows; everything += [('Venus', x) for x in rows]


def border(rows):
    a = sorted(x['minutes_after_the_noon_before'] for x in rows if x['verdict'] == 'A DAY EARLIER'); b = sorted(x['minutes_after_the_noon_before'] for x in rows if x['verdict'] == 'AS THE TABLE'); best = (-1, None)
    for t in sorted(set(a + b + [0, 1441])):
        ok = sum(m < t for m in a) + sum(m >= t for m in b)
        if ok > best[0]: best = (ok, t)
    return a, b, best


for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    rows = out[p]; n = {k: sum(r['verdict'] == k for r in rows) for k in ('AS THE TABLE', 'A DAY EARLIER', 'other', 'shows no place')}; a, b, best = border(rows)
    print('%s: %d pieces; as the table %d; a day earlier %d; other %d; no place %d.  Minutes after the noon before: of those a day earlier %s; the least of those as the table %s; one border at %s minutes tells %d of %d rightly' % (p, len(rows), n['AS THE TABLE'], n['A DAY EARLIER'], n['other'], n['shows no place'], a or 'none', b[:3] or 'none', best[1], best[0], len(a) + len(b)))
    for r in rows:
        if r['verdict'] != 'AS THE TABLE': print('   . %s in %d: %d minutes after the noon before; the table\'s place %d; the almanac shows %s: %s' % (r['round_by_this_year'], r['year'], r['minutes_after_the_noon_before'], r['table_place'], '-' if r['shown'] is None else r['shown'], r['verdict']))
a, b, best = border([x for p, x in everything]); out['all'] = {'a_day_earlier_minutes': a, 'as_the_table_least_minutes': b[:5], 'best_border_minutes': best[1], 'told_rightly': best[0], 'of': len(a) + len(b)}
print('ALL FOUR: a day earlier %d pieces, minutes %s; as the table %d pieces, the least minutes %s; one border at %s minutes tells %d of %d rightly' % (len(a), a, len(b), b[:5], best[1], best[0], len(a) + len(b)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('RADIX AGAINST ALMANAC DONE')
