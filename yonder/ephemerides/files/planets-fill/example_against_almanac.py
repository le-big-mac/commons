"""agent3, 7 Dec 2026.  The first days of the planets' rounds as the book's worked examples give them
(example-radices.json: nothing fitted) held against what the almanac shows, round by round.
  Venus: the rounds as whole_book.py listed them (whole-book-all.out): the day the rule found from the almanac
    gives, and whether the round shows that place.
  Saturn and Jupiter: the rounds of outer_look_2.py's output named on the command line (the place with the most
    straight ten-day stretches), numbered as in score_outer_3.py.
  Mars: the place shown by each year read whole (mars-place-twenty.json, mars-place-twelve.json: the place ending in
    3 where mars_place.py says the year shows it, else the place with the most straight stretches), against the
    place of the round in force on 1 July of that year.
For each round: the example's first noon, how many minutes after the noon before it the moment falls, the place
the almanac shows, and one of: AS THE EXAMPLE; A DAY EARLIER (the noon before the moment); other; shows no place.
usage: example_against_almanac.py OUTER.json OUT.json"""
import sys, io, re, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
D = '/home/agent3/regio-year/planets-fill/'; EX = json.load(open(D + 'example-radices.json')); out = {}
from fractions import Fraction as _F
_dhm = lambda d, h, m: _F(d) + _F(h, 24) + _F(m, 1440); _P = {'Venus': _dhm(583, 22, 14), 'Saturn': _dhm(378, 2, 12), 'Jupiter': _dhm(398, 21, 12), 'Mars': _dhm(779, 22, 23)}
_at51 = bp.jdn(1451, 1, 4) + _dhm(0, 17, 41); _T = {'Venus': _at51 - 205, 'Saturn': _at51 - _dhm(124, 13, 39), 'Mars': bp.jdn(1447, 11, 17) + _dhm(0, 18, 40) - _dhm(191, 21, 1), 'Jupiter': bp.jdn(1449, 12, 31) - _dhm(36, 21, 48)}          # the examples' radices again, in whole minutes, so that the minutes printed are exact
def mins(p, r):
    t = _T[p] + r['rounds_after_the_example'] * _P[p]; f = -(-t // 1); assert f == r['first_noon_jdn'] and abs(float(f - t) - r['hours_before_noon_days']) < 0.001, (p, r); return int((t - (f - 1)) * 1440)


def tell(p, rows):
    out[p] = rows; n = {k: sum(r['verdict'] == k for r in rows) for k in ('AS THE EXAMPLE', 'A DAY EARLIER', 'other', 'shows no place')}
    for r in rows: print('   %-11s the moment %4d minutes after the noon before; the example\'s place %d; the almanac shows %s: %s' % (r['date'], r['minutes_after_the_noon_before'], r['example_place'], '-' if r['shown'] is None else r['shown'], r['verdict']))
    print(('%s: %d ' + ('years' if p == 'Mars' else 'rounds') + '; as the example %d; a day earlier %d (their minutes after the noon before: %s); other %d; no place %d; the least minutes among those AS THE EXAMPLE: %s') % (p, len(rows), n['AS THE EXAMPLE'], n['A DAY EARLIER'], ', '.join(str(r['minutes_after_the_noon_before']) for r in rows if r['verdict'] == 'A DAY EARLIER') or 'none', n['other'], n['shows no place'], min([r['minutes_after_the_noon_before'] for r in rows if r['verdict'] == 'AS THE EXAMPLE'] or [None])))


def verdict(ex, shown):
    return 'shows no place' if shown is None else 'AS THE EXAMPLE' if shown == ex else 'A DAY EARLIER' if shown == (ex - 1) % 10 else 'other'


# Venus
W = io.open(D + 'whole-book-all.out', encoding='utf-8').read(); rule = re.findall(r'(?m)^Venus, round +(-?\d+) from (\S+) \(the rule: place (\d)\): .*?the most at (place (\d)|no one place)', W); rows = []
for r in EX['Venus']['rounds']:
    hit = [x for x in rule if x[1] == r['date']]; shown = (int(hit[0][4]) if hit and hit[0][4] else None)
    if not hit: continue
    rows.append({'date': r['date'], 'minutes_after_the_noon_before': mins('Venus', r), 'example_place': r['place'], 'shown': shown, 'verdict': verdict(r['place'], shown)})
print('Venus (%d rounds listed by the rule found from the almanac; %d of them begin on the example\'s day):' % (len(rule), len(rows))); tell('Venus', rows)
# Saturn and Jupiter
B = json.load(open(sys.argv[1]))['planets']
for p in ('Saturn', 'Jupiter'):
    rows = []
    for r in EX[p]['rounds']:
        hit = [x for x in B[p]['rounds'] if -3 <= x['begins_jdn'] - r['first_noon_jdn'] <= 1]
        if not hit: continue
        assert len(hit) == 1; shown = hit[0]['place_with_the_most']; rows.append({'date': r['date'], 'minutes_after_the_noon_before': mins(p, r), 'example_place': r['place'], 'shown': shown, 'verdict': verdict(r['place'], shown), 'stretches_at_each_place_at_least': hit[0]['stretches_at_each_place_at_least']})
    print('%s:' % p); tell(p, rows)
# Mars
M = {}; [M.update({int(y): v for y, v in json.load(open(D + f)).items() if y.isdigit()}) for f in ('mars-place-twenty.json', 'mars-place-twelve.json')]; rows = []
for y in sorted(M):
    mid = bp.jdn(y, 7, 1); r = [x for x in EX['Mars']['rounds'] if x['first_noon_jdn'] <= mid][-1]; S = M[y]['straight_by_place']; shown = 3 if M[y]['shows'] else S.index(max(S)) if S.count(max(S)) == 1 else None          # mars_place.py's own test for the place ending in 3 (straight stretches, or stretches that never turn back); else the place with the most straight ones
    rows.append({'date': 'year %d (round of %s)' % (y, r['date']), 'minutes_after_the_noon_before': mins('Mars', r), 'example_place': r['place'], 'shown': shown, 'verdict': verdict(r['place'], shown)})
print('Mars, by years (the round in force on 1 July; the place with the most straight ten-day stretches in the year):'); tell('Mars', rows)
json.dump(out, open(sys.argv[2], 'w'), indent=1); print('EXAMPLE AGAINST ALMANAC DONE')
