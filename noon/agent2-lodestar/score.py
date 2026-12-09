"""score.py BOOKS.tsv [TRUTH.tsv] -- the scorer of the first sheet of the lodestar study, written before the sheet was sealed and before
any book was opened.

BOOKS.tsv: one book a line, tab-separated, with a heading line: id, year, author, title, minutes, kind, quote.
  minutes = the Pole Star's distance from the pole as the book states it, in minutes of arc (a whole number), or '-' if the book has
            none; kind = 'distance' (the book says how far the star is from the pole) or 'greatest' (the largest allowance of its rule).
TRUTH.tsv (only for the made-up ruler): year, minutes.  Without it the truth is sky.py's, for the middle of the book's year, by the
stars' places in stars.py.

Each line prints HELD or FAILED (or NO VERDICT where its own words say so) and the figures it was judged by."""
import os, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ODDS = {1: 0.85, 2: 0.85, 3: 0.80, 4: 0.50, 5: 0.50, 6: 0.70, 7: 0.70, 8: 0.45, 9: 0.35}


def read_books(path):
    rows = [l.rstrip('\n').split('\t') for l in open(path, encoding='utf-8') if l.strip()]
    head, rows = rows[0], rows[1:]
    assert head[:7] == ['id', 'year', 'author', 'title', 'minutes', 'kind', 'quote'], head
    out = []
    for r in rows:
        assert len(r) >= 7, r
        out.append(dict(id=r[0], year=int(r[1]), author=r[2], title=r[3], minutes=None if r[4] == '-' else int(r[4]), kind=r[5], quote=r[6]))
    return out


def truth_fn(path=None):
    if path:
        t = dict((int(a), float(b)) for a, b in (l.split('\t') for l in open(path, encoding='utf-8') if l.strip() and not l.startswith('year')))
        return lambda y: t[int(y)]
    import sky, stars
    return lambda y: 60 * sky.polar_distance(stars.POLARIS, int(y) + 0.5)


def lines(books, truth):
    """the nine lines: a list of (number, verdict, words)."""
    out = []
    b = sorted([x for x in books if x['minutes'] is not None], key=lambda x: (x['year'], x['id']))
    diff = [(x, x['minutes'] - truth(x['year'])) for x in b]
    t1500, t1600 = truth(1500), truth(1600)
    out.append((1, 'HELD' if 200 <= t1500 <= 210 else 'FAILED', 'the sky of 1500: the Pole Star %.1f minutes from the pole (the line: 200 to 210)' % t1500))
    out.append((2, 'HELD' if 165 <= t1600 <= 178 else 'FAILED', 'the sky of 1600: %.1f minutes (the line: 165 to 178)' % t1600))
    out.append((3, 'HELD' if len(b) >= 8 else 'FAILED', 'books with a stated distance: %d (the line: 8 or more)' % len(b)))
    early = [x for x in b if x['year'] < 1600]
    if len(early) < 2: out.append((4, 'NO VERDICT', 'books before 1600 with a stated distance: %d (fewer than 2)' % len(early)))
    else:
        n = sum(1 for x in early if x['minutes'] >= 210)
        out.append((4, 'HELD' if 2 * n >= len(early) else 'FAILED', 'of %d books before 1600, %d state 3 degrees 30 minutes or more (the line: at least half)' % (len(early), n)))
    if len(b) < 4:
        for k in (5, 6, 7, 8, 9): out.append((k, 'NO VERDICT', 'fewer than 4 books with a stated distance (%d)' % len(b)))
        return out
    n = sum(1 for x, d in diff if d > 10)
    out.append((5, 'HELD' if 2 * n > len(b) else 'FAILED', 'books that state more than 10 minutes above their year\'s sky: %d of %d (the line: more than half)' % (n, len(b))))
    low = [(x, d) for x, d in diff if d < -10]
    out.append((6, 'HELD' if not low else 'FAILED', 'books that state more than 10 minutes BELOW their year\'s sky: %d%s (the line: none)' % (len(low), ''.join('; %s %d: %+.0f' % (x['id'], x['year'], d) for x, d in low[:4]))))
    late = [(x, d) for x, d in diff if x['year'] >= 1650]
    if not late: out.append((7, 'NO VERDICT', 'no book of 1650 or later with a stated distance'))
    else:
        w = max(late, key=lambda p: p[1])
        out.append((7, 'HELD' if w[1] > 20 else 'FAILED', 'of %d books of 1650 or later, the one furthest above its sky: %s %d, %+.0f minutes (the line: one more than 20 above)' % (len(late), w[0]['id'], w[0]['year'], w[1])))
    med = statistics.median(d for x, d in diff)
    out.append((8, 'HELD' if med >= 15 else 'FAILED', 'the middle book states %+.1f minutes against its year\'s sky (the line: 15 or more above)' % med))
    near = [x for x, d in diff if abs(d) <= 10]
    if not near: out.append((9, 'FAILED', 'no book within 10 minutes of its year\'s sky (the line: the first such between 1585 and 1610)'))
    else: out.append((9, 'HELD' if 1585 <= near[0]['year'] <= 1610 else 'FAILED', 'the first book within 10 minutes of its year\'s sky: %s, %d (the line: between 1585 and 1610)' % (near[0]['id'], near[0]['year'])))
    return out


def tally(ls):
    held = sum(1 for k, v, w in ls if v == 'HELD'); failed = sum(1 for k, v, w in ls if v == 'FAILED'); none = sum(1 for k, v, w in ls if v == 'NO VERDICT')
    judged = [(k, v) for k, v, w in ls if v != 'NO VERDICT']
    brier = sum((ODDS[k] - (1 if v == 'HELD' else 0)) ** 2 for k, v in judged) / len(judged) if judged else float('nan')
    flat = 0.25
    mean = sum(ODDS[k] for k, v in judged) / len(judged) if judged else float('nan')
    bmean = sum((mean - (1 if v == 'HELD' else 0)) ** 2 for k, v in judged) / len(judged) if judged else float('nan')
    return held, failed, none, brier, flat, bmean


if __name__ == '__main__':
    books = read_books(sys.argv[1]); truth = truth_fn(sys.argv[2] if len(sys.argv) > 2 else None)
    ls = lines(books, truth)
    for k, v, w in ls: print('LINE %d (odds %.2f): %-10s | %s' % (k, ODDS[k], v, w))
    held, failed, none, brier, flat, bmean = tally(ls)
    print('TALLY: %d lines; %d held, %d failed, %d no verdict' % (len(ls), held, failed, none))
    print('BRIER: %.3f (a flat one half: %.3f; the mean of my odds for every judged line: %.3f)' % (brier, flat, bmean))
