# Referee u22a, second look: Statement 7 (b2) and the second kind of pair under (14,2,2,2,2), by templates of my own on
# Z_25025 = Z_(25*7*11*13): the class of fourteen as (6,3,3,1,1), (6,5,1,1,1) or (8,3,1,1,1) at level 2 of 5 with the
# structure of 7 that makes a planned signing bad at 25*7, and 13, 11 placed for the same signing (sum 2: twelve single
# elements of 13 of one sign, the ten others of the other); sometimes 17 with 7 for the first kind beside it is not
# possible on this modulus, so the first kind is left to the other families.  Clauses: analyse of fam14_u.py as it stands.
# usage: k2_u.py SEED SECONDS
import sys
_seed, _secs = sys.argv[1], sys.argv[2]
src = open('fam14_u.py').read()
head = src.split('# ---------- my own templates')[0]
sys.argv = ['fam14_u.py', 'k2', _seed, _secs]
exec(head)
import time
from collections import Counter


def gen_k2():
    els = R.sample(range(22), 22)
    D, pairs = els[:14], [els[14 + 2 * r:16 + 2 * r] for r in range(4)]
    sign = {}
    m25, m7 = {}, {}
    c5 = R.sample(range(5), 5)
    d5 = R.sample(range(5), 5)
    r7 = R.sample(range(7), 7)
    c0 = r7[0]
    typ = R.choice(['633', '65', '83'])
    u = 1
    pos = 0
    if typ in ('633', '65'):
        T = D[:6]
        for j, e in enumerate(T):
            sign[e] = -u
            m25[e] = c5[0] + 5 * d5[0]
            m7[e] = r7[1 + j]
        rest = D[6:]
        if typ == '633':
            blocks = [rest[0:3], rest[3:6], rest[6:7], rest[7:8]]
        else:
            blocks = [rest[0:5], rest[5:6], rest[6:7], rest[7:8]]
    else:
        # a subclass of eight with seven signs -u and one u; with a single element: nine elements of sum -7u at 7
        T = D[:8]
        for j, e in enumerate(T):
            sign[e] = -u if j < 7 else u
            m25[e] = c5[0] + 5 * d5[0]
        # seven -u and b0 (-u in the derived signing): eight -u and one u: classes (3 with the u, 1^6)
        for j in range(6):
            m7[T[j]] = r7[1 + j]
        m7[T[6]] = r7[1]
        m7[T[7]] = r7[1]
        rest = D[8:]
        blocks = [rest[0:3], rest[3:4], rest[4:5], rest[5:6]]
    for k, bl in enumerate(blocks):
        for e in bl:
            m25[e] = c5[0] + 5 * d5[1 + k]
        if len(bl) == 1:
            sign[bl[0]] = u
            m7[bl[0]] = c0
        elif len(bl) == 3:
            sign[bl[0]], sign[bl[1]], sign[bl[2]] = u, u, -u
            m7[bl[0]] = c0
            m7[bl[1]] = m7[bl[2]] = R.randrange(7)
        else:
            sign[bl[0]], sign[bl[1]], sign[bl[2]], sign[bl[3]], sign[bl[4]] = u, u, u, -u, -u
            m7[bl[0]] = c0
            m7[bl[1]] = m7[bl[3]] = R.randrange(7)
            m7[bl[2]] = m7[bl[4]] = R.randrange(7)
    for r, pr in enumerate(pairs):
        dd = R.randrange(5)
        x = R.randrange(7)
        sign[pr[0]], sign[pr[1]] = u, -u
        for e in pr:
            m25[e] = c5[1 + r] + 5 * dd
            m7[e] = x
    plus = [e for e in range(22) if sign[e] == u]
    minus = [e for e in range(22) if sign[e] == -u]
    res = {25: [m25[e] for e in range(22)], 7: [m7[e] for e in range(22)]}
    if len(plus) in (10, 12):
        twelve, ten = (plus, minus) if len(plus) == 12 else (minus, plus)
        r13 = R.sample(range(13), 13)
        r11 = R.sample(range(11), 11)
        m13, m11 = [0] * 22, [0] * 22
        for j, e in enumerate(twelve):
            m13[e] = r13[1 + j]
            m11[e] = r11[0]
        for j, e in enumerate(ten):
            m13[e] = r13[0]
            m11[e] = r11[1 + j]
        res[13] = m13
        res[11] = m11
    else:
        vals = R.sample(range(11), 2)
        res[11] = [R.choice(vals) for _ in range(22)]
        res[13] = [R.randrange(13) if R.random() < 0.5 else 0 for _ in range(22)]
    v = R.random()
    if v < 0.3:
        q = R.choice(list(res))
        res[q][R.randrange(22)] = R.randrange(q)
    if v < 0.08:
        q = R.choice(list(res))
        res[q][R.randrange(22)] = R.randrange(q)
    return crt(res)


t0 = time.time()
tot = Counter()
forms5 = Counter()
kinds = Counter()
nfail = 0
maxExc = 0
while time.time() - t0 < secs:
    A, n = gen_k2()
    r = analyse(A, n)
    tot['multisets'] += 1
    tot['with the list (14,2,2,2,2)'] += r['is14']
    if r['is14']:
        maxExc = max(maxExc, r['Exc'])
        tot['(14,2,2,2,2) with Exc not empty'] += r['Exc'] > 0
        for k, v in r['forms5'].items():
            forms5[k] += v
        for k, v in r['kinds'].items():
            kinds[k] += v
    if r['fails']:
        nfail += 1
        print('FAIL', A, n, r['fails'][:5], flush=True)
print('k2 seed', seed, ': %d s' % (time.time() - t0))
for k, v in sorted(tot.items()):
    print('  ', k, ':', int(v))
print('   under (14,2,2,2,2): largest |Exc|:', maxExc, '; kinds of signings of Exc:', {str(k): v for k, v in kinds.items()})
print('   members of M divisible by 5 of signings bad at no power of 5 (primes, |sum|, level): signings:', {str(k): v for k, v in sorted(forms5.items(), key=str)})
print('   multisets with a failed clause:', nfail)
