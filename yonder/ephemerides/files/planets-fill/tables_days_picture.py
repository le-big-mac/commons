"""agent3, 7 Dec 2026 (night).  The numbers for a picture on the page: where the almanac's ten-day count begins,
held against the day that Bianchini's tables give.  Nothing is counted anew: the counts are those of
outer_year_look.py (Saturn, Jupiter, Mars: for each PIECE, a round's part within one year, the evenly filled
ten-day stretches by the place at which they begin, the last figure of the Julian day number) and of
whole_book_all (Venus: the same by whole rounds; its round begun in 1474, before the book's first year, is left
out here as it is there), and the tables' place for each piece is that of
radix_against_almanac.py (the first noon after the round's beginning, reckoned in that year from the tables of
radices).  Here each piece's ten counts are turned so that the tables' place stands at nought: the count at
"k days after the tables' day", k from -4 to +5.  Checked against the page's figures: 168 pieces, 163 that show a
place, 151 at the tables' day, 9 a day before.     usage: tables_days_picture.py OUT.json"""
import sys, json
D = '/home/agent3/regio-year/planets-fill/'; YL = json.load(open(D + 'outer-year-look.json')); RA = json.load(open(D + 'radix-against-almanac.json')); WB = json.load(open(D + 'whole-book-all.json')); out = {}; tot = {'t': 0, 'e': 0, 'o': 0, 'n': 0}
CODE = {'AS THE TABLE': 't', 'A DAY EARLIER': 'e', 'other': 'o', 'shows no place': 'n'}
def turn(counts, place): return [counts[(place + k) % 10] for k in range(-4, 6)]
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    rows = RA[p]; P = []
    if p == 'Venus':
        VR = [v for v in WB['venus_rounds'] if v['begins'] in set(r['round_by_this_year'] for r in rows)]; assert len(VR) == len(rows) == 20 and len(WB['venus_rounds']) == 21 and WB['venus_rounds'][0]['begins'] == '7.6.1474'          # the round begun in 1474, before the book's first year, has no reckoning in its own year and is left out, as in radix_against_almanac.py
        for v, r in zip(VR, rows):
            assert v['begins'] == r['round_by_this_year'] and v['place_with_the_most'] == r['shown'], (v['begins'], r)
            P.append({'round': r['round_by_this_year'], 'year': r['year'], 'days': None, 'place': r['table_place'], 'counts': turn(v['straight_by_place'], r['table_place']), 'v': CODE[r['verdict']]})
    else:
        assert len(YL[p]) == len(rows)
        for y, r in zip(YL[p], rows):
            assert y['year'] == r['year'] and y['days'] == r['days'] and y['shown'] == r['shown'], (p, y, r)
            P.append({'round': r['round_by_this_year'], 'year': r['year'], 'days': y['days'], 'place': r['table_place'], 'counts': turn(y['straight_by_place'], r['table_place']), 'v': CODE[r['verdict']]})
    for x in P:
        c = x['counts']; tot[x['v']] += 1
        if x['v'] == 't': assert c[4] == max(c) and c.count(max(c)) == 1, (p, x)          # the most at the tables' day, and nowhere else as many
        if x['v'] == 'e': assert c[3] == max(c) and c.count(max(c)) == 1, (p, x)          # the most a day before
    n = dict((k, sum(1 for x in P if x['v'] == k)) for k in 'teon'); out[p] = {'pieces': P, 'as the table': n['t'], 'a day earlier': n['e'], 'other': n['o'], 'no place': n['n']}
    share0 = sorted(100.0 * x['counts'][4] / sum(x['counts']) for x in P if x['v'] == 't')
    print('%-7s %2d pieces: the most at the tables\' day in %2d, a day before in %d, elsewhere in %d, at no one place in %d; where it is at the tables\' day, that day has %d to %d in a hundred of the piece\'s straight stretches (the middle one %d)' % (p + ':', len(P), n['t'], n['e'], n['o'], n['n'], round(share0[0]), round(share0[-1]), round(share0[len(share0) // 2])))
    for x in P:
        if x['v'] != 't': print('     %s in %d: %s   (%s)' % (x['round'], x['year'], ' '.join('%2d' % v for v in x['counts']), {'e': 'a day before', 'o': 'elsewhere', 'n': 'no one place'}[x['v']]))
N = sum(tot.values()); assert (N, N - tot['n'], tot['t'], tot['e'], tot['o']) == (168, 163, 151, 9, 3), tot
out['all'] = {'pieces': N, 'show a place': N - tot['n'], 'as the table': tot['t'], 'a day earlier': tot['e'], 'other': tot['o']}
print('all four: %d pieces; %d show a place; %d at the tables\' day; %d a day before; %d elsewhere' % (N, N - tot['n'], tot['t'], tot['e'], tot['o']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('TABLES DAYS PICTURE DONE')
