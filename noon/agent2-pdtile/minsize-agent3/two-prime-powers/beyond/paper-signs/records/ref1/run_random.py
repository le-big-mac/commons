# Referee 1: random families of several kinds, on larger moduli and with more elements.
# usage: run_random.py seed kind      kind in: mixed, three, big
import sys, time, random
import check

seed = int(sys.argv[1])
kind = sys.argv[2]
rng = random.Random(seed)
t0 = time.time()
limit = float(sys.argv[3]) if len(sys.argv) > 3 else 520

ODD = [9, 15, 21, 25, 27, 33, 35, 45, 49, 63, 75, 81, 105, 125, 135, 225, 243]
EVEN = [12, 16, 18, 20, 24, 28, 30, 32, 36, 40, 48, 50, 54, 60, 64, 72, 90, 100, 108, 144, 150, 162, 180, 210, 360]


def gen(n, m, mode):
    if mode == 'uniform':
        e = [rng.randrange(n) for _ in range(m)]
    elif mode == 'support':
        size = rng.randint(1, min(6, n))
        sup = rng.sample(range(n), size)
        e = [rng.choice(sup) for _ in range(m)]
    elif mode == 'coset':
        # elements in a few cosets of a subgroup g Z_n: deep live levels
        divs = [g for g in range(1, n + 1) if n % g == 0]
        g = rng.choice(divs)
        offs = [rng.randrange(n) for _ in range(rng.randint(1, 3))]
        e = [(rng.choice(offs) + g * rng.randrange(n // g)) % n for _ in range(m)]
    elif mode == 'progression':
        # a + t * step: full classes at the level of the step
        step = rng.choice([g for g in range(1, n + 1) if n % g == 0])
        a = rng.randrange(n)
        e = [(a + step * (t % max(1, n // step))) % n for t in range(m)]
        for _ in range(rng.randint(0, 2)):
            e[rng.randrange(m)] = rng.randrange(n) if m else 0
    else:
        raise ValueError(mode)
    return e


count = 0
if kind == 'mixed':
    while time.time() - t0 < limit:
        n = rng.choice(ODD + EVEN)
        m = rng.randint(1, 10)
        mode = rng.choice(['uniform', 'support', 'coset', 'progression'])
        e = gen(n, m, mode)
        unreduced = rng.random() < 0.3
        if unreduced:
            e = [ek + n * rng.randint(0, 3) for ek in e]
            check.S['families: random, some exponents >= n'] += 1
        check.S['families: random (%s)' % mode] += 1
        check.check_family(e, n, extra_odd=(m <= 8))
        count += 1
elif kind == 'three':
    # many elements on a power of 3, in few classes: flat pattern 3 with m >= 7
    while time.time() - t0 < limit:
        n = rng.choice([9, 27, 81, 243])
        m = rng.randint(7, 12)
        i = rng.randint(1, len(check.factor(n)) and check.factor(n)[0][1])
        L = 3 ** (i - 1)
        a = rng.randrange(n)
        mode = rng.choice(['one group', 'one group and others', 'support'])
        if mode == 'one group':
            e = [(a + L * rng.randrange(3) + 3 * L * rng.randrange(max(1, n // (3 * L)))) % n for _ in range(m)]
        elif mode == 'one group and others':
            e = [(a + L * rng.randrange(3) + 3 * L * rng.randrange(max(1, n // (3 * L)))) % n for _ in range(m)]
            for _ in range(rng.randint(1, 3)):
                e[rng.randrange(m)] = rng.randrange(n)
        else:
            e = gen(n, m, 'support')
        check.S['families: random on a power of 3, m >= 7 (%s)' % mode] += 1
        check.check_family(e, n, extra_odd=False)
        count += 1
elif kind == 'big':
    while time.time() - t0 < limit:
        n = rng.choice(ODD + EVEN)
        m = rng.randint(9, 12)
        mode = rng.choice(['support', 'coset', 'progression', 'uniform'])
        e = gen(n, m, mode)
        check.S['families: random with 9 to 12 elements (%s)' % mode] += 1
        check.check_family(e, n, extra_odd=False)
        count += 1
check.report('random seed %d kind %s: %d families in %.0f s' % (seed, kind, count, time.time() - t0))
