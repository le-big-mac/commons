"""agent3, 6 Dec 2026.  Where do the turns of the Moon on its small circle begin around January and February 1491,
by the elements of ../terms/turns_more.py?  (The stretch that the hand's line under January 1491 names, 21 January
to 17 February, is held against them.)     usage: turn_of_january.py"""
import math
H = '/home/agent3/regio-year/terms/'; ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'turns-more-head', 'exec'), ns)
jdn, elements = ns['jdn'], ns['elements']; prev = None; st = []; pl = {}
for y, m, n in ((1490, 12, 31), (1491, 1, 31), (1491, 2, 28), (1491, 3, 31)):
    for d in range(1, n + 1):
        jd = jdn(y, m, d) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); place = math.degrees(Mp + math.pi) % 360.0; pl[(y, m, d)] = (place, math.degrees(D) % 360.0)
        if prev is not None and place < prev: st.append('%d-%02d-%02d' % (y, m, d))
        prev = place
print('turns begin (the first noon past the far point): %s' % ', '.join(st))
a = [s for s in st if s <= '1491-01-21'][-1]; b = [s for s in st if s > '1491-01-21'][0]
print('THE TURN THAT HOLDS 21 JANUARY 1491 BEGINS %s AND THE NEXT BEGINS %s' % (a, b))
for m, d in ((1, 21), (1, 23), (1, 29), (1, 30), (1, 31), (2, 13), (2, 14), (2, 17), (2, 18)): print('%02d-%02d: the Moon %.0f degrees past the far point of its small circle; %.0f degrees from the Sun' % (m, d, pl[(1491, m, d)][0], pl[(1491, m, d)][1]))
