"""agent3, 7 Dec 2026.  With NOTHING fitted: the two rounds of Venus held against Bianchini's table at the hours and at
the mix of sub-tables that the book's own worked example gives (example-radices.json: 0.809 and 0.103 of a day before
noon; example-centre-2.json: 0.644 of the way from 3 20 to 3 30 in 1484, 0.856 of the way from 5 40 to 5 50 in 1490).
For each round: D of venus_places.py (the almanac's Venus less the mixed table's Locus, less the book's mean Sun at
the round's beginning: after_34_counts.py's own function), the almanac's Venus less Locus itself against the
example's motion carried on (modulo a sign), and how many of the advances of tens and of fives lie within one and
within two minutes of the table's.     usage: example_hours_places.py OUT.json"""
import io, sys, json, statistics
D = '/home/agent3/regio-year/planets-fill/'; OUT = sys.argv[1]; s34 = io.open(D + 'after_34_counts.py', encoding='utf-8').read(); a = s34.index('import io, sys, json, statistics'); b = s34.index("R84 = (0, 'read-bianchini-venus', 'v320', 'v330')"); g = {}; sys.argv = ['x', '/dev/null']
exec(s34[a:b], g); EX = {r['date']: r for r in json.load(open(D + 'example-radices.json'))['Venus']['rounds']}; C = json.load(open(D + 'example-centre-2.json')); out = {}
for name, date, R in (('1484', '10.1.1484', (0, 'read-bianchini-venus', 'v320', 'v330')), ('1490', '2.6.1490', (4, 'read-bianchini-venus-3', 'v540', 'v550'))):
    d = EX[date]['hours_before_noon_days']; f = C[name]['fraction_to_the_next']; Dv = g['Dval'](*R, f, d)[0]; ns, fixed = g['g']['g0']['load'](*R);          # after_34_counts.py's text keeps venus_places.py's names in a table of its own, called g there
    res = ns['res']; t, v = res(f, d, ns['tens']), res(f, d, ns['fives'])
    out[name] = {'hours': d, 'fraction': f, 'D_minutes': round(Dv, 2), 'tens': len(t), 'tens_within_one': sum(abs(x) <= 1.0 for x in t), 'tens_within_two': sum(abs(x) <= 2.0 for x in t), 'fives': len(v), 'fives_within_one': sum(abs(x) <= 1.0 for x in v), 'fives_within_two': sum(abs(x) <= 2.0 for x in v), 'sum': round(sum(abs(x) for x in t + v), 1)}
    print('round of %s, at %.3f of a day and %.3f of the way: D = %+.2f minutes of arc; advances of tens within one minute %d and within two %d of %d; of fives %d and %d of %d; sum of all differences %.1f' % (name, d, f, Dv, out[name]['tens_within_one'], out[name]['tens_within_two'], len(t), out[name]['fives_within_one'], out[name]['fives_within_two'], len(v), out[name]['sum']))
json.dump(out, open(OUT, 'w'), indent=1); print('EXAMPLE HOURS PLACES DONE')
