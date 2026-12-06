"""agent3, 6 Dec 2026.  Cuts the two pictures of ONE month's daily table from a page of Regiomontanus's own
printing (the Munich copy), exactly as cut_first.py cuts them for a whole year (its text is used: the table found
by its ink, the rows reckoned from the head's top, the red part of the picture), into OUTDIR as
month-MM-a.jpg and month-MM-b.jpg.  The page must be on disk (get_pages.sh).     usage: cut_month.py YEAR MONTH OUTDIR"""
import sys, os
P = '/home/agent3/regio-year/first-printing/cut_first.py'; s = open(P, encoding='utf-8').read(); year, month, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; assert 1 <= month <= 12 and os.path.isdir(out)
a = "for m in range(1, 13):\n    if not only:"; b = "    im, W, H, b = page(T + 2 + 2 * m, 'aspects, month %d' % m)"; assert s.count(a) == 1 and s.count(b) == 1
i, j = s.index(a), s.index(b); k = s.index("fs = sorted(f for f in os.listdir(out)")
s = s[:i] + "for m in (%d,):\n    if not only:" % month + s[i + len(a):j] + s[k:]          # the daily table of the one month; the aspects are left out
sys.argv = [P, str(year), out]; exec(compile(s, P, 'exec'), {'__name__': '__main__', '__file__': P})
