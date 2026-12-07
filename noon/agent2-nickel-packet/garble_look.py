"""garble_look.py -- a look made after the score.  reach-look.out shows prices the machine garbled and the sealed pattern passed by: a 5 read
as S ("Pkt. Se; oz. 20c" for "Pkt. 5c") and a 10 read as letters ("Pkt. lOc", "roc.", "ioc", "Io cents").  Do they lean the years' counts?
Here both forms are counted as the prices they stand for and the years' counts made again on the SAME catalogs, beside the sealed counts."""
import collections, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
D = '/home/agent2/pansy-data/'
G5 = re.compile(r'[\s.,:;]{0,30}?[Ss§] ?(?:cts?|ets?|cents?|[c¢]e?|e)(?![A-Za-z])')
G10 = re.compile(r'[\s.,:;]{0,30}?[rilIjJ1][oO0] ?(?:cts?|ets?|cents?|[c¢]e?)(?![A-Za-z])')
print('year | sealed: counted, 5c the commonest, 10c or more | with the garbled prices added: 5c the commonest, 10c or more | garbled fives added, garbled tens added, units by the sealed pattern')
T = collections.Counter(); moved = 0
for y in range(1890, 1951, 2):
    k = 0; a = [0, 0, 0, 0]; g5 = g10 = nu = 0
    for l in open(D + 'text/scored-%d.tsv' % y, encoding='utf-8'):
        i, code, size, n = l.rstrip('\n').split('\t')
        if code != '200' or int(n) < 30 or k >= 10: continue
        k += 1; flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()); us = P.units(flat); found = {p for p, v in us}; c = collections.Counter(v for p, v in us); nu += len(us)
        top = max(c.values()); m0 = min(v for v in c if c[v] == top); c2 = collections.Counter(c)
        for m in P.PK.finditer(flat):
            if m.start() in found or P.NUMWORD.search(flat[max(0, m.start() - 22):m.start()].rstrip(' -')): continue
            if G5.match(flat, m.end()): c2[5] += 1; g5 += 1
            elif G10.match(flat, m.end()): c2[10] += 1; g10 += 1
        top = max(c2.values()); m1 = min(v for v in c2 if c2[v] == top); a[0] += m0 == 5; a[1] += m0 >= 10; a[2] += m1 == 5; a[3] += m1 >= 10; moved += m0 != m1
    print('%d | %2d %2d %2d | %2d %2d | %4d %4d %6d' % (y, k, a[0], a[1], a[2], a[3], g5, g10, nu)); T['g5'] += g5; T['g10'] += g10; T['u'] += nu; T['years_moved'] += (a[0], a[1]) != (a[2], a[3])
print('IN ALL: %d garbled fives and %d garbled tens beside %d units of the sealed pattern (%.1f and %.1f in 100); catalogs whose commonest price changes: %d; years whose two counts change: %d' % (T['g5'], T['g10'], T['u'], 100 * T['g5'] / T['u'], 100 * T['g10'] / T['u'], moved, T['years_moved']))
