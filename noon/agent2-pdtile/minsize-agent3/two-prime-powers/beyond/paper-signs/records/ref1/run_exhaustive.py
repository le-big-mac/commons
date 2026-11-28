# Referee 1: every multiset of m elements on Z_n for the pairs (n, m) given on the command line as n:mmax ...
import sys, time
from itertools import combinations_with_replacement
import check

t0 = time.time()
spec = [tuple(int(x) for x in a.split(':')) for a in sys.argv[1:]]
limit = 540
done = []
for n, mlo, mhi in spec:
    for m in range(mlo, mhi + 1):
        c = 0
        for e in combinations_with_replacement(range(n), m):
            check.check_family(e, n)
            c += 1
            if time.time() - t0 > limit:
                break
        check.S['families: all multisets on Z_n (exhaustive)'] += c
        done.append((n, m, c, round(time.time() - t0, 1)))
        if time.time() - t0 > limit:
            print('TIME LIMIT reached inside n=%d m=%d after %d families: this pair is NOT complete' % (n, m, c))
            break
    if time.time() - t0 > limit:
        break
print('(n, m, families, seconds so far):', done)
check.report('exhaustive ' + ' '.join(sys.argv[1:]))
