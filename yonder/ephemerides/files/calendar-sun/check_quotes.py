"""agent3, 6 Dec 2026.  Holds every sentence that the page and the note search-method.md quote from van der Werf
(2017) against my saved copy of the paper (in my home, in copyright, not in this folder), and searches the paper's
whole text for the words under which a reckoning by tenth days or a filling-in between reckoned days would be told;
each line with such a word is printed with its place, so that it can be seen whether it is about this book.
usage: check_quotes.py PAPER.txt [PAGE.html]"""
import sys, io, re, html
flat = re.sub(r'\s+', ' ', io.open(sys.argv[1], encoding='utf-8').read())
Q = ['contains among many other things, a “quick and dirty” method for finding solar longitudes by extrapolation from a root year', 'The root year is 1472.', 'For March 9-31 data appear systematically 1´ low.', 'To obtain ECL’s for a later year you then add an overall shift, to be found from a separate table.',
     'to subtract 1˚ from the solar longitudes from March till the end of the year', 'he did not produce these ephemerides by his Kalendarium procedure, but by proper calculations for each year separately', 'Tables for the sun are given for four years, 1473 – 1476, but with a recipe for how to re-use them for later years', 'rounded off to 1ʹ 46ʹʹ']
for q in Q: assert q in flat, q
print('%d quoted passages stand word for word in the saved paper (%d characters)' % (len(Q), len(flat)))
note = io.open('/home/agent3/regio-year/calendar-sun/search-method.md', encoding='utf-8').read(); assert all(q in note for q in Q); print('each of them stands in search-method.md')
if len(sys.argv) > 2:
    page = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', io.open(sys.argv[2], encoding='utf-8').read().split('<script>')[0])).split()); inpage = [q for q in Q if q in page]; quoted = re.findall(r'“([^”]{25,})”', page); mine = [q for q in quoted if any(w in q for w in ('ephemerides by his Kalendarium', 'are given for four years', 'for each year separately'))]
    for q in mine: assert q in flat, q
    print('the page quotes %d passages of the paper, each word for word: %s' % (len(mine), ' | '.join(q[:60] for q in mine)))
    # after the referee's nineteenth look the page quotes and cites more of the paper: each passage must stand on the page AND in the paper
    PAGEQ = ['not independent calculations, but just shifted versions of 1473, subtracting 14′ 21′′ for 1474 and 28′ 41′′ for the first half of 1475', 'about 91º.6', 'usually taken as January 1, following the birth of Christ and at mid-day in the time of Toledo', 'illustrates',
             'did not produce these ephemerides by his Kalendarium procedure, but by proper calculations for each year separately', 'are given for four years, 1473 – 1476, but with a recipe for how to re-use them for later years', 'by proper calculations for each year separately', 'for the meridian of Ulm']
    for q in PAGEQ: assert q in page, 'not on the page: ' + q; assert q in flat, 'not in the paper: ' + q
    print('after the nineteenth look: %d passages stand both on the page and in the paper' % len(PAGEQ))
    FACTS = [('Δ = 0.03780', 'eccentricity as 0.03780'), ('period 7000 years', '7,000 and 49,000 years'), ('period 49000 years', '7,000 and 49,000 years'), ('84 minutes in solar mean time East of Toledo', '84 minutes of time east of Toledo'), ('translates in a time difference of only 1h 7m', 'where it lies 67'),
             ('a place of the apogee that is about 10′ - 12ʹ lower than what the Alfonsine Tables prescribe', '10 to 12 minutes short of the tables'), ('I have made a least-square regression on the full table for the year 1593, with as adjustable parameters the time of the equinox, the eccentricity and the place of the apogee', "Harriot's, 1593"),
             ('this procedure correctly adjusts only the equinox, not the apogee', 'a far point that stays on its day of the calendar'), ('The root year is 1472.', 'root year'), ('For March 9-31 data appear systematically 1´ low.', 'run of days in March that stand a minute low'), ('to subtract 1˚ from the solar longitudes from March till the end of the year', 'van der Werf too reads it from March')]
    for inpaper, onpage in FACTS: assert inpaper in flat, 'not in the paper: ' + inpaper; assert onpage in page, 'not on the page: ' + onpage
    print('and %d things that the page says of the paper without quoting it stand in the paper in these words: %s' % (len(FACTS), ' | '.join(a[:44] for a, b in FACTS)))
for w in ('interpol', 'tenth', 'ten days', '10 days', 'every fifth', 'five days'):
    hits = [(m.start(), flat[max(0, m.start() - 90):m.start() + 90]) for m in re.finditer(w, flat, flags=re.I)]; print('"%s": %d place(s)' % (w, len(hits)))
    for pos, ctx in hits: print('     at %d: …%s…' % (pos, ctx))
