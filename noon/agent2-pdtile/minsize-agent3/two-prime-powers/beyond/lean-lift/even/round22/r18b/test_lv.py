"""R18b, after the reports: Lemma F22 (F.1+) (the first referee's E4: at most one level above i carries signings bad
at 5^k m) and (F.4+), on multisets of TWENTY elements alone that are one group of 5 at level 1 with two classes of odd
size, built so that TWO levels above 1 are live (a class of five or seven that is a full group at level 2 and another
at level 3), on Z_125 or Z_875.  Exact counts (lib22.nprime_data, counter exactn.py).
ASSERTED: at most one level k > 1 that is live has a signing (of any sum) bad at a divisor 5^k m; |N'(A) minus E(A)|
<= Li(u) + Lh1(u); |Exc(A)| <= Li(u) + Lh1(u).
usage: test_lv.py SEED SECONDS"""
import sys, time, random
from collections import Counter
import numpy as np
import lib22
from lib22 import exactn
import tables22 as tb
import tables22c as tc

SEED, SECS = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(SEED); T0 = time.time()
STAT = Counter(); MAXV = {}; FAILS = 0
LISTS = [(5, 5, 4, 4, 2), (7, 5, 4, 2, 2), (7, 7, 2, 2, 2), (6, 5, 5, 2, 2), (5, 3, 4, 4, 4), (6, 3, 3, 4, 4), (7, 5, 4, 2, 2), (7, 7, 2, 2, 2)]


def check(cond, name, info):
    global FAILS
    STAT['asserted ' + name] += 1
    if not cond:
        FAILS += 1
        print('FAIL %s %s' % (name, info), flush=True)


def mx(k, v):
    if k not in MAXV or v > MAXV[k]:
        MAXV[k] = v


def odd_class(size, lev):
    """digits (d2, d3) of the elements of a class of five or seven that is a full group at level lev (2 or 3)"""
    if lev == 2:
        d2 = [0, 1, 2, 3, 4] if size == 5 else [0, 0, 0, 1, 2, 3, 4]
        p = rng.sample(range(5), 5)
        return [(p[x], rng.randrange(5) if rng.random() < 0.3 else 0) for x in d2]
    a = rng.randrange(5)
    p = rng.sample(range(5), 5)
    if size == 5:
        return [(a, p[x]) for x in range(5)]
    if rng.random() < 0.5:
        return [(a, p[x]) for x in [0, 0, 0, 1, 2, 3, 4]]
    b = rng.choice([x for x in range(5) if x != a])
    c = rng.randrange(5)
    return [(a, p[x]) for x in range(5)] + [(b, c), (b, c)]


while time.time() - T0 < SECS:
    u = rng.choice(LISTS)
    perm = rng.sample(range(5), 5)
    odd = [t for t, x in enumerate(u) if x % 2]
    levs = rng.choice([(2, 3), (3, 2), (2, 2), (3, 3), (2, 3), (3, 2)])
    el = []
    for t, x in enumerate(u):
        if x in (5, 7):
            digs = odd_class(x, levs[odd.index(t)])
        elif x == 3:
            digs = [(rng.randrange(5), 0)] * 2 + [(rng.randrange(5), rng.randrange(5))]
        else:
            digs = []
            for _ in range(x // 2):
                dd = (rng.randrange(5) if rng.random() < 0.5 else 0, rng.randrange(5) if rng.random() < 0.3 else 0)
                digs += [dd, dd]
        el += [perm[t] + 5 * d2 + 25 * d3 for d2, d3 in digs]
    use7 = rng.random() < 0.4
    if use7:
        r7 = rng.randrange(7)
        A = []
        for x in el:
            y, n = None, 875
            for cand in range(7):
                pass
            r = r7 if rng.random() < 0.8 else rng.randrange(7)
            # CRT of (x mod 125, r mod 7)
            y = (x * 126 + r * 750) % 875
            assert y % 125 == x and y % 7 == r
            A.append(y)
    else:
        A, n = el, 125
    info = (n, A)
    sizes = tuple(sorted(Counter(a % 5 for a in A).values(), reverse=True))
    assert sizes == tuple(sorted(u, reverse=True)) and len(A) == 20
    live = lib22.live_levels(A, n, 5)
    assert 1 in live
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
    STAT['[number] multisets with %d live levels above 1' % nl] += 1
    if nl == 2:
        STAT['[number] multisets with two live levels above 1 and %d carrying' % len(carrying)] += 1
    if exc:
        STAT['[number] multisets with Exc not empty'] += 1
    mx('N\'(A) - E(A) for the sizes %s (at most %d)' % (tuple(sorted(u, reverse=True)), cap), rest)
    mx('Exc(A)', exc)
print('SUMMARY lv seed %d seconds %d: multisets %d, failures of asserted clauses %d' % (SEED, time.time() - T0, STAT['multisets'], FAILS))
for k in sorted(STAT):
    print('STAT %s: %d' % (k, STAT[k]))
for k in sorted(MAXV):
    print('MAX %s: %d' % (k, MAXV[k]))
