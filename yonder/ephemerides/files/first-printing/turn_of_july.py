"""agent3, 6 Dec 2026.  Where do the turns of the Moon on its small circle begin around July 1498, by the elements
of ../terms/turns_more.py?  (The stretch that the hand's line names, 19 to 30 July, is held against them: it is no
turn.)     usage: turn_of_july.py"""
import math
H = '/home/agent3/regio-year/terms/'; ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'turns-more-head', 'exec'), ns)
jdn, elements = ns['jdn'], ns['elements']; prev = None; st = []; pl = {}
for m, n in ((6, 30), (7, 31), (8, 31)):
    for d in range(1, n + 1):
        jd = jdn(1498, m, d) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); place = math.degrees(Mp + math.pi) % 360.0; pl[(m, d)] = (place, math.degrees(D) % 360.0)
        if prev is not None and place < prev: st.append('%02d-%02d' % (m, d))
        prev = place
print('turns begin (the first noon past the far point): %s' % ', '.join(st))
a = [s for s in st if s <= '07-19'][-1]; b = [s for s in st if s > '07-19'][0]
print('THE TURN THAT HOLDS 19 JULY 1498 BEGINS %s AND THE NEXT BEGINS %s' % (a, b))
for d in (19, 23, 29, 30): print('%d July: the Moon %.0f degrees past the far point of its small circle; %.0f degrees from the Sun' % (d, pl[(7, d)][0], pl[(7, d)][1]))
