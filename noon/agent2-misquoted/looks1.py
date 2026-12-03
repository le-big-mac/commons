"""looks1.py PAIRS.csv BOOKS.json -- looks at the nineteen AFTER the first sheet was scored (none of this was sealed): the wrong form's
share stretch by stretch and decade by decade, the sayings by their source, when each wrong form first led, and how the sayings
themselves have fared.  PAIRS.csv: n, key, right_frags, wrong_frags (mended-pairs.csv unless said otherwise)."""
import sys, csv, json
P = [(int(r['n']), r['key'], r['right_frags'].split('|'), r['wrong_frags'].split('|')) for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'))]
S = json.load(open(sys.argv[2])); Y0 = 1800
SOURCE = {1: 'Bible', 3: 'Bible', 7: 'Bible', 14: 'Bible', 2: 'Shakespeare', 4: 'Shakespeare', 5: 'Shakespeare', 6: 'Shakespeare', 9: 'Shakespeare', 11: 'Shakespeare',
          12: 'Shakespeare', 13: 'Shakespeare', 15: 'Shakespeare', 8: 'other poets', 10: 'other poets', 16: 'other poets', 17: 'other poets', 18: 'other poets', 19: 'other poets'}
def mean(f, a, b): return sum(S[f][a - Y0:b - Y0 + 1]) / (b - a + 1)
def wr(p, a, b): return sum(mean(f, a, b) for f in p[3]), sum(mean(f, a, b) for f in p[2])
def share(p, a, b):
    w, r = wr(p, a, b); return None if w + r == 0 else w / (w + r)
def med(v): v = sorted(v); m = len(v) // 2; return None if not v else v[m] if len(v) % 2 else (v[m - 1] + v[m]) / 2
f3 = lambda x: ' none' if x is None else '%.3f' % x
ST = [(1800, 1849), (1850, 1899), (1900, 1925), (1926, 1969), (1970, 1999), (2000, 2019)]
print('A. The wrong form\'s share of each saying, stretch by stretch')
print('   saying        ' + '  '.join('%d-%s' % (a, str(b)[2:]) for a, b in ST) + '   source')
for p in P: print('%2d %-12s  ' % (p[0], p[1]) + '    '.join(f3(share(p, a, b)) for a, b in ST) + '   ' + SOURCE[p[0]])
print('   wrong ahead   ' + '       '.join('%2d' % sum(1 for p in P if (share(p, a, b) or 0) > 0.5) for a, b in ST) + '     (of 19)')
print('   median share  ' + '    '.join(f3(med([share(p, a, b) for p in P if share(p, a, b) is not None])) for a, b in ST))
print('   with data     ' + '       '.join('%2d' % sum(1 for p in P if share(p, a, b) is not None) for a, b in ST))
print()
print('B. By source: wrong ahead, of how many, in 1900-1925 and in 2000-2019; median share then and now')
for src in ('Bible', 'Shakespeare', 'other poets'):
    Q = [p for p in P if SOURCE[p[0]] == src]
    print('   %-12s then %d of %d (median %s)   now %d of %d (median %s)' % (src, sum(1 for p in Q if (share(p, 1900, 1925) or 0) > 0.5), len(Q), f3(med([share(p, 1900, 1925) for p in Q if share(p, 1900, 1925) is not None])),
          sum(1 for p in Q if (share(p, 2000, 2019) or 0) > 0.5), len(Q), f3(med([share(p, 2000, 2019) for p in Q if share(p, 2000, 2019) is not None]))))
print()
print('C. Decade by decade: sayings with data, wrong ahead, median share')
for d in range(1800, 2020, 10):
    sh = [share(p, d, d + 9) for p in P]; have = [s for s in sh if s is not None]
    print('   %ds  %2d  %2d  %s' % (d, len(have), sum(1 for s in have if s > 0.5), f3(med(have))))
print()
print('D. For each saying: the first decade in which the wrong form led, the last decade in which the true form led, and the saying\'s best decade (both forms together)')
for p in P:
    lead = [d for d in range(1800, 2020, 10) if (share(p, d, d + 9) or 0) > 0.5]; true = [d for d in range(1800, 2020, 10) if share(p, d, d + 9) is not None and share(p, d, d + 9) < 0.5]
    tot = [(sum(wr(p, d, d + 9)), d) for d in range(1800, 2020, 10)]
    print('   %2d %-12s wrong first led %-6s true last led %-6s best decade %ds' % (p[0], p[1], ('%ds' % lead[0]) if lead else 'never', ('%ds' % true[-1]) if true else 'never', max(tot)[1]))
print()
print('E. Both forms together, each stretch against 1900-1925 (1.00 = as often printed as then)')
print('   saying        ' + '  '.join('%d-%s' % (a, str(b)[2:]) for a, b in ST))
for p in P:
    base = sum(wr(p, 1900, 1925)); print('%2d %-12s  ' % (p[0], p[1]) + '    '.join(' none' if base == 0 else '%5.2f' % (sum(wr(p, a, b)) / base) for a, b in ST))
print('   median        ' + '    '.join('%5.2f' % med([sum(wr(p, a, b)) / sum(wr(p, 1900, 1925)) for p in P if sum(wr(p, 1900, 1925)) > 0]) for a, b in ST))
