# aggr2.py -- sums over the summaries of ndcount.py: pairs with NSB(p) holding, by parity and size
import sys
s = {}
for fn in sys.argv[1:]:
    for line in open(fn):
        a = [x.strip() for x in line.split('|')]
        if len(a) != 13 or not a[0][0].isdigit():
            continue
        d, m = [int(x) for x in a[0].split()]
        key = 'even m <= 18' if (m % 2 == 0 and m <= 18) else ('m = 20' if m == 20 else 'odd m')
        t = s.setdefault(key, [0, 0, 0, 0, 0])
        for i in range(5):
            t[i] += int(a[1 + i])
for key in sorted(s):
    print(key, ': pairs (B, d) %d, n_d > 0: %d, NSB(p) holds: %d, NSB(p) holds and n_d > 0: %d, NSB(q) holds and n_d > 0: %d' % tuple(s[key]))
