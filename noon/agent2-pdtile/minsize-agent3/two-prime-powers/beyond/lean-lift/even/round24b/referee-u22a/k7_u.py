# Referee u22a, second look: Statement 7 (b1), the signings of Fact T'' under (14,2,2,2,2) of the kind 7 (least divisor
# 5^i 7^l, sums 14 and 4) and of the kind 11 (5^i 11^a 7^l), by templates of my own; the clauses are those of fam14_u.py
# (its function analyse is taken as it stands in that file).
# usage: k7_u.py SEED SECONDS
import sys
_seed, _secs = sys.argv[1], sys.argv[2]
src = open('fam14_u.py').read()
head = src.split('# ---------- my own templates')[0]
sys.argv = ['fam14_u.py', 'k7', _seed, _secs]
exec(head)
import time
from collections import Counter


def gen_k7():
    els = R.sample(range(22), 22)
    D, pairs = els[:14], [els[14 + 2 * r:16 + 2 * r] for r in range(4)]
    r7 = R.sample(range(7), 7)
    a, b = r7[0], r7[1]
    m7 = [0] * 22
    m5 = [0] * 22
    c5 = R.sample(range(5), 5)
    for e in D:
        m5[e] = c5[0]
    for r, pr in enumerate(pairs):
        for e in pr:
            m5[e] = c5[1 + r]
    typ = R.choice(['14', '4', '4b'])
    if typ == '14':
        # D fourteen equal signs, classes modulo 7 of sizes 3 (at a), 1 (at b), 2 elsewhere; every pair (t at a, -t at b)
        res7 = [a] * 3 + [b] + [r7[k] for k in range(2, 7) for _ in range(2)]
        for e, x in zip(D, res7):
            m7[e] = x
        for pr in pairs:
            m7[pr[0]], m7[pr[1]] = a, b
    else:
        # D: thirteen signs t and one -t (z), classes (4 with z, 2, 2, 2, 2, 1 at a, 1 at b); every pair -t, -t at a and b
        res7 = [r7[2]] * 4 + [a] + [b] + [r7[k] for k in range(3, 7) for _ in range(2)]
        for e, x in zip(D, res7):
            m7[e] = x
        for pr in pairs:
            m7[pr[0]], m7[pr[1]] = a, b
        if typ == '4b':
            m7[pairs[0][1]] = a
            m7[pairs[0][0]] = b
    res = {7: m7}
    u = R.random()
    if u < 0.4:
        res[5] = m5
    else:
        dig = {c: R.randrange(5) for c in range(5)}
        style = R.randrange(3)
        out = []
        for e in range(22):
            if m5[e] == c5[0]:
                d = R.choice([0, 0, 0, 1, 2, 3, 4]) if style == 0 else R.randrange(5) if style == 1 else dig[m5[e]]
            else:
                d = dig[m5[e]]
            out.append(m5[e] + 5 * d)
        res[25] = out
    u = R.random()
    if u < 0.25:
        vals = R.sample(range(11), R.choice([1, 2, 3]))
        res[11] = [R.choice(vals) for _ in range(22)]
    elif u < 0.45:
        vals = R.sample(range(13), R.choice([1, 2, 3]))
        res[13] = [R.choice(vals) for _ in range(22)]
    if R.random() < 0.3:
        q = R.choice(list(res))
        res[q][R.randrange(22)] = R.randrange(q)
    return crt(res)


t0 = time.time()
tot = Counter()
forms5 = Counter()
nfail = 0
maxT2 = 0
maxExc = 0
while time.time() - t0 < secs:
    A, n = gen_k7()
    r = analyse(A, n)
    tot['multisets'] += 1
    tot['with the list (14,2,2,2,2)'] += r['is14']
    if r['is14']:
        maxT2 = max(maxT2, r['T2'])
        maxExc = max(maxExc, r['Exc'])
        tot["(14,2,2,2,2) with signings of Fact T''"] += r['T2'] > 0
        for k, v in r['forms5'].items():
            forms5[k] += v
    if r['fails']:
        nfail += 1
        print('FAIL', A, n, r['fails'][:5], flush=True)
print('k7 seed', seed, ': %d s' % (time.time() - t0))
for k, v in sorted(tot.items()):
    print('  ', k, ':', int(v))
print("   under (14,2,2,2,2): largest number of signings bad at some 5^i e'' and not at 5^i:", maxT2, '; largest |Exc|:', maxExc)
print('   members of M divisible by 5 of signings bad at no power of 5 (primes, |sum|, level): signings:', {str(k): v for k, v in sorted(forms5.items(), key=str)})
print('   multisets with a failed clause:', nfail)
