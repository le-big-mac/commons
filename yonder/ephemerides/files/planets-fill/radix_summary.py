"""agent3, 7 Dec 2026.  The figures that the page tells from radix-against-almanac.json (radix_against_almanac.py):
the pieces (a round's part within one year) of Saturn, Jupiter and Mars and the rounds of Venus, by what the almanac
shows against the table's own first noon; then the pieces whose round begins less than two hours (120 minutes) after
a noon, sorted into the year 1476, the year 1506 and the other years, with their minutes; and the rounds that show
the table's day in one year and the day before in the next or the year before.
usage: radix_summary.py OUT.json"""
import sys, json
D = '/home/agent3/regio-year/planets-fill/'; R = json.load(open(D + 'radix-against-almanac.json')); out = {'by_planet': {}}
for p in ('Saturn', 'Jupiter', 'Mars', 'Venus'):
    out['by_planet'][p] = {k: sum(r['verdict'] == k for r in R[p]) for k in ('AS THE TABLE', 'A DAY EARLIER', 'other', 'shows no place')}; out['by_planet'][p]['pieces'] = len(R[p])
allp = [(p, r) for p in ('Saturn', 'Jupiter', 'Mars', 'Venus') for r in R[p]]; near = [(p, r) for p, r in allp if r['minutes_after_the_noon_before'] < 120 and r['verdict'] in ('AS THE TABLE', 'A DAY EARLIER')]
grp = lambda y: '1476' if y == 1476 else '1506' if y == 1506 else 'other years'
for g in ('other years', '1506', '1476'):
    e = sorted((r['minutes_after_the_noon_before'], p, r['year'], r['days']) for p, r in near if grp(r['year']) == g and r['verdict'] == 'A DAY EARLIER'); t = sorted((r['minutes_after_the_noon_before'], p, r['year'], r['days']) for p, r in near if grp(r['year']) == g and r['verdict'] == 'AS THE TABLE')
    out[g] = {'a_day_earlier': e, 'as_the_table': t}
    print('%s, rounds that begin less than two hours after a noon: a day earlier %s; as the table %s' % (g, '; '.join('%d min (%s %d)' % x[:3] for x in e) or 'none', '; '.join('%d min (%s %d%s)' % (x[0], x[1], x[2], ', a piece of %d days' % x[3] if x[3] and x[3] < 100 else '') for x in t) or 'none'))
far = sorted((r['minutes_after_the_noon_before'], p, r['year']) for p, r in allp if r['minutes_after_the_noon_before'] >= 120 and r['verdict'] == 'A DAY EARLIER'); out['a_day_earlier_two_hours_or_more'] = far
print('a day earlier although the round begins two hours or more after a noon: %s' % ('; '.join('%d min (%s %d)' % x for x in far) or 'none'))
ch = []
for p in ('Saturn', 'Jupiter', 'Mars'):
    rows = R[p]
    for x, y in zip(rows, rows[1:]):
        if x['round_by_this_year'].split('.')[2] == y['round_by_this_year'].split('.')[2] and abs(x['minutes_after_the_noon_before'] - y['minutes_after_the_noon_before']) <= 3 and y['year'] == x['year'] + 1 and {x['verdict'], y['verdict']} == {'AS THE TABLE', 'A DAY EARLIER'}:
            ch.append({'planet': p, 'round': x['round_by_this_year'], 'minutes': x['minutes_after_the_noon_before'], 'years': [x['year'], y['year']], 'shows': [x['verdict'], y['verdict']], 'days': [x['days'], y['days']]})
out['change_at_a_new_year'] = ch
for c in ch: print('the round of %s of %s (%d minutes after a noon): in %d %s (%d days), in %d %s (%d days)' % (c['planet'], c['round'], c['minutes'], c['years'][0], c['shows'][0].lower(), c['days'][0], c['years'][1], c['shows'][1].lower(), c['days'][1]))
tot = {k: sum(out['by_planet'][p][k] for p in out['by_planet']) for k in ('AS THE TABLE', 'A DAY EARLIER', 'other', 'shows no place', 'pieces')}; out['all'] = tot
print('all four: %d pieces; as the table %d; a day earlier %d; other %d; no place %d' % (tot['pieces'], tot['AS THE TABLE'], tot['A DAY EARLIER'], tot['other'], tot['shows no place']))
oth = [(p, r['round_by_this_year'], r['year'], r['shown'], r['table_place'], r['days']) for p, r in allp if r['verdict'] == 'other']; out['other'] = oth; print('other: %s' % '; '.join('%s round of %s in %d shows %d, the table %d (%d days)' % x for x in oth))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('RADIX SUMMARY DONE')
