"""feasts.py -- the days a fair might be tied to, fixed BEFORE any count across 1800 (part of the sealed sheet).

NEW: a feast's day by the calendar (new style).  OLD: the same feast eleven days later, where a fair that kept its natural day stood
from 1752 to 1799.  GREAT: the eight old days that country people reckoned by and that almanacs named ("Old Michaelmas Day"): the four
English quarter days and the four between them.  LESSER: every other old day of the list."""
FEASTS = [  # (month, day, name)
    (12, 25, 'Christmas'), (1, 6, 'Twelfth Day'), (2, 2, 'Candlemas'), (2, 24, 'St Matthias'), (3, 1, 'St David'), (3, 25, 'Lady Day'),
    (4, 23, 'St George'), (4, 25, 'St Mark'), (5, 1, 'May Day'), (5, 3, 'Holy Cross'), (6, 11, 'St Barnabas'), (6, 24, 'Midsummer'),
    (6, 29, 'St Peter'), (7, 15, 'St Swithin'), (7, 20, 'St Margaret'), (7, 22, 'St Mary Magdalen'), (7, 25, 'St James'), (8, 1, 'Lammas'),
    (8, 10, 'St Lawrence'), (8, 15, 'Assumption'), (8, 24, 'St Bartholomew'), (9, 8, 'Nativity of Mary'), (9, 14, 'Holy Rood'),
    (9, 21, 'St Matthew'), (9, 29, 'Michaelmas'), (10, 6, 'St Faith'), (10, 18, 'St Luke'), (10, 28, 'SS Simon and Jude'), (11, 1, 'All Saints'),
    (11, 2, 'All Souls'), (11, 6, 'St Leonard'), (11, 11, 'Martinmas'), (11, 20, 'St Edmund'), (11, 23, 'St Clement'), (11, 25, 'St Catherine'),
    (11, 30, 'St Andrew'), (12, 6, 'St Nicholas'), (12, 8, 'Conception'), (12, 21, 'St Thomas')]
GREAT_NAMES = ['Christmas', 'Candlemas', 'Lady Day', 'May Day', 'Midsummer', 'Lammas', 'Michaelmas', 'Martinmas']
DIM = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
def plus(m, d, k):
    # (as sealed this went forward only; the page's picture needs two days BEFORE a feast too, and "0 February" came out.
    #  Mended 3 December 2026, 08:59 UTC: for k of nought and more it does what it did; the sealed copy is in sealed-1/.)
    d += k
    while d > DIM[m]: d -= DIM[m]; m = m % 12 + 1
    while d < 1: m = (m - 2) % 12 + 1; d += DIM[m]
    return m, d
NEW = {(m, d): n for m, d, n in FEASTS}
OLD = {plus(m, d, 11): n for m, d, n in FEASTS}
GREAT = {k: n for k, n in OLD.items() if n in GREAT_NAMES}
LESSER = {k: n for k, n in OLD.items() if n not in GREAT_NAMES}
BOTH = set(OLD) & set(NEW)                      # a day that is one feast's own day and another's old day: in no group
assert len(GREAT) == 8 and len(OLD) == len(FEASTS) and BOTH == {(12, 6)} and not (BOTH & set(GREAT)), (len(GREAT), len(OLD), BOTH)
def group(m, d):
    """'great' (one of the eight great old days), 'lesser' (another old day), 'new' (a feast's own day), 'both' (6 December:
    St Nicholas's day and St Catherine's old day), 'none'"""
    if (m, d) in BOTH: return 'both'
    return 'great' if (m, d) in GREAT else 'lesser' if (m, d) in LESSER else 'new' if (m, d) in NEW else 'none'
if __name__ == '__main__':
    print('great old days:', sorted((k, n) for k, n in GREAT.items())); print('lesser old days:', len(LESSER)); print('new-style days:', len(NEW))
