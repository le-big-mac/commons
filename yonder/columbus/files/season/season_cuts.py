"""agent3, 5 Dec 2026.  After the reader of the draft: whose is the season in the forecasts?  On the twelve eclipses,
with the Moon carried to the sundial's noon by the book's two rules (places-book.json) and as the sheet fixed it
(places.json): the minutes that the Sun's error makes, that the Moon's makes, and by which the printed hour is out,
averaged over the two halves of the year, cut as the first page cut it (September to March against April to August)
and as my sheet cut it (November to February against May to September); and how the printed hour's error goes with
what the Sun alone makes and with what the two make.  Not sealed.     usage: season_cuts.py PLACES-BOOK.json PLACES.json OUT.json"""
import sys, json, math, statistics as st
def corr(a, b): ma, mb = st.mean(a), st.mean(b); return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
out = {}
for name, path in (('book_rules', sys.argv[1]), ('as_sealed', sys.argv[2])):
    rows = json.load(open(path))['rows']; o = {}
    for cut, A, B in (('first_page', (9, 10, 11, 12, 1, 2, 3), (4, 5, 6, 7, 8)), ('my_sheet', (11, 12, 1, 2), (5, 6, 7, 8, 9))):
        a = [r for r in rows if r['month'] in A]; b = [r for r in rows if r['month'] in B]
        o[cut] = {'n': [len(a), len(b)], 'sun': st.mean(r['sun_minutes'] for r in a) - st.mean(r['sun_minutes'] for r in b), 'moon': st.mean(r['moon_minutes'] for r in a) - st.mean(r['moon_minutes'] for r in b), 'print': st.mean(r['printed_err_middle_sundial'] for r in a) - st.mean(r['printed_err_middle_sundial'] for r in b)}
    o['print_with_sun_alone'] = corr([r['printed_err_middle_sundial'] for r in rows], [r['sun_minutes'] for r in rows]); o['print_with_the_two'] = corr([r['printed_err_middle_sundial'] for r in rows], [r['time_from_errors'] for r in rows])
    o['autumn'] = [[r['key'], round(r['sun_err'], 1), round(r['moon_err'], 1), round(r['printed_err_middle_sundial'], 1)] for r in rows if r['month'] in (9, 10, 11)]; o['first_half'] = [[r['key'], round(r['moon_err'], 1)] for r in rows if r['month'] in (1, 2, 3, 4, 5, 6)]
    o['moon_takes_back'] = sum(1 for r in rows if r['moon_minutes'] < 0); out[name] = o
json.dump(out, open(sys.argv[3], 'w'), indent=1)
for name in out:
    o = out[name]; print(name)
    for cut in ('first_page', 'my_sheet'): c = o[cut]; print('   cut %-10s (%d and %d eclipses): between the halves the Sun makes %+.1f minutes, the Moon %+.1f, the printed hour is %+.1f apart' % (cut, c['n'][0], c['n'][1], c['sun'], c['moon'], c['print']))
    print('   the printed hour\'s error goes with what the Sun alone makes at %+.2f, with what the two make at %+.2f; the Moon takes time back in %d of 12' % (o['print_with_sun_alone'], o['print_with_the_two'], o['moon_takes_back']))
    print('   autumn (day, Sun, Moon in minutes of arc, print in minutes):', o['autumn']); print('   first half of the year, the Moon:', o['first_half'])
