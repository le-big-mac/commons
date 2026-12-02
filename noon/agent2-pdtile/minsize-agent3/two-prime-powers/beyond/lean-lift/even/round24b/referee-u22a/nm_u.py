# Referee u22a: the named multisets (data from the author's output file) with small changes of my own: one or two elements
# get another residue modulo one prime power of the modulus, or two elements are replaced by a copy of a third, twice.
# Every multiset is counted exactly (ucount.py) and held against the clauses (uanal.py).
# usage: nm_u.py SEED SECONDS
import re, sys, time, random
from collections import Counter
import numpy as np
import ucount as U, uanal as X

seed, secs = int(sys.argv[1]), float(sys.argv[2])
R = random.Random(seed)
rng = np.random.default_rng(seed)
named = []
for l in open('../u22/named-4.out'):
    m = re.match(r'(.*?): A = \[(.*?)\] on Z_(\d+): ', l)
    if m:
        named.append((m.group(1), [int(x) for x in m.group(2).split(',')], int(m.group(3))))


def change(A, n):
    A = list(A)
    u = R.random()
    k = 1 if u < 0.55 else 2
    if u > 0.9:
        # two elements replaced by copies of a third
        i, j, t = R.sample(range(22), 3)
        A[i] = A[t]
        A[j] = A[t]
        return A
    for _ in range(k):
        i = R.randrange(22)
        p = R.choice(U.primes_of(n))
        q = p ** U.vp(n, p)
        m = n // q
        r = R.randrange(q)
        # the element with residue r modulo q and the old residues modulo the other prime powers
        x = A[i]
        x = (x + (r - x % q) * m * pow(m, -1, q)) % n
        A[i] = x
    return A


t0 = time.time()
tot = Counter()
pairk = Counter()
examples = {}
fails = 0
maxM = 0
maxExc = 0
ypairs = 0
while time.time() - t0 < secs:
    label, A0, n = R.choice(named)
    A = change(A0, n)
    r = X.analyse(A, n, rng)
    tot['multisets'] += 1
    tot["with N' not empty"] += r['N'] > 0
    tot['with Exc not empty'] += r['Exc'] > 0
    tot['heavy'] += r['heavy'] is not None
    if r['heavy'] in X.HEAVY6:
        tot['one of the six lists'] += 1
        tot['six lists, Exc not empty'] += r['Exc'] > 0
        if r['heavy'] != (6, 4, 4, 4, 4):
            tot['five lists with a class of two'] += 1
            tot['five lists, Exc = 2'] += r['Exc'] == 2
            tot['five lists, structures of 17 and 7 present but not placed (Exc must be empty)'] += (X.struct17(A, n) is not None and not r.get('placed17'))
    tot['z20 = 8'] += r['z20'] == 8
    ypairs += r['ypairs']
    maxM = max(maxM, r['maxM'])
    maxExc = max(maxExc, r['Exc'])
    for k, v in r['pairkinds'].items():
        pairk[k] += v
        if k not in examples:
            examples[k] = (n, r['examples'][k], A)
    if r['fails']:
        fails += 1
        print('FAIL', A, n, r['fails'][:5], flush=True)
    if r['maxM'] >= 3:
        print('THREE MINIMAL DIVISORS', A, n, dict(r['exc_kinds']), flush=True)
print('family nm (named multisets changed) seed', seed, ': %d s' % (time.time() - t0))
for k, v in tot.items():
    print('  ', k, ':', int(v))
print('   (Y), (Y2) pairs tested:', ypairs)
print('   largest number of minimal divisors:', maxM, '; largest |Exc|:', maxExc)
for k, v in sorted(pairk.items(), key=str):
    print('   kind of signings with at least two minimal divisors', k, ':', v, '; e.g. on Z_%d' % examples[k][0], examples[k][1])
print('   multisets with a failed assertion:', fails)
