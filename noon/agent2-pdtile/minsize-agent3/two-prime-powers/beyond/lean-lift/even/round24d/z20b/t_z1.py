"""Z20b, test of Statements 1, 2, 3 and 3^0 (Z1): multisets C of twenty elements with the 3-split (16,2,2), classes C16, P, P'.
Exact, over all 2^20 signings of C and all 2^18 signings of A = C16 u P and A' = C16 u P', at every divisor of the modulus.
ASSERTED for every multiset:
 (A1) every c of Y(C) = S'(C) n Z_II(C) has sigma(P) = sigma(P') = tau != sigma(C16);
 (A2) eta(c) = (c|C16, -c|P) lies in N'(A), and eta'(c) = (c|C16, -c|P') in N'(A');
 (A3) at most two signings of Y(C) have one eta, and two only if eta lies in Exc(A) (no member of D(eta) divides all); same with A';
 (A4) |Y(C)| <= |N'(A)| + |Exc(A)| <= 544, and the same with A';
 (A5) Z(C) lies in E(C) u Y(C) u Z_III(C); |Z_III(C)| <= 4 |Z(C16)|; |Z(C16)| <= 2226; |Z(C)| <= 22880 + |Y(C)| + 8904 and <= 32328;
 (A6) (added after the reports, referee z20ba's F2) if |Y(C)| > 518, then A and A' are each one full group (4,4,4,4,2) at a level of 5;
      so |Z(C)| > 32302 only then;
 (A7) (Statement 3^0) |Z(C16)| <= 2208 if the 3-split of C16 is not (6,6,4); for (6,6,4): |Z(C16)| <= 1872 + 336 + |Y(C16)|, |Y(C16)| <= 18;
      |Z(C)| <= 32256 unless C16 has the 3-split (6,6,4) and Y(C16) is not empty.
Printed: |Y|, the number of signings of Y(C) that lie in N'(C), the fibres of two, |N'(A)|, |Exc(A)|.
usage: t_z1.py fixed | t_z1.py bx NUMBER SEED | t_z1.py rand NUMBER SEED | t_z1.py e664 NUMBER SEED"""
import sys, random, time
import numpy as np
from lib3 import *

S18 = Signings(18); S16 = Signings(16); S20 = Signings(20)
def nprime_exc(A, n):
    es = [e for e in divisors(n) if e > 1 and e % 3]
    bad = {e: S18.bad_at(A, e) for e in es}
    sums = S18.sums(); anyb = np.zeros(S18.N, dtype=bool)
    for e in es: anyb |= bad[e]
    Np = np.flatnonzero(anyb & (sums != 0)); exc = set()
    for s in Np:
        D = [e for e in es if bad[e][s]]
        M = [e for e in D if not any(g != e and e % g == 0 for g in D)]
        if len(M) >= 2: exc.add(int(s))
    return set(int(s) for s in Np), exc

def zcount(C16, n):
    r = study(C16, n, S16)
    return int(r['Z'].sum()), (tuple(len(k) for k in r['K']) if r['K'] else ()), (len(r['Y']) if 'Y' in r else 0)

def group44442(A, n):
    """is A one full group (4,4,4,4,2) at a level of 5?"""
    i = 1
    while n % 5 ** i == 0:
        cl = {}
        for a in A: cl[a % 5 ** i] = cl.get(a % 5 ** i, 0) + 1
        if len(cl) > 1: return sorted(cl.values()) == [2, 4, 4, 4, 4]
        i += 1
    return False

