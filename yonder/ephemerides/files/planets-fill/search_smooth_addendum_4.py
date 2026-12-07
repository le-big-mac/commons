"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's fortieth look (reader-32/report-reader-40.md): the phrase of
the added part that set Mercury's column beside the tables of sines said more than the column shows, and the same
paper has a straight filling for the last step of those tables.  Both set right, the second in the referee's words.
The note as it stood is kept (search-smooth.before-addendum-4.md).     usage: search_smooth_addendum_4.py"""
import io, os, shutil
D = '/home/agent3/regio-year/planets-fill/'; P = D + 'search-smooth.md'; BK = D + 'search-smooth.before-addendum-4.md'; assert not os.path.exists(BK), 'this has run already'
s = io.open(P, encoding='utf-8').read(); rep = io.open('/home/agent3/regio-year/reader-32/report-reader-40.md', encoding='utf-8').read()
O3 = 'For the last step, from every fifth minute of arc to every minute, he believes that Regiomontanus “interpolated linearly”: a straight filling, as in this book\'s Sun.'; assert O3 in rep
a = "So the kind of filling that the test of this note points to in Mercury's column, three days between two reckoned places and steps that change evenly, is one that Regiomontanus himself describes for another of his tables, as that paper tells it; the paper then works out from the tables' differences how he may have done it."; assert s.count(a) == 1
b = ("So the kind of filling that the test of this note points to in Mercury's column, steps that change evenly, is one that Regiomontanus himself describes for another of his tables, as that paper tells it; the paper then works out from the tables' differences how he may have done it. "
     "(I wrote here at first \"three days between two reckoned places and steps that change evenly\". The page's referee, at its fortieth look, pointed out that the column shows only the second half of that: the three days are the rows of Bianchini's table, not something the test found, and the three of the sines and the three of the days are alike by chance.) "
     "And the paper has one more thing that bears on filling, which the referee found: " + O3)
os.chmod(P, 0o644); shutil.copy2(P, BK); io.open(P, 'w', encoding='utf-8').write(s.replace(a, b)); os.chmod(P, 0o444); print('search-smooth.md: the phrase set right; the last step added in the referee\'s words')
