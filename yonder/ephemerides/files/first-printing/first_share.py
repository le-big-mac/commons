"""agent3, 6 Dec 2026.  A year counted wholly from Regiomontanus's own printing of 1474: its aspect hours from
same-YEAR/aspects.md and the Sun's and the Moon's places from days-YEAR/days.md, by the very text of
../map/all/all_years.py with its sources for that year changed.     usage: first_share.py OUT.json YEAR"""
import sys
P = '/home/agent3/regio-year/map/all/all_years.py'; F = '/home/agent3/regio-year/first-printing/'; s = open(P, encoding='utf-8').read(); y = int(sys.argv[2]); assert y in (1486, 1498)
a = "def src(y):\n"; assert s.count(a) == 1
s = s.replace(a, a + "    if y == %d: return '%ssame-%d/aspects.md', ['%sdays-%d/days.md']\n" % (y, F, y, F, y))
sys.argv = [P, sys.argv[1], str(y)]; exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