def run(C, n, name):
    t0 = time.time()
    r = study(C, n, S20); K = r['K']
    assert [len(k) for k in K] == [16, 2, 2], [len(k) for k in K]
    Y = r['Y']; cs = r['csum']
    A = [C[k] for k in K[0] + K[1]]; A2 = [C[k] for k in K[0] + K[2]]
    Np1, Ex1 = nprime_exc(A, n); Np2, Ex2 = nprime_exc(A2, n)
    # N'(C)
    NpC = np.zeros(S20.N, dtype=bool)
    for d in r['bad']:
        if d % 3 and d > 1: NpC |= r['bad'][d]
    NpC &= ~r['bad'][1]
    def eta(c, pair):
        s = 0
        for pos, k in enumerate(K[0]):
            if (c >> k) & 1: s |= 1 << pos
        for pos, k in enumerate(pair):
            if not (c >> k) & 1: s |= 1 << (16 + pos)      # the opposite sign
        return s
    fib1 = {}; fib2 = {}
    for c in Y:
        c = int(c)
        assert cs[1][c] == cs[2][c] and cs[0][c] != cs[1][c], 'A1'
        e1 = eta(c, K[1]); e2 = eta(c, K[2])
        assert e1 in Np1 and e2 in Np2, 'A2'
        fib1.setdefault(e1, []).append(c); fib2.setdefault(e2, []).append(c)
    two1 = [e for e in fib1 if len(fib1[e]) > 1]; two2 = [e for e in fib2 if len(fib2[e]) > 1]
    assert all(len(v) <= 2 for v in fib1.values()) and all(len(v) <= 2 for v in fib2.values()), 'A3 two-to-one'
    assert all(e in Ex1 for e in two1) and all(e in Ex2 for e in two2), 'A3 Exc'
    assert len(Y) <= len(Np1) + len(Ex1) <= 544 and len(Y) <= len(Np2) + len(Ex2) <= 544, 'A4'
    Z = r['Z']; nZ = int(Z.sum()); nIII = int(r['ZIII'].sum())
    uneq = ~((cs[0] == cs[1]) & (cs[1] == cs[2]))
    inE = Z & ~uneq; inY = np.zeros(S20.N, dtype=bool); inY[Y] = True
    assert not (Z & ~inE & ~inY & ~r['ZIII']).any(), 'A5 cover'
    z16, split16, y16 = zcount([C[k] for k in K[0]], n)
    assert nIII <= 4 * z16 and z16 <= 2226, ('A5 III', nIII, z16)
    if len(Y) > 518: assert group44442(A, n) and group44442(A2, n), 'A6'
    if nZ > 32302: assert len(Y) > 518, 'A6 number'
    if split16 == (6, 6, 4): assert z16 <= 1872 + 336 + y16 and y16 <= 18, ('A7', z16, y16)
    else: assert z16 <= 2208, ('A7', z16, split16)
    if nZ > 32256: assert split16 == (6, 6, 4) and y16 > 0, 'A7 32256'
    assert int(inE.sum()) <= 22880 and nZ <= 22880 + len(Y) + 8904 and nZ <= 32328, 'A5 number'
    yN = int(NpC[Y].sum()) if len(Y) else 0
    print('%s n=%d |Z|=%d E=%d |Y|=%d (in N\'(C): %d) |Z_III|=%d |Z(C16)|=%d |N\'(A)|=%d |Exc(A)|=%d fibres of two: %d ; |N\'(A\')|=%d |Exc(A\')|=%d fibres of two: %d ; %.0fs'
          % (name, n, nZ, int(inE.sum()), len(Y), yN, nIII, z16, len(Np1), len(Ex1), len(two1), len(Np2), len(Ex2), len(two2), time.time() - t0), flush=True)
    return dict(Y=len(Y), yN=yN, two=len(two1) + len(two2), Z=nZ, np=max(len(Np1) + len(Ex1), len(Np2) + len(Ex2)), z16=z16, III=nIII, y16=y16, big=len(Y) > 518)

BX = [13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931]
BY = [10857, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 1716, 12441, 14157, 9867, 13299, 2926, 1573, 9581, 4928]
REC20 = [x for x in [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598] for _ in (0, 1)]
F8C = [261, 978, 978, 1677, 1677, 2115, 2430, 3027, 3027, 4375, 5931, 6076, 8346, 8750, 9078, 9078, 10451, 10620, 10935, 14016]

def crtl(res, mods): return crt(res, mods)

