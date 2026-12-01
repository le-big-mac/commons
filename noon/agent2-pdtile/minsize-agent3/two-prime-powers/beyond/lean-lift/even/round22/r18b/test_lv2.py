"""R18b, after the reports: as test_lv.py, with one more lay, built so that a level above i DOES carry signings while
a second level above i is live: a class X of five or seven that is a full group at level 2, a class Y of seven that
lies in one class modulo 25, is a full group (3,1^4) at level 3 and is a transversal modulo 7, every other element
congruent modulo 7 (then seven equal signs on Y, with X hosting, are bad at 25*7).  Modulus Z_875.
ASSERTED: at most one live level k > 1 has a signing (of any sum) bad at a divisor 5^k m; |N'(A) minus E(A)| <=
Li(u) + Lh1(u); |Exc(A)| <= Li(u) + Lh1(u).
usage: test_lv2.py SEED SECONDS"""
import sys, time, random
from collections import Counter
import numpy as np
import lib22
import tables22 as tb
import tables22c as tc

SEED, SECS = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(SEED); T0 = time.time()
STAT = Counter(); MAXV = {}; FAILS = 0
LISTS = [(7, 5, 4, 2, 2), (7, 7, 2, 2, 2)]


def check(cond, name, info):
    global FAILS
    STAT['asserted ' + name] += 1
    if not cond:
        FAILS += 1
        print('FAIL %s %s' % (name, info), flush=True)


def mx(k, v):
    if k not in MAXV or v > MAXV[k]:
        MAXV[k] = v


while time.time() - T0 < SECS:
    u = rng.choice(LISTS)
    perm = rng.sample(range(5), 5)
    r7 = rng.randrange(7)
    p7 = rng.sample(range(7), 7)
    el = []          # (residue modulo 125, residue modulo 7)
    # Y: the first class of seven: one class modulo 25, (3,1^4) at level 3, a transversal modulo 7
    a = rng.randrange(5)
    p = rng.sample(range(5), 5)
    for j, x in enumerate([0, 0, 0, 1, 2, 3, 4]):
        el.append((perm[0] + 5 * a + 25 * p[x], p7[j] if rng.random() < 0.95 else rng.randrange(7)))
    # X: the second class (five or seven): a full group at level 2
    q = rng.sample(range(5), 5)
    d2 = [0, 1, 2, 3, 4] if u[1] == 5 else [0, 0, 0, 1, 2, 3, 4]
    for x in d2:
        el.append((perm[1] + 5 * q[x] + 25 * (rng.randrange(5) if rng.random() < 0.2 else 0), r7))
    for t in (2, 3, 4):
        for _ in range(u[t] // 2):
            dd = perm[t] + 5 * (rng.randrange(5) if rng.random() < 0.5 else 0) + 25 * (rng.randrange(5) if rng.random() < 0.3 else 0)
            el += [(dd, r7), (dd, r7)]
    A = [(x * 126 + r * 750) % 875 for x, r in el]
    n = 875
    info = (n, A)
    assert len(A) == 20 and tuple(sorted(Counter(z % 5 for z in A).values(), reverse=True)) == u
    live = lib22.live_levels(A, n, 5)
    dat = lib22.nprime_data(A, n)
    carrying = set()
    for d, idx in dat['sets'].items():
        k = lib22.vp(d, 5)
        if k > 1 and k in live and len(idx):
            carrying.add(k)
    check(len(carrying) <= 1, 'F22 (F.1+) at most one live level above i carries signings', (info, sorted(carrying)))
    rest = int((dat['Np'] & ~dat['E']).sum())
    cap = tb.Li(u) + tc.Lh1(u)
    check(rest <= cap, 'F22 (F.4+) |N\' minus E| <= Li + Lh1', (info, u, rest, cap))
    idn = np.flatnonzero(dat['Np'])
    exc = 0
    if len(idn):
        cnt, mins = lib22.minimal_counts(dat, idn, only15=False)
        exc = int((cnt >= 2).sum())
    check(exc <= cap, 'S22+ |Exc(A)| <= Li + Lh1', (info, u, exc, cap))
    STAT['multisets'] += 1
    nl = len([k for k in live if k > 1])
    STAT['[number] multisets with %d live levels above 1 and %d carrying' % (nl, len(carrying))] += 1
    if exc:
        STAT['[number] multisets with Exc not empty'] += 1
    mx('N\'(A) - E(A) for the sizes %s (at most %d)' % (u, cap), rest)
    mx('Exc(A)', exc)
print('SUMMARY lv2 seed %d seconds %d: multisets %d, failures of asserted clauses %d' % (SEED, time.time() - T0, STAT['multisets'], FAILS))
for k in sorted(STAT):
    print('STAT %s: %d' % (k, STAT[k]))
for k in sorted(MAXV):
    print('MAX %s: %d' % (k, MAXV[k]))
