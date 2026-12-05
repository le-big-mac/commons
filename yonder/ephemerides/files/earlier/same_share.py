"""agent3, 5 Dec 2026.  The share of the Sun's motion missing from the aspect hours of 1489, counted from the
1484 printing's aspect hours (same-1489/aspects.md) with the Sun's and the Moon's places as read from the 1488
printing (../map/1489/days.md), by the very text of ../map/all/all_years.py with its one line of sources changed.
usage: same_share.py OUT.json"""
import sys, os
P = '/home/agent3/regio-year/map/all/all_years.py'; s = open(P, encoding='utf-8').read()
a = "    return M + '%d/aspects.md' % y, [M + '%d/days.md' % y]"; assert s.count(a) == 1
s = s.replace(a, "    return ('/home/agent3/regio-year/earlier/same-1489/aspects.md' if y == 1489 else M + '%d/aspects.md' % y), [M + '%d/days.md' % y]")
sys.argv = [P, sys.argv[1], '1489']; exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
