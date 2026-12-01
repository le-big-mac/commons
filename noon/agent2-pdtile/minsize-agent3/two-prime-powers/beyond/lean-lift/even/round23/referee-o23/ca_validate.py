# COUNTS-A: validation of ca_count.py, Proposition X, Corollary P23's lower ends.
import sys, time, random
from ca_count import Counter, classes, brute, divisors

N = 111546435
BRIEF = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480,
         19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990,
         109793970, 81964155, 88174800]
PROPX = [6933990, 16166150, 16418535, 19702155, 21609000, 34575015, 42687480, 48939345, 51765714, 60920860,
         61056996, 67301325, 72645573, 72722925, 76271580, 88174800, 93525432, 95708250, 97899360, 108263265,
         109108545, 109783800, 109793970]
BRIEF_EXPECT = {3: 705432, 5: 184756, 7: 48620, 11: 3432, 13: 924, 17: 70, 19: 20, 23: 2, 105: 3432, 165: 252,
                195: 70, 231: 70, 255: 6, 385: 14}
PROPX_EXPECT = {3: 705432, 5: 184756, 7: 38610, 11: 3432, 13: 924, 17: 70, 19: 20, 23: 2, 105: 2772, 165: 252,
                195: 70, 255: 6}

what = sys.argv[1]
if what == 'small':
    # the counter against complex arithmetic on small random multisets
    rnd = random.Random(5)
    nfail = 0
    ncase = 0
    for n in [9, 15, 21, 25, 27, 35, 45, 49, 63, 75, 105, 225, 315]:
        for rep in range(6):
            m = rnd.choice([6, 8, 9, 10, 11, 12])
            B = [rnd.randrange(n) for _ in range(m)]
            if rep % 2:
                # structured: few classes
                ds = [d for d in divisors(n) if d > 1]
                d = rnd.choice(ds)
                B = [(rnd.randrange(3) * d + rnd.choice([0, 0, 0, 1, n // d if d < n else 0])) % n for _ in range(m)]
            C = Counter(B, n)
            for d in divisors(n):
                a = sorted(int(x) for x in C.badidx(d))
                b = sorted(brute(B, n, d))
                ncase += 1
                if a != b:
                    nfail += 1
                    print('DIFFERENT', n, d, B, len(a), len(b))
    print('small cases (multiset, divisor) compared with complex arithmetic:', ncase, 'different:', nfail)
    sys.exit()

def show(name, B, n, expect_total=None, expect=None):
    t = time.time()
    C = Counter(B, n)
    total, res = C.by_least()
    print(name, 'on Z_%d:' % n, total, 'bad signings; by least divisor:', res, '; seconds %.1f' % (time.time() - t))
    if expect_total is not None:
        print('   total as expected (%d):' % expect_total, total == expect_total,
              '; by least divisor as expected:' if expect is not None else '', (res == expect) if expect is not None else '')
    sys.stdout.flush()
    return total, res

if what == 'brief':
    show('the brief\'s multiset', BRIEF, N, 947100, BRIEF_EXPECT)
if what == 'propx':
    assert len(PROPX) == 23 and len(set(PROPX)) == 23
    print('classes of Proposition X\'s multiset:', {q: classes(PROPX, q) for q in [3, 5, 7, 11, 13, 17, 19, 23]})
    common = sorted(set(PROPX) & set(BRIEF))
    print('elements shared with the brief\'s multiset:', len(common), '; not shared: of X', sorted(set(PROPX) - set(BRIEF)),
          'of the brief', sorted(set(BRIEF) - set(PROPX)))
    c3, c5, c7 = classes(PROPX, 3), classes(PROPX, 5), classes(PROPX, 7)
    inM = (c3 == (21, 1, 1) and c5 == (19, 1, 1, 1, 1) and c7 == (17, 1, 1, 1, 1, 1, 1))
    print('single structure at 3 (level 1):', c3 == (21, 1, 1), ' at 5:', c5 == (19, 1, 1, 1, 1), ' at 7:',
          c7 == (17, 1, 1, 1, 1, 1, 1), ' in the setting M:', inM)
    show('Proposition X\'s multiset', PROPX, N, 936346, PROPX_EXPECT)
if what == 'reduced':
    for p, exp in [(3, 237838), (5, 758570), (7, 894964)]:
        n = N // p
        show('the brief\'s multiset reduced, without the prime %d,' % p, [b % n for b in BRIEF], n, exp)
