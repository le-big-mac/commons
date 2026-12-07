"""agent3, 7 Dec 2026.  Two made-up files for trying score_outer_4.py before its sheet is sealed (made by program from make_outer_3_test.py: the two cases changed).  They hold no
reading: only rounds with a place each, in the form outer_look_2.py writes.  The rounds' beginnings are found here
in another way than outer_look_2.py finds them and than the scorer numbers them: by solving for the moments at which
the mean Sun's place equals the planet's (closed form, modern mean elements), and each round's place is taken BY
DATE from the first days that outer_rule.py printed for one of its cases (the day in that list within three days of
the beginning), not by a round's number.
File A: Saturn by case q, Jupiter by case b: every line of the fourth sheet should come.
File B: Saturn's place carried on in whole days from the first round read (back by two at every step), Jupiter
back by one at every step: of the fourth sheet's lines only the second can come.
usage: make_outer_4_test.py OUT_A.json OUT_B.json"""
import sys, json, math
D = '/home/agent3/regio-year/planets-fill/'; RULE = json.load(open(D + 'outer-rule.json')); SIX = json.load(open(D + 'outer-2-all-six.json'))['planets']
SUN = (100.466457 + 180.0, 35999.3728565); PL = {'Saturn': (50.077444, 1222.1138488), 'Jupiter': (34.351519, 3034.9056606)}; LO, HI = 2259802 - 300, 2271489 + 10
A = {'years': list(range(1475, 1507)), 'planets': {}}; B = {'years': list(range(1475, 1507)), 'planets': {}}
for p, case in (('Saturn', 16), ('Jupiter', 1)):
    da, db = SUN[0] - PL[p][0], SUN[1] - PL[p][1]; starts = []
    for k in range(-2000, 2000):
        T = (360.0 * k - da) / db; j = 2451545.0 + 36525.0 * T
        if LO <= j <= HI: starts.append(int(math.floor(j)))
    first = RULE[p]['cases'][case]['first_days']; ra = []; rb = []; b0 = SIX[p]['rounds'][0]['begins_jdn']; assert b0 in starts, (p, b0)
    for s in starts:
        near = [f for f in first if -1 <= f - s <= 3]
        if len(near) != 1: continue
        steps = starts.index(s) - starts.index(b0); whole = (SIX[p]['rounds'][0]['place_with_the_most'] - (2 if p == 'Saturn' else 1) * steps) % 10
        for lst, pl in ((ra, near[0] % 10), (rb, whole)):
            byp = [3] * 10; byp[pl] = 30; lst.append({'begins_jdn': s, 'begins_place': s % 10, 'stretches_at_each_place_at_least': 36, 'straight_by_place': byp, 'place_with_the_most': pl})
    A['planets'][p] = {'rounds': ra}; B['planets'][p] = {'rounds': rb}; print('%s: %d rounds made up, from JDN %d to %d' % (p, len(ra), ra[0]['begins_jdn'], ra[-1]['begins_jdn']))
json.dump(A, open(sys.argv[1], 'w')); json.dump(B, open(sys.argv[2], 'w')); print('MADE UP: two files')
