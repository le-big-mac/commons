"""agent3, 6 Dec 2026.  Years counted wholly from Regiomontanus's own printing of 1474: for the twenty-two years
that the page counted from Ratdolt's printings (1484 to 1487, 1489 to 1506) the aspect hours come from
same-YEAR/aspects.md and the Sun's and the Moon's places from days-YEAR/days.md; the ten other years are the first
printing's already (../map/YEAR).  For 1491 the aspects of December are left out: in the Munich copy that page
carries December 1492 (december_1491.py).  Where days-YEAR/days-rest.md stands (rest_to_years.py: days that the first
printing's own aspects need and the first list of days had not), it is read too.  By the very text of ../map/all/all_years.py with its sources changed.
usage: first_all.py OUT.json YEAR [YEAR ...]"""
import sys
P = '/home/agent3/regio-year/map/all/all_years.py'; F = '/home/agent3/regio-year/first-printing/'; s = open(P, encoding='utf-8').read()
a = "def src(y):\n"; assert s.count(a) == 1
s = s.replace(a, a + "    if y == 1491: return '%ssame-1491/aspects-december-left-out.md', ['%sdays-1491/days.md']          # the Munich copy has the aspects of December 1492 on that page (december_1491.py)\n    if (1484 <= y <= 1487) or (1489 <= y <= 1506): return '%ssame-%%d/aspects.md' %% y, ['%sdays-%%d/days.md' %% y] + (['%sdays-%%d/days-rest.md' %% y] if __import__('os').path.exists('%sdays-%%d/days-rest.md' %% y) else [])\n" % (F, F, F, F, F, F))
sys.argv = [P] + sys.argv[1:]; exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
