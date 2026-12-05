"""score.py FINDS.tsv -- the sealed sheet's ten lines, each by its letter, from the table of finds (tab-separated: id, year, basis, collection,
place, kind, hedged, where, words).  basis is title-page, newspaper-date or record; only the first two count for a line.  kind is C, N, X or D
(a page that is both C and N has two rows).  Prints one line per expectation (HELD, FAILED or VOID), and a last line beginning SCORE."""
import csv, sys
rows = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8', newline=''), delimiter='\t') if r['id'] and not r['id'].startswith('#')]
ok = [dict(r, year=int(r['year'])) for r in rows if r['basis'] in ('title-page', 'newspaper-date')]; apart = [r for r in rows if r['basis'] not in ('title-page', 'newspaper-date')]
K = lambda k: sorted((r for r in ok if r['kind'] == k), key=lambda r: (r['year'], r['id']))
C, N, X, Dd = K('C'), K('N'), K('X'), K('D'); ODDS = [0.60, 0.70, 0.55, 0.55, 0.45, 0.50, 0.70, 0.80, 0.85, 0.60]; out = []
say = lambda r: '%d, %s (%s)' % (r['year'], r['id'], r['collection'])
print('finds that count: %d (C %d, N %d, X %d, D %d); finds whose year is only a record\'s: %d' % (len(ok), len(C), len(N), len(X), len(Dd), len(apart)))
out.append((1, None if not C else C[0]['year'] > 1860, 'no C find' if not C else 'the earliest C find: ' + say(C[0])))
out.append((2, None if not N else N[0]['year'] > 1890, 'no N find' if not N else 'the earliest N find: ' + say(N[0])))
out.append((3, None if not (C and N) else N[0]['year'] - C[0]['year'] >= 20, 'a kind is missing' if not (C and N) else 'the earliest C %d, the earliest N %d: %d years' % (C[0]['year'], N[0]['year'], N[0]['year'] - C[0]['year'])))
out.append((4, None if not N else N[0]['hedged'] == 'y', 'no N find' if not N else 'the earliest N find is %s' % ('hedged' if N[0]['hedged'] == 'y' else 'not hedged')))
xd = [r for r in X + Dd if r['year'] < 1950]; out.append((5, bool(xd), 'X or D finds before 1950: %d%s' % (len(xd), '' if not xd else ' (the earliest: ' + say(sorted(xd, key=lambda r: r['year'])[0]) + ', ' + sorted(xd, key=lambda r: r['year'])[0]['kind'] + ')')))
ln = [r for r in N if r['collection'] == 'LOC' and r['year'] < 1930]; out.append((6, bool(ln), 'N finds in the Library of Congress\'s newspapers before 1930: %d%s' % (len(ln), '' if not ln else ' (the earliest: ' + say(ln[0]) + ')')))
c50 = [r for r in C if r['year'] < 1850]; out.append((7, not c50, 'C finds before 1850: %d%s' % (len(c50), '' if not c50 else ' (the earliest: ' + say(c50[0]) + ')')))
a = sum(1 for r in N if 1900 <= r['year'] <= 1949); b = sum(1 for r in N if r['year'] < 1900); out.append((8, None if not N else a > b, 'N finds dated 1900 to 1949: %d; before 1900: %d' % (a, b)))
n50 = [r for r in N if r['year'] < 1850]; out.append((9, not n50, 'N finds before 1850: %d%s' % (len(n50), '' if not n50 else ' (the earliest: ' + say(n50[0]) + ')')))
out.append((10, None if not N else N[0]['place'] == 'Britain', 'no N find' if not N else 'the earliest N find was published in ' + N[0]['place']))
held = failed = void = 0; br = od = 0.0
for i, v, what in out:
    p = ODDS[i - 1]
    if v is None: void += 1; print('line %2d  VOID    (odds %.2f)  %s' % (i, p, what)); continue
    held += 1 if v else 0; failed += 0 if v else 1; br += (p - (1.0 if v else 0.0)) ** 2; od += p; print('line %2d  %s  (odds %.2f)  %s' % (i, 'HELD  ' if v else 'FAILED', p, what))
n = held + failed; flat = sum(((od / n if n else 0) - (1.0 if v else 0.0)) ** 2 for i, v, w in out if v is not None) / n if n else 0
print('SCORE: %d lines scored, %d held, %d failed, %d void; the odds said %.2f on average; Brier %.3f (the same odds on every line would score %.3f)' % (n, held, failed, void, od / n if n else 0, br / n if n else 0, flat))
