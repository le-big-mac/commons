"""Role R888.  Lemma S888 (b) against counts: a search for a large S' among the multisets of the row in which NO union of two
classes is large.  As srchs.py (B on Z_(3m), the classes by the residue modulo 3; the fast count of S' by slices inside the
walk), but a move that makes a union large is refused, and the starts have no large union: ways k of heavy lists drawn until
no union is large (the residues modulo the other primes equal inside a class of 5, or drawn), multisets with drawn residues
modulo 5, and multisets drawn from a small pool of residues.  Every END is recounted EXACTLY by pieces888.analyse (every
clause asserted; no large union asserted; the two counts of S' asserted equal).
usage: srchs2.py seconds seed m1,m2,..."""
import sys, time, random
import numpy as np
import srchs
from srchs import sprime, elements, DIVS
from pieces888 import analyse, group_at
from s888 import HEAVY, comps, kind, LARGE
def any_large(m, R):
    for j, l in ((0, 1), (0, 2), (1, 2)):
        A = R[j] + R[l]; g = group_at(A, 5, m)
        if g is not None and tuple(sorted(g[1].values(), reverse=True)) in LARGE: return True
    return False
def lift(rng, m, f, variant):
    p5 = 5
    while m % (p5 * 5) == 0: p5 *= 5
    q = m // p5
    r5 = f + (0 if variant == 'const' else 5 * rng.randrange(p5 // 5)); rq = 0 if variant == 'const' else rng.randrange(q)
    if q == 1: return r5 % m
    return (r5 * q * pow(q, -1, p5) + rq * p5 * pow(p5, -1, q)) % m
def start(rng, m):
    style = rng.random()
    while True:
        if style < 0.5 and m % 5 == 0:          # a heavy way without a large union
            L = list(rng.choice(HEAVY)[0]); rng.shuffle(L)
            k1 = rng.choice(list(comps(8, tuple(L)))); r1 = tuple(a - b for a, b in zip(L, k1)); c2 = list(comps(8, r1))
            if not c2: continue
            k2 = rng.choice(c2); k = [k1, k2, tuple(a - b for a, b in zip(r1, k2))]
            variant = rng.choice(('const', 'rand')); R = [[lift(rng, m, c, variant) for c in range(5) for i in range(k[j][c])] for j in range(3)]; name = 'heavy way'
        elif style < 0.75 and m % 5 == 0:       # the residues modulo 5 drawn, the rest drawn
            R = [[lift(rng, m, rng.randrange(5), 'rand') for i in range(8)] for j in range(3)]; name = 'drawn at 5'
        else:
            pool = [rng.randrange(m) for i in range(rng.choice((3, 5, 8, 12)))]; R = [[rng.choice(pool) for i in range(8)] for j in range(3)]; name = 'pool'
        if not any_large(m, R): return name, R
def walk(m, R, rng, tend, primes):
    cur = len(sprime(m, R)); best = (cur, [list(x) for x in R]); steps = 0; stall = 0
    while time.time() < tend and stall < 600:
        j = rng.randrange(3); i = rng.randrange(8); old = R[j][i]; r = rng.random()
        if r < 0.5: new = rng.randrange(m)
        elif r < 0.8:
            p = rng.choice(primes); q = m // p; new = (old + q * rng.randrange(1, p)) % m
        else: new = R[j][rng.randrange(8)]
        if new == old: continue
        R[j][i] = new
        if any_large(m, R): R[j][i] = old; stall += 1; continue
        val = len(sprime(m, R)); steps += 1
        if val >= cur:
            stall = 0 if val > cur else stall + 1; cur = val
            if cur > best[0]: best = (cur, [list(x) for x in R])
        else: R[j][i] = old; stall += 1
    return best, steps
if __name__ == '__main__':
    secs = float(sys.argv[1]); seed = int(sys.argv[2]); ms = [int(x) for x in sys.argv[3].split(',')]
    rng = random.Random(seed); t0 = time.time(); overall = (-1, None, None); evals = 0; ends = 0
    for q, m in enumerate(ms):
        DIVS[m] = [e for e in range(2, m + 1) if m % e == 0]; primes = []; x = m
        for p in (5, 7, 11, 13):
            pk = 1
            while x % p == 0: x //= p; pk *= p
            if pk > 1: primes.append(pk)
        tend_m = t0 + secs * (q + 1) / len(ms); bestm = (-1, None, None); hist = {}
        while time.time() < tend_m:
            name, R = start(rng, m); (val, RR), steps = walk(m, R, rng, min(tend_m, time.time() + 8), primes); evals += steps; ends += 1
            b = val // 250 * 250; hist[b] = hist.get(b, 0) + 1
            if val > bestm[0]: bestm = (val, RR, name)
        val, RR, name = bestm; B = elements(m, RR)
        r = analyse(3 * m, B, f'END of the best walk without a large union on Z_{3 * m} (start: {name})')
        assert r['S'] == val and not any(r['large']), (r['S'], val, r['large'])
        print(f'   Z_{3 * m}: largest S\' met without a large union {val}; exact recount equal, no union large (asserted); the ends of the walks by S\' (from, how many): {sorted(hist.items())}; elements {sorted(B)}', flush=True)
        if val > overall[0]: overall = (val, 3 * m, sorted(B))
    print(f'srchs2: seed {seed}, {evals} counts of S\' in {ends} walks, {round(time.time() - t0)} s; largest S\' met without a large union {overall[0]} (bound 13824) on Z_{overall[1]}: {overall[2]}')
    assert overall[0] <= 13824
