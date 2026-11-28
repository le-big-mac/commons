# Referee: an attempt to BUILD a counterexample to Lemma 1.  Take a decoration with a value at some d with p^i || d,
# i >= 2 (found by the shaped generator), add ONE element in a class modulo p^(i-1) that held nothing (so that it is
# lone there), in every such class (or 12 random ones), and look for a value at any divisor (Lemma 1 says: none at
# the d with p^i || d or deeper).  Also: the lone element in the class of 0 (the exception of the lemma).
import sys, math, random, time
from collections import Counter
from rlib import *
import rcheck
from rcheck import gen, lemma1, stats, fails

M, seed, limit = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
t0 = time.time()
fm = factor(M)
while time.time() - t0 < limit:
    E, x, y = gen(M, rng)
    c = Counter(E)
    if math.prod(n + 1 for n in c.values()) > 3000:
        continue
    V = Vals(E, M)
    deep = [(d, q, i) for d in V.divs for q, i in factor(d).items() if i >= 2 and V.has_value(d)]
    if not deep:
        continue
    stats['base decorations with a value at some d, q^2 | d'] += 1
    for (d, q, i) in deep:
        m = q ** (i - 1)
        cl = Counter(z % m for z in E)
        empty = [c0 for c0 in range(1, m) if c0 not in cl]
        rng.shuffle(empty)
        for c0 in empty[:12]:
            z = (c0 + m * rng.randrange(M // m)) % M
            V2 = Vals(E + [z], M)
            stats['lone element added in an empty class other than 0 (base, d, q, class)'] += 1
            for d2 in V2.divs:
                if factor(d2).get(q, 0) >= i and V2.has_value(d2):
                    fails.append(('L1 built', E, z, M, d2, q))
                    print('FAIL L1 built', E, z, M, d2, q, flush=True)
            lemma1(V2, 'E+lone')
        # the class of 0: a base decoration without any element = 0 mod q^(i-1), one element added there
        if cl.get(0, 0) == 0:
            for z in (0, d % M, m % M, (m * rng.randrange(M // m)) % M):
                V2 = Vals(E + [z], M)
                stats['lone element added in the class of 0 (base, d, q, element)'] += 1
                if V2.has_value(d):
                    stats['... and a value at d still exists'] += 1
                    if z % (q ** i) != 0:
                        stats['...... with the lone element not = 0 mod q^i (would contradict Lemma S)'] += 1
print('== Lemma 1, built: M=%d seed=%d' % (M, seed))
for k in sorted(stats):
    print('  %-95s %d' % (k, stats[k]))
print('  failures:', len(fails))
