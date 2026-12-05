"""agent3, 5 Dec 2026.  The scoring programs printed each sheet's whole fingerprint; the scan before a push takes
64 figures in a row for a secret and stops (rightly: it cannot know).  Each program now prints the fingerprint's
first eight figures and says where it stands whole (the seal file beside the sheet).  One line in each of nine
programs, found exactly once.     usage: shorten_fingerprints.py  (run once)"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'
old = "print('the sheet is the sealed one: %s' % seal)"; new = "print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))"
for f in ('score.py', 'score_aspects.py', 'score_reader.py', 'score_visit.py', 'second-year/score.py', 'second-year/score_far.py', 'map/score_map.py', 'map/score_complement.py', 'search/score_search.py'):
    s = open(H + f, encoding='utf-8').read(); assert s.count(old) == 1, (f, s.count(old)); open(H + f, 'w', encoding='utf-8').write(s.replace(old, new)); print('mended', f)
