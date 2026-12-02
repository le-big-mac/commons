r"""R1464: a short walk from a multiset of the row with SINGLE elements: the residues modulo 3^5 stay (so the first
split (14,6,4) and the whole tree of classes at 3 stay), and one element at a time (or a pair of equal elements together)
gets another residue modulo 5, 7 (and 25 or 49 when the modulus has them).  Every count is exact
(twenty-four/exactmulti.count_multi, the coordinator's counter, not changed).  A step is kept if the count does not fall.
This is a walk from one start, not a search of the row: it says what single elements do NEAR the best structure known.
usage: walk24.py SEED SECONDS START     START: best (Z_8505), best25 (Z_42525: the class of ten modulo 5 in five classes modulo 25),
                                        best49 (Z_59535: the residues modulo 7 lifted to 49 by a random choice), file:NAME (one line 'n | b1,b2,...')"""
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import exactmulti
from collections import Counter
BEST = [492, 756, 783, 1950, 2189, 3888, 4394, 5106, 6319, 6319, 7050, 7544]
def crt(r3, q3, rm, m):
    if m == 1: return r3
    return (r3 * m * pow(m, -1, q3) + rm * q3 * pow(q3, -1, m)) % (q3 * m)
def count(B, n):
    items = sorted(Counter(B).items())
    return exactmulti.count_multi(items, n)[0]
def classes(B, q): return sorted(Counter(b % q for b in B).values(), reverse=True)
def main():
    seed, secs, start = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; rng = random.Random(seed); t0 = time.time()
    if start == 'best': n = 8505; B = [x for x in BEST for _ in (0, 1)]
    elif start == 'best25':
        n = 42525; k = 0; out = []
        for x in BEST:
            if x % 5 == 4: r = 4 + 5 * k; k += 1
            else: r = x % 5
            out.append(crt(x % 1701, 1701, r, 25))
        B = [x for x in out for _ in (0, 1)]
    elif start == 'best49':
        n = 59535; out = [crt(x % 1215, 1215, x % 7 + 7 * rng.randrange(7), 49) for x in BEST]; B = [x for x in out for _ in (0, 1)]
    else:
        line = open(start.split(':', 1)[1]).readline(); n = int(line.split('|')[0]); B = [int(x) for x in line.split('|')[1].split(',')]
    q3 = 243; assert n % q3 == 0 and (n // q3) % 3 != 0
    m = n // q3; primes = [p for p in (5, 7, 11) if m % p == 0]
    c = count(B, n); c0 = c; steps = 0; kept = 0; up = 0
    print('start: Z_%d, %d bad signings, classes modulo 5 %s, modulo 7 %s%s%s; %s' % (n, c, classes(B, 5), classes(B, 7), (', modulo 25 %s' % classes(B, 25)) if n % 25 == 0 else '', (', modulo 49 %s' % classes(B, 49)) if n % 49 == 0 else '', sorted(B)), flush=True)
    while time.time() - t0 < secs:
        B2 = B[:]; i = rng.randrange(24); p = rng.choice(primes); pk = p
        while m % (pk * p) == 0 and rng.random() < 0.5: pk *= p
        full = pk
        while m % (full * p) == 0: full *= p
        rest = m // full                                  # the part of m prime to p
        old = B[i] % full
        if pk == p and full > p: new = (old + (full // p) * rng.randrange(1, p)) % full if rng.random() < 0.5 else (old + rng.randrange(1, p)) % full   # another class modulo p^2 inside the class modulo p, or another class modulo p
        else: new = (old + rng.randrange(1, full)) % full
        def put(b): return crt(b % (q3 * rest), q3 * rest, new, full)
        pair = rng.random() < 0.4
        idx = [j for j in range(24) if B[j] == B[i]] if pair else [i]
        if rng.random() < 0.25:                           # or: take the residue of another element at this prime
            j = rng.randrange(24); new = B[j] % full
        for j in idx: B2[j] = put(B[j])
        if sorted(B2) == sorted(B): continue
        c2 = count(B2, n); steps += 1
        if c2 >= c:
            kept += 1
            if c2 > c:
                up += 1
                print('   step %d: %d -> %d, classes modulo 5 %s, modulo 7 %s%s%s; %s' % (steps, c, c2, classes(B2, 5), classes(B2, 7), (', modulo 25 %s' % classes(B2, 25)) if n % 25 == 0 else '', (', modulo 49 %s' % classes(B2, 49)) if n % 49 == 0 else '', sorted(B2)), flush=True)
            B, c = B2, c2
    print('end: %d counts in %.0f s, %d steps kept, %d of them upwards; from %d to %d bad signings; pairs of equal elements at the end: %d; Z_%d | %s' % (steps, time.time() - t0, kept, up, c0, c, sum(1 for v in Counter(B).values() if v >= 2), n, ','.join(str(x) for x in sorted(B))))
if __name__ == '__main__': main()
