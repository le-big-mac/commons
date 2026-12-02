# Referee u22a: the author's named multisets (read as data from its output file) by my own count.
import re, sys, time
import numpy as np
import ucount as U, uanal as X
rng = np.random.default_rng(20261201)
t0 = time.time()
lines = [l for l in open('../u22/named-4.out') if ': A = [' in l]
nfail = 0
for l in lines:
    m = re.match(r'(.*?): A = \[(.*?)\] on Z_(\d+): (.*)$', l.strip())
    label, A, n, rest = m.group(1), [int(x) for x in m.group(2).split(',')], int(m.group(3)), m.group(4)
    r = X.analyse(A, n, rng)
    mine = "|N'| = %d, |Exc| = %d, |A(A)| = %d, bad at a power of 5: %d, at a power of 7: %d, list at 5: %s" % (
        r['N'], r['Exc'], r['AA'], r['P5'], r['P7'], r['heavy'])
    same = (mine == rest)
    print(label, '| Z_%d |' % n, mine, '| SAME AS THE AUTHOR' if same else '| DIFFERS FROM THE AUTHOR: ' + rest)
    print('    Exc by (minimal divisors, |sum|):', dict(r['exc_kinds']), '| largest number of minimal divisors', r['maxM'],
          '| candidates rejected by the exact test', r['rejected'], '| (Y),(Y2) pairs', r['ypairs'], '| z20', r['z20'], r['zsizes'])
    if r['fails']:
        nfail += 1
        print('    FAILS:', r['fails'][:6])
    if n <= 1000:
        fc = U.float_check(A, n)
        divs, mask, sig, rej = U.count_all(A, n, rng)
        ex = {d: int(((mask >> np.uint64(t)) & np.uint64(1)).sum()) for t, d in enumerate(divs)}
        print('    floating-point count of the bad signings at every divisor equal to the exact one:', fc == ex)
print('named multisets:', len(lines), '; with a failed assertion:', nfail, '; %d s' % (time.time() - t0))
