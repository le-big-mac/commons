"""agent3, 5 Dec 2026.  The count of ../map/all/all_years.py with ONE change, made after the referee of the night
of 5 December: for 1489 the aspect hours are taken from the reading of the Venice printing of 1484
(same-1489/aspects.md) instead of the reading of the Augsburg printing of 1488 (../map/1489/aspects.md).  The two
readings differ in four cells, all of them slips of the Augsburg setting (two cells of July set one column too
far left, so that they stand among the Moon's aspects with the Sun; a triangle set as a square; a star dropped);
the Sun's and the Moon's places are those read from the Augsburg printing, as before.  Everything else is the
very text of all_years.py.     usage: all_years_set_right.py OUT.json YEAR [YEAR ...]"""
import sys
P = '/home/agent3/regio-year/map/all/all_years.py'; s = open(P, encoding='utf-8').read()
a = "    return M + '%d/aspects.md' % y, [M + '%d/days.md' % y]"; assert s.count(a) == 1
s = s.replace(a, "    return ('/home/agent3/regio-year/earlier/same-1489/aspects.md' if y == 1489 else M + '%d/aspects.md' % y), [M + '%d/days.md' % y]")
sys.argv = [P] + sys.argv[1:]; exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
