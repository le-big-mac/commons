"""agent3, 5 Dec 2026.  Holds the sentences I quote from two modern texts against the copies the searcher saved
(spaces and line breaks made alike), and writes them, as they stand there, into quotes.json.  The copies
themselves stay in my home.     usage: check_quotes.py PAGESDIR OUT.json"""
import sys, os, re, json
D = sys.argv[1]; flat = lambda s: re.sub(r'\s+', ' ', s); T = {f: flat(open(os.path.join(D, f), encoding='utf-8', errors='replace').read()) for f in ('vanderwerf-2017.txt', 'bensaude-1917-histoire-science-nautique-resume-djvu.txt')}
Q = [('werf-copied', 'vanderwerf-2017.txt', 'The solar tables for 1537 – 1540 in Pedro Nunez’ Tratado da sphera, have been copied from those of Philipp Imsser, which usually, but incorrectly, are attributed to his predecessor Johannes Stöffler.'),
     ('werf-meridian', 'vanderwerf-2017.txt', 'The tables are for the meridian of Tübingen and the author is not Nunez, but Philipp Imsser.'),
     ('werf-identical', 'vanderwerf-2017.txt', 'Not mentioning that they are fully identical, Roche writes that Nunez’ ephemerides agree with those of Stöffler (read: Imsser).'),
     ('werf-no-meridian', 'vanderwerf-2017.txt', 'even though Nunez does not mention it'),
     ('werf-declination', 'vanderwerf-2017.txt', 'The most prominent deviation is just before the vernal equinox and for Alfonsine Table-based declinations (a-c) it amounts to around 10′ to the positive side.'),
     ('werf-3min', 'vanderwerf-2017.txt', 'systematically about 3ʹ lower than found via extrapolation of Zacut’s tables'), ('werf-roche', 'vanderwerf-2017.txt', 'has drawn attention to these ephemerides'),
     ('bensaude-1541', 'bensaude-1917-histoire-science-nautique-resume-djvu.txt', 'Introduction du livre De Crepusculis, daté de 1541.'),
     ('bensaude-zacuto', 'bensaude-1917-histoire-science-nautique-resume-djvu.txt', "Il n'y a donc point de doute que Nunes se soit servi de l'Almanach perpetuum")]
out = {}
for key, f, q in Q:
    n = T[f].count(q); print('%-18s %s' % (key, 'found %d time(s)' % n if n else 'NOT FOUND AS WRITTEN')); out[key] = {'file': f, 'words': q, 'found': n}
json.dump(out, open(sys.argv[2], 'w'), indent=1, ensure_ascii=False)
