"""numword_look.py -- a look made after the score.  The sealed pattern passes by a "pkt" that stands after a number ("3 pkts. for 25c",
"six 10c packets").  Its test for "after a number" also takes a PRICE with a full stop that ends the entry before ("oz. 30c. Pkt. 5c"):
there the packet's price is passed by wrongly.  How many such places are there, and do they lean the years' counts?  Counted here: the
places the test set aside, by what stands before the word; and the years' counts made again with the prices after a price-and-full-stop
taken in (the SAME catalogs, beside the sealed counts)."""
import collections, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
D = '/home/agent2/pansy-data/'
AFTERPRICE = re.compile(r'\d ?(?:cts?|cents?|[c¢])\.$', re.I)          # "30c." or "25 cts." at the very end of what stands before the word
print('year | sealed: counted, 5c the commonest, 10c or more | with those prices taken in: 5c the commonest, 10c or more | places set aside as "after a number" | of them after a price and a full stop | of those with a price after the word')
T = collections.Counter(); moved = 0
for y in range(1890, 1951, 2):
    k = 0; a = [0, 0, 0, 0]; t = collections.Counter()
    for l in open(D + 'text/scored-%d.tsv' % y, encoding='utf-8'):
        i, code, size, n = l.rstrip('\n').split('\t')
        if code != '200' or int(n) < 30 or k >= 10: continue
        k += 1; flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()); us = P.units(flat); c = collections.Counter(v for p, v in us); c2 = collections.Counter(c); t['u'] += len(us)
        for m in P.PK.finditer(flat):
            b = flat[max(0, m.start() - 22):m.start()].rstrip(' -')
            if not P.NUMWORD.search(b): continue
            t['aside'] += 1
            if not AFTERPRICE.search(b): continue
            t['afterprice'] += 1; p = P.PRICE.match(flat, m.end())
            if not p or not re.search(r'\d', p.group(1)): continue
            s = p.group(1).replace('I', '1').replace('l', '1').replace('O', '0')
            if s.isdigit() and 1 <= int(s) <= 100 and not (len(s) > 1 and s[0] == '0'): c2[int(s)] += 1; t['priced'] += 1
        top = max(c.values()); m0 = min(v for v in c if c[v] == top); top = max(c2.values()); m1 = min(v for v in c2 if c2[v] == top); a[0] += m0 == 5; a[1] += m0 >= 10; a[2] += m1 == 5; a[3] += m1 >= 10; moved += m0 != m1
    print('%d | %2d %2d %2d | %2d %2d | %5d | %5d | %5d' % (y, k, a[0], a[1], a[2], a[3], t['aside'], t['afterprice'], t['priced'])); T.update(t); T['years_moved'] += (a[0], a[1]) != (a[2], a[3])
print('IN ALL: %d places set aside as "after a number"; %d of them stand after a price and a full stop; %d of those have a price after the word (%.1f in 100 beside the %d units of the sealed pattern); catalogs whose commonest price changes: %d; years whose two counts change: %d' % (T['aside'], T['afterprice'], T['priced'], 100 * T['priced'] / T['u'], T['u'], moved, T['years_moved']))
