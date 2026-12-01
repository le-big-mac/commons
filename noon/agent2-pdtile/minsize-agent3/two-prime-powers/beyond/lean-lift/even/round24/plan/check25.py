"""Plan for twenty-four elements: two checks of the count 3206110 that share nothing with exactn.py.
(1) modulo a prime p = 1 (mod n): a signing bad at d has sum_b eps_b g^b = 0 (mod p) for g of order d (necessary, so
    this count can only be too LARGE); two primes near 2^55.
(2) in floating point: |sum_b eps_b exp(2 pi i b / d)| < 1e-6 (no proof either way; a third instrument).
Both over all 2^24 signings and every divisor d of n, counting the union.
usage: check25.py a|b|control"""
import sys, cmath, math
import numpy as np
sys.path.insert(0, '.')
from full24 import crt

def is_prime(p):
    if p < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if p % q == 0: return p == q
    d, s = p - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, p)
        if x in (1, p - 1): continue
        for _ in range(s - 1):
            x = x * x % p
            if x == p - 1: break
        else: return False
    return True

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, k in factor(n).items(): ds = [d * p ** e for d in ds for e in range(k + 1)]
    return sorted(ds)

def halves(vals, mod=None):
    """table over the signings of a list of values: sum of eps_i v_i (bit set = sign -1)"""
    t = np.zeros(1, dtype=np.int64) if mod else np.zeros(1, dtype=np.complex128)
    for v in vals:
        t = np.concatenate([t + v, t - v])
        if mod: t %= mod
    return t

which = sys.argv[1]
REC = [17205, 31809, 36183, 41358, 42759, 45270, 45826, 55557, 60195, 65846, 66912, 79602]
if which == 'control':
    n = 93555; B = sorted(REC + REC)
else:
    n = 243 * 25 * 7 * 11
    B = [int(x) for x in open('build25-%s.out' % which).readline().split('[')[1].split(']')[0].split(',')]
m = len(B); LO = 12
print('%s: Z_%d, %s' % (which, n, B))
# (1) primes
k = (1 << 55) // n; primes = []
while len(primes) < 2:
    k += 1
    if is_prime(k * n + 1): primes.append(k * n + 1)
for p in primes:
    h = 2
    while True:      # an element whose order is exactly n
        g = pow(h, (p - 1) // n, p)
        if all(pow(g, n // q, p) != 1 for q in factor(n)): break
        h += 1
    bad = np.zeros(1 << m, dtype=bool); first = {}
    for d in divisors(n):
        gd = pow(g, n // d, p)                      # order d
        vals = [pow(gd, b, p) for b in B]
        lo = halves(vals[:LO], p); hi = halves(vals[LO:], p)
        hit = (((hi[:, None] + lo[None, :]) % p) == 0).reshape(-1)       # index = hi * 2^12 + lo
        new = int((hit & ~bad).sum())
        if new: first[d] = new
        bad |= hit
    print('   prime %d: %d signings vanish at an element of some order d | n; first at: %s' % (p, int(bad.sum()), ', '.join('%d: %d' % kv for kv in sorted(first.items()))), flush=True)
# (2) floating point
bad = np.zeros(1 << m, dtype=bool); first = {}; closest = 9.0
for d in divisors(n):
    vals = [cmath.exp(2j * math.pi * (b % d) / d) for b in B]
    lo = halves(vals[:LO]); hi = halves(vals[LO:])
    a = np.abs(hi[:, None] + lo[None, :]).reshape(-1)
    hit = a < 1e-6
    rest = a[~hit]
    if len(rest): closest = min(closest, float(rest.min()))
    new = int((hit & ~bad).sum())
    if new: first[d] = new
    bad |= hit
print('   floating point: %d signings with |sum| < 1e-6 at some d | n (the smallest |sum| above the threshold: %.3g); first at: %s' % (int(bad.sum()), closest, ', '.join('%d: %d' % kv for kv in sorted(first.items()))), flush=True)
