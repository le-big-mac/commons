# delta.py: the family's values K_P (Road C's formula C1 (a), checked here by direct listing for P <= 13), the bound
# NC without coincidences, and what is left of the room when the primes up to P are rigid.
# After the referee's report: nothing is printed through floats any more; K_P is the exact fraction cut off after 18
# places (rounded down), lower ends are rounded down and upper ends up, and f/4 (the number that delta must stay below)
# is rounded down.  The version as returned is delta.as-returned.py with delta.as-returned.out.
from fractions import Fraction as F
import itertools
from rnd import sci, dec
def primes(lo, hi):
    return [p for p in range(lo, hi + 1) if all(p % d for d in range(2, int(p ** .5) + 1))]
def f(p): return F(1, 2 ** (p - 2))
def K_formula(ps):
    tot = F(0)
    for mask in range(1, 2 ** len(ps)):
        Fs = [p for i, p in enumerate(ps) if mask >> i & 1]
        w = F(1)
        for i, p in enumerate(ps): w *= f(p) if mask >> i & 1 else 1 - f(p)
        bits = 1
        for p in Fs: bits |= bits << p
        tot += w * bin(bits).count('1')
    return tot / 2
def K_direct(ps):
    tot = F(0)
    for mask in range(1, 2 ** len(ps)):
        Fs = [p for i, p in enumerate(ps) if mask >> i & 1]
        w = F(1)
        for i, p in enumerate(ps): w *= f(p) if mask >> i & 1 else 1 - f(p)
        c = 0
        for sg in itertools.product([1, -1], repeat=len(Fs)):
            sums = set()
            for sub in range(2 ** len(Fs)):
                if bin(sub).count('1') % 2: sums.add(sum(s * p for i, (s, p) in enumerate(zip(sg, Fs)) if sub >> i & 1))
            c += len(sums)
        tot += w * F(c, 2 ** len(Fs))
    return tot
def NC(ps5):
    X = F(1); Y = F(1)
    for p in ps5: X *= 1 + f(p); Y *= 1 - f(p)
    return (3 * X - Y) / 4
for P in (5, 7, 11, 13):
    ps = primes(3, P)
    print('P = %d: K_P by the formula %s, by listing flat sets and signs %s, equal %s' % (P, K_formula(ps), K_direct(ps), K_formula(ps) == K_direct(ps)))
# enclosures (nums.py; Road C's C1 (d) for c*)
NClo = F(660887295135456590301484, 10 ** 24); NChi = F(660887295135456590301761, 10 ** 24)
clo = F(660887260980332245939973, 10 ** 24); chi = F(660887260980332245940468, 10 ** 24)
print('room NC_inf - c*: between %s (rounded down) and %s (rounded up)' % (sci(NClo - chi, 12, False), sci(NChi - clo, 12, True)))
print('  P   K_P (exact, cut off)     NC(<=P) - K_P (loss inside; exact, cut off)   delta(P) = room - loss inside: [lower end rounded down, upper end rounded up]   f_(next prime)/4 (rounded down)   upper end of delta < f/4 (exact comparison)')
allp = primes(3, 60)
for P in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
    ps = primes(3, P); K = K_formula(ps); loss = NC(primes(5, P)) - K
    nxt = [q for q in allp if q > P][0]
    dhi = NChi - clo - loss; dlo = NClo - chi - loss
    print('  %2d  %s   %s      [%s, %s]      %s      %s' % (P, dec(K, 18, False), sci(loss, 6, False) if loss else '0', sci(dlo, 6, False), sci(dhi, 6, True), sci(f(nxt) / 4, 6, False), dhi < f(nxt) / 4))
