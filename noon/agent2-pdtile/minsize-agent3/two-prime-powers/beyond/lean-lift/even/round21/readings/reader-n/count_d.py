"""Reader's exact counts for point 3 (d): by exactn.py (integer forms from the definition; no test modulo a prime)."""
import sys, time
import numpy as np
from exactn import count, divisors

t0 = time.time()
L = 4849845
assert L == 3 * 5 * 7 * 11 * 13 * 17 * 19
BOX = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930,
       1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
FOUR = [2066064, 2802660, 3403400, 5016180, 7439640, 10253460, 12021240, 12025440, 12558546, 12874620, 13379940, 14200125,
        14768040, 16257780, 16888872, 17095260, 17155380, 17272255, 17610600, 18135480, 18666648]
PROPX = [166335, 553770, 1708245, 2066064, 2294580, 2321550, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660,
         2858856, 3061065, 3174930, 3403400, 3585945, 3682680, 4117113, 4500435]
REMX = [1742424, 4680359, 3528208, 3125806, 4423102, 1528210, 3889624, 3508804, 2121649, 3262369, 731089, 3433099, 3166084,
        662554, 1161514, 1929604, 650119, 2477509, 2229934, 263674, 726379]
assert len(BOX) == len(FOUR) == len(PROPX) == len(REMX) == 21


def show(name, B, n, sets=False):
    if sets:
        c, first, bad, S = count(B, n, want_sets=True)
    else:
        c, first, bad = count(B, n)
    print('%s on Z_%d: %d bad signings of %d (exact); first bad at the divisor: %s; %.0f s'
          % (name, n, c, bad.size, ', '.join('%d: %d' % kv for kv in sorted(first.items())), time.time() - t0), flush=True)
    assert sum(first.values()) == c
    if sets:
        print('   signings bad at d (all, not only first): %s' % ', '.join('%d: %d' % (d, len(S[d])) for d in sorted(S)))
        tot = np.zeros(bad.size, dtype=np.int8)
        for d in S:
            tot[S[d]] += 1
        print('   signings bad at more than one divisor: %d; number of divisors with a bad signing: %d; sum of the sizes: %d'
              % (int((tot > 1).sum()), len(S), sum(len(S[d]) for d in S)))
        allplus = [d for d in S if 0 in S[d]]
        print('   the signing with twenty-one + signs is bad at: %s' % allplus)
    return c, bad


which = sys.argv[1]
if which == 'box':
    c, bad = show('the multiset of the box', BOX, L, sets=True)
    # the lift by the pattern of look21.out: + - - - + ... (elements 1, 2, 3 of the list get the other parity)
    pattern = '+---+++++++++++++++++'
    lift = []
    for b, ch in zip(BOX, pattern):
        want = 1 if ch == '-' else 0
        x = b if b % 2 == want else b + L
        assert x % L == b and x % 2 == want and x < 2 * L
        lift.append(x)
    print('the lift to Z_%d by the pattern %s: %s' % (2 * L, pattern, lift))
    c2, bad2 = show('that lift', lift, 2 * L)
    # the criterion of section 33, from my own two sets: bad on Z_2L = bad mod L or twist bad mod L
    mask = sum(1 << i for i, ch in enumerate(pattern) if ch == '-')
    idx = np.arange(bad.size)
    tw = bad[idx ^ mask]
    print('   check of the criterion: |Bad or twist(Bad)| = %d; overlap |Bad and twist(Bad)| = %d; equal as sets to the exact count on Z_2L: %s'
          % (int((bad | tw).sum()), int((bad & tw).sum()), bool(((bad | tw) == bad2).all())))
elif which == 'four':
    print('modulo 4: %s' % sorted(b % 4 for b in FOUR))
    show('the multiset "On even moduli", reduced', [b % L for b in FOUR], L)
    show('the multiset "On even moduli", reduced', [b % (2 * L) for b in FOUR], 2 * L)
    show('the multiset "On even moduli"', FOUR, 4 * L)
elif which == 'x':
    show("O21's multiset of Proposition X", PROPX, L, sets=True)
    for p in (3, 5, 7, 11, 13, 17, 19):
        cl = {}
        for b in PROPX:
            cl[b % p] = cl.get(b % p, 0) + 1
        print('   classes modulo %d: %s' % (p, sorted(cl.values(), reverse=True)))
    show("T21's Remark X multiset (its third referee's)", REMX, L)
print('%.0f s' % (time.time() - t0))
