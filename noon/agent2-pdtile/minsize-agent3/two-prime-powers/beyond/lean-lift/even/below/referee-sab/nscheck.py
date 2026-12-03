# nscheck.py -- referee: NS(p, a) of kpairs/p2 (its definition, for the decoration D' beside a class H
# modulo d, on Z_d) against NSB(p, a) of the text's Lemma A4, for every class H of every two-prime
# divisor d; even m (the lemma) and odd m (where it is not claimed).  No signings.
import sys, random
from ndcount import nsb, primes_of, divisors, vp

def ns_p2(D, d, p, a):
    """D: list of residues mod d (the decoration); blocks = classes mod p^(a-1) occupied by D + [0]"""
    P1, P = p ** (a - 1), p ** a
    blocks = {}
    for b in D:
        blocks.setdefault(b % P1, {}).setdefault(b % P, 0)
        blocks[b % P1][b % P] += 1
    blocks.setdefault(0, {})
    Fo = 0
    for C, sub in blocks.items():
        if C == 0:
            continue
        cnts = [sub.get((C + P1 * t) % P, 0) for t in range(p)]
        if len({x % 2 for x in cnts}) > 1:
            return False            # NS (1)
        Fo += sum(cnts) % 2
    z = blocks[0]
    for t in range(1, p):
        if z.get((P1 * t) % P, 0) % 2 != Fo % 2:
            return False            # NS (2)
    return True

rnd = random.Random(int(sys.argv[1]))
res = {}
for n in (35, 55, 175, 245, 1225):
    for m in range(8, 21):
        for t in range(150):
            sup = rnd.sample(range(n), rnd.randint(2, min(n, 14)))
            B = [rnd.choice(sup) for _ in range(m)]
            if t % 3 == 0:
                # make more parities equal: doubled multiset
                B = [rnd.choice(sup) for _ in range(m // 2)] * 2
                if len(B) < m:
                    B.append(rnd.choice(sup))
            for d in divisors(n):
                ps = primes_of(d)
                if len(ps) != 2:
                    continue
                for x in sorted(set(b % d for b in B)):
                    D = [(b - x) % d for b in B if b % d != x]
                    for p in ps:
                        a = vp(d, p)
                        k = ('even m' if m % 2 == 0 else 'odd m')
                        r = res.setdefault(k, dict(cases=0, ns=0, nsb=0, differ=0))
                        r['cases'] += 1
                        u, v = ns_p2(D, d, p, a), nsb(B, p, a)
                        r['ns'] += u; r['nsb'] += v; r['differ'] += (u != v)
for k in sorted(res):
    print(k, res[k])
assert res['even m']['differ'] == 0
print('ASSERTED: for even m, NS(p, a) for the decoration beside H (P2\'s definition) = NSB(p, a), every class H, every two-prime d, both primes')