def rand_ms(rng):
    """a structured multiset on Z_3465 = Z_(9*5*7*11): C16 in the class 0 modulo 3, P in 1, P' in 2"""
    def pick(lists): return list(rng.choice(lists))
    # residues modulo 5 of A = C16 + P (18 elements)
    l5 = pick([(4, 4, 4, 4, 2), (4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (4, 4, 4, 3, 3), (10, 2, 2, 2, 2), (8, 4, 2, 2, 2), (5, 5, 4, 2, 2), (6, 6, 2, 2, 2), (18, 0, 0, 0, 0)])
    r5 = [k for k, s in enumerate(l5) for _ in range(s)]
    mode = rng.choice(('ptwo', 'ptwo', 'rand'))
    if mode == 'rand': rng.shuffle(r5)
    else:
        # P = the last class of two, if there is one
        r5 = r5[:]  # the last two entries are the last class
    l7 = pick([(4, 4, 2, 2, 2, 2, 2), (6, 2, 2, 2, 2, 2, 2), (3, 3, 3, 3, 2, 2, 2), (18, 0, 0, 0, 0, 0, 0), (4, 2, 2, 2, 2, 2, 4), (14, 4, 0, 0, 0, 0, 0)])
    r7 = [k for k, s in enumerate(l7) for _ in range(s)]; rng.shuffle(r7)
    l11 = pick([(18,) + (0,) * 10, (18,) + (0,) * 10, (6,) + (1,) * 10 + (2,), (8,) + (1,) * 10, (2,) * 9 + (0, 0)])
    r11 = [k % 11 for k, s in enumerate(l11) for _ in range(s)][:18]
    while len(r11) < 18: r11.append(0)
    rng.shuffle(r11)
    def other(rp, q):
        m = rng.choice(('same', 'same', 'swap', 'rand', 'first'))
        if m == 'same': return [rp[0], rp[1]]
        if m == 'swap': return [rp[1], rp[0]]
        if m == 'first': return [rp[0], rp[0]]
        return [rng.randrange(q), rng.randrange(q)]
    r5 += other(r5[16:18], 5); r7 += other(r7[16:18], 7); r11 += other(r11[16:18], 11)
    r9 = [3 * rng.choice((0, 0, 1, 2)) for _ in range(16)]
    a = 1 + 3 * rng.randrange(3); r9 += [a, rng.choice((a, 1 + 3 * rng.randrange(3)))]
    a = 2 + 3 * rng.randrange(3); r9 += [a, rng.choice((a, 2 + 3 * rng.randrange(3)))]
    return [crtl([r9[k], r5[k], r7[k], r11[k]], [9, 5, 7, 11]) for k in range(20)], 3465

if __name__ == '__main__':
    what = sys.argv[1]; tot = []
    if what == 'fixed':
        tot.append(run(REC20, 2835, 'record20 (section 36 as a class)'))
        tot.append(run(F8C, 14175, "Z20's Fact 8 (c)"))
        tot.append(run(BX, 15015, "R16a's B_X"))
        tot.append(run(BY, 15015, "R16a's B_Y"))
    elif what == 'bx':
        num = int(sys.argv[2]); rng = random.Random(int(sys.argv[3]))
        for it in range(num):
            base = rng.choice((BX, BY)); C = base[:16]; P = base[16:18]
            # P' = {q, q'} in the class 2 modulo 3 with residues modulo 5, 7, 11, 13 taken from p1 or p2
            def mk():
                return crtl([2] + [rng.choice(P) % p for p in (5, 7, 11, 13)], [3, 5, 7, 11, 13])
            B = C + P + [mk(), mk()]
            if sorted(x % 3 for x in B).count(0) != 16: continue
            tot.append(run(B, 15015, 'bx-%d' % it))
    elif what == 'e664':
        num = int(sys.argv[2]); rng = random.Random(int(sys.argv[3]))
        M16 = [0, 0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 10, 11, 12, 13, 14]
        for it in range(num):
            with7 = rng.random() < 0.5; n = 315 if with7 else 45
            def el(c3, r5, r7):
                return crtl([c3, r5, r7], [9, 5, 7]) if with7 else crtl([c3, r5], [9, 5])
            s7 = rng.choice(('zero', 'pairs', 'rand'))
            C = [el(3 * (x % 3), x % 5, 0 if s7 == 'zero' else (k // 2) % 7 if s7 == 'pairs' else rng.randrange(7)) for k, x in enumerate(M16)]
            for c3 in (1, 2):
                a = c3 + 3 * rng.randrange(3); r5 = rng.randrange(5); r7 = rng.randrange(7)
                same = rng.random() < 0.6
                C.append(el(a, r5, r7)); C.append(el(a if rng.random() < 0.8 else c3 + 3 * rng.randrange(3), r5 if same else rng.randrange(5), r7 if same else rng.randrange(7)))
            tot.append(run(C, n, 'e664-%d' % it))
    else:
        num = int(sys.argv[2]); rng = random.Random(int(sys.argv[3]))
        for it in range(num):
            C, n = rand_ms(rng)
            tot.append(run(C, n, 'rand-%d' % it))
    print('SUMMARY %s: multisets %d; with Y not empty %d; largest |Y| %d; largest |Z| %d; with a fibre of two %d; signings of Y in N\'(C), total %d; largest |N\'(A)|+|Exc(A)| %d; largest |Z(C16)| %d; largest |Z_III| %d; with |Y| > 518: %d; with Y(C16) not empty: %d; no assertion failed'
          % (what, len(tot), sum(1 for t in tot if t['Y']), max(t['Y'] for t in tot), max(t['Z'] for t in tot), sum(1 for t in tot if t['two']), sum(t['yN'] for t in tot), max(t['np'] for t in tot), max(t['z16'] for t in tot), max(t['III'] for t in tot), sum(1 for t in tot if t['big']), sum(1 for t in tot if t['y16'])))
