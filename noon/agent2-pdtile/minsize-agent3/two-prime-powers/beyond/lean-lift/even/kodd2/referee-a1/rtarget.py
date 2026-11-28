# Referee: large decorations on moduli PRIME TO 3 in the new case of Lemma 3, the hypothesis certified by an explicit
# signing with a value at a composite e = p^2 q (checked by reduction modulo Phi_e, exact integers), the prime part
# computed exactly from E mod p^b and E* mod p^(b'') by rows of class sums (rlib.Vals on the prime power modulus:
# values at the p^i depend on the residues modulo p^b only).
import sys, math, random, time
from fractions import Fraction as F
from collections import Counter
from rlib import *

stats = Counter()
fails = []
maxima = {}


def note_max(key, val, info):
    if key not in maxima or val > maxima[key][0]:
        maxima[key] = (val, info)


def fail(tag, info):
    fails.append((tag, info))
    stats['FAIL ' + tag] += 1
    print('FAIL', tag, info, flush=True)


def value_at(elems, signs, e):
    """exact: does sum eps_b zeta_e^b equal an integer? returns (exists, v)."""
    T = redtable(e)
    vec = np.zeros(T.shape[1], dtype=np.int64)
    for b, s in zip(elems, signs):
        vec += s * T[b % e]
    return (not vec[1:].any()), -int(vec[0])


def nrows(E, m):
    c = Counter(x % m for x in E)
    return math.prod(n + 1 for n in c.values())


def check_part(E, M, b1, b2, p, cert=None, kind=''):
    """cert: None, or (which, e) meaning: a signing of E ('E') or of E* ('S') with a value at e, p^(i1+1) | e, was verified."""
    r = len(E)
    b = factor(M)[p]
    M2 = math.gcd(M, b1 - b2)
    b2p = factor(M2).get(p, 0)
    Erest = list(E)
    Erest.remove(b2 % M)
    P = p ** b
    V = Vals([x % P for x in E], P)
    P2 = p ** b2p
    Vs = Vals([x % P2 for x in Erest], P2)
    info = (kind, tuple(sorted(E)), M, b1, b2, p)
    stats['prime parts (p=%d, M=%d)' % (p, M)] += 1
    fp = F(1, 2 ** (p - 2))
    qp = F(1, 2 ** (p - 1) - 1)
    hp = fp * fp * qp / 2
    pw = [p ** i for i in range(1, b + 1)]
    Op = F(V.K(divs=pw, parity='other'), V.tot)
    A = {i: F(V.count(V.new(p ** i) & V.other(p ** i)), V.tot) for i in range(1, b + 1)}
    Bq = {i: (F(Vs.count(Vs.new(p ** i) & Vs.same(p ** i)), Vs.tot) if i <= b2p else F(0)) for i in range(1, b + 1)}
    part = Op + sum(Bq.values()) / 2
    lv, kk = live_levels([x % P for x in E], P, p)
    sj = single_structure([x % P for x in E], P, p)
    note_max(('part/f', p), part / fp, info)
    if Op > sum(A.values()):
        fail('gamma', info)
    for i in range(1, b + 1):
        if A[i] > 0 or Bq[i] > 0:
            if i not in lv:
                fail('P1 live', (info, i))
            else:
                j = lv.index(i) + 1
                if kk[i] < 1 + (j - 1) * (p - 1) or A[i] > F(1, 2 ** (kk[i] - 1)) * fp or Bq[i] > F(1, 2 ** (kk[i] - 1)) * fp * fp:
                    fail('P1', (info, i))
                if j >= 2:
                    stats['positive A or B at rank >= 2'] += 1
        if A[i] * Bq[i] != 0:
            fail('A*B', (info, i))
    if part > fp:
        fail('TA', (info, part))
    if (part == fp) != (sj is not None):
        fail('EQ', (info, part, sj))
    if sj is None and part > F(3, 4) * fp:
        fail('TA 3/4', (info, part))
    if sj is None:
        note_max(('part/f without the single structure', p), part / fp, info)
    if not lv:
        stats['no live level'] += 1
        if part != 0:
            fail('no live level', info)
        if cert:
            fail('certificate without a live level?', info)
        return
    i1 = lv[0]
    k = kk[i1]
    a, bb = A[i1], Bq[i1]
    if Op > a + qp * fp or sum(Bq.values()) / 2 > bb / 2 + hp:
        fail('L2i', info)
    hyp_pp = any(V.has_value(p ** i) for i in range(i1 + 1, b + 1)) or any(Vs.has_value(p ** i) for i in range(i1 + 1, b2p + 1))
    if cert:
        which, e = cert
        if e % p ** (i1 + 1) != 0:
            fail('certificate at a divisor without p^(i1+1)', (info, e, i1))
            cert = None
    hyp = hyp_pp or bool(cert)
    if a == 0:
        case = 'A=0,B>0' if bb > 0 else 'A=B=0'
        if part > 2 * qp * fp:
            fail('L2ii', info)
    elif k >= 2:
        case = 'A>0,k>=2'
        if part > (F(1, 2) + qp) * fp + hp:
            fail('L2iii', info)
    else:
        case = 'A>0,k=1'
        pj = p ** (i1 - 1)
        if any(x % pj for x in E):
            fail('L2iv zero class', info)
        n = [sum(1 for x in E if x % (pj * p) == t * pj) for t in range(1, p)]
        if any(x % 2 == 0 for x in n):
            fail('L2iv odd', info)
        best = min(math.prod(cn(n[t]) for t in range(p - 1) if t != t0) for t0 in range(p - 1))
        exact = sum(math.prod(Pn(nt, u) for nt in n) for u in range(-max(n), max(n) + 1))
        if a > best or a > exact:
            fail('L2iv bound', info)
        if hyp:
            if a > F(3, 8) ** (p - 2):
                fail('L3 A', (info, a))
            if part > F(473, 960) * fp:
                fail('L3 473/960', (info, part))
            t2 = None
            if (b2 % (pj * p)) % pj == 0 and (b2 % (pj * p)) != 0:
                t2 = (b2 % (pj * p)) // pj
            small = [t for t in range(1, p) if n[t - 1] < 3]
            if any(t != t2 for t in small):
                fail('L3 n_t >= 3 off t_2', (info, n, t2))
            if cert and cert[0] == 'E' and small:
                fail('L3 n_t >= 3 (value of E)', (info, n))
            key = 'L3 new case (A>0,k=1) p=%d M=%d' % (p, M)
            stats[key] += 1
            if cert:
                stats[key + ', certified through composite e=%d for %s' % (cert[1], 'D deg' if cert[0] == 'E' else 'D*')] += 1
                if not hyp_pp:
                    stats[key + ', and NO value at any deeper power of p (composite e only)'] += 1
            note_max(('L3 new case part/f', p), part / fp, info)
            note_max(('L3 new case A/(3/8)^(p-2)', p), a / F(3, 8) ** (p - 2), info)
        if not hyp_pp:
            # no value of E or E* at a deeper POWER of p: then O_p and the B_(p^i) are as in Theorem A's last case
            stats['A>0,k=1, no value at a deeper power of p'] += 1
            if Op != exact or any(v != 0 for v in Bq.values()):
                fail('TA last case', (info, Op, exact))
    stats['case at the first live level: ' + case] += 1
    if hyp:
        stats['L3 hypothesis holds: ' + case] += 1
        if part > F(137, 240) * fp:
            fail('L3', (info, part))
        note_max(('L3 part/f ' + case, p), part / fp, info)
    if sj is not None:
        stats['single structure'] += 1
        if hyp or Op != fp or any(v != 0 for v in Bq.values()):
            fail('single structure consequences', info)


def crt(x, P, c, q):
    # y = x mod P, y = c mod q
    return (x + P * ((c - x) * pow(P, -1, q) % q)) % (P * q)


def build(p, q, rng, scale=0):
    """E on Z_(p^2 q) (times p^scale), classes modulo p shaped so that a value exists at e = p^2 q."""
    P = p * p
    M = P * q
    E, sgnE, sgnS = [], [], []  # signs for the certificate of E, of E* (None where not vanishing)
    okE, okS = True, True
    marked = None
    markclass = rng.choice(['copies', 'copies', 'qsetpair', 'inner', 'pairincopy', 'far'])
    tm = rng.randrange(1, p)
    for t in range(1, p):
        if t == tm and markclass == 'copies':
            ncop = rng.choice([3, 3, 3, 5])
            x = crt(t + p * rng.randrange(p), P, rng.randrange(q), q)
            E += [x] * ncop
            sgnE += [1] * ncop
            okE = False  # an odd number of copies of one residue never vanishes
            sgnS += [1, -1] * ((ncop - 1) // 2) + [None]  # the last copy is b2, removed
            marked = (x, x)
            continue
        typ = rng.choice(['fan', 'qset', 'qset', 'fan+pair', 'qset+pair'] if p == 5 else ['qset', 'qset', 'qset', 'fan', 'qset+pair'])
        if typ.startswith('fan'):
            c = rng.randrange(q)
            cls = [crt(t + p * s, P, c, q) for s in range(p)]
        else:
            s0 = rng.randrange(p)
            cls = [crt(t + p * s0, P, c, q) for c in range(q)]
        E += cls
        sgnE += [1] * len(cls)
        sgnS += [1] * len(cls)
        if typ.endswith('+pair'):
            x = crt(t + p * rng.randrange(p), P, rng.randrange(q), q)
            E += [x, x]
            sgnE += [1, -1]
            sgnS += [1, -1]
            if t == tm and markclass == 'pairincopy':
                marked = (x, x)
                sgnS[-1] = None
                okS = False
        if t == tm and markclass == 'qsetpair' and not typ.startswith('fan') and marked is None:
            marked = (cls[0], cls[1])  # differ modulo q only: M2 = p^2
            okS = False  # E* lives on Z_(p^2): no composite e
    inner = rng.choice(['none', 'zero', 'psingles', 'psingles+zero', 'pairs'])
    if markclass == 'inner' or marked is None and markclass != 'far':
        E += [0, 0]
        sgnE += [1, 1]
        sgnS += [1, None]
        marked = (0, 0)
    if inner in ('zero', 'psingles+zero'):
        E += [0]
        sgnE += [1]
        sgnS += [1]
    if inner.startswith('psingles'):
        for t in range(1, p):
            E.append(crt(p * t, P, 0, q))
            sgnE.append(1)
            sgnS.append(1)
    if inner == 'pairs':
        for _ in range(rng.randrange(1, 3)):
            x = crt(p * rng.randrange(p), P, rng.randrange(q), q)
            E += [x, x]
            sgnE += [1, -1]
            sgnS += [1, -1]
    if marked is None:
        i, j = rng.sample(range(len(E)), 2)
        marked = (E[i], E[j])
        okS = False
    if scale:
        f = p ** scale
        E = [x * f for x in E]
        marked = (marked[0] * f, marked[1] * f)
        M *= f
    return E, M, marked, sgnE, sgnS, okE, okS


if __name__ == '__main__':
    p, q, seed, limit = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    scale = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    maxrows = int(sys.argv[6]) if len(sys.argv) > 6 else 300000
    rng = random.Random(seed)
    t0 = time.time()
    sizes = Counter()
    while time.time() - t0 < limit:
        E, M, (b1, b2), sgnE, sgnS, okE, okS = build(p, q, rng, scale)
        P = p ** factor(M)[p]
        if nrows(E, P) > maxrows:
            stats['skipped: too many rows'] += 1
            continue
        e = M  # = p^(2+scale) q ; with scale, zeta^(p^scale) has order p^2 q
        cert = None
        if okE:
            ex, v = value_at(E, sgnE, e)
            if not ex:
                fail('builder: no value of E at e', (E, M, sgnE))
            else:
                cert = ('E', e)
        M2 = math.gcd(M, b1 - b2)
        if cert is None and okS and M2 == M:
            Es = [x for x, s in zip(E, sgnS) if s is not None]
            ss = [s for s in sgnS if s is not None]
            assert len(Es) == len(E) - 1
            ex, v = value_at(Es, ss, e)
            if not ex:
                fail('builder: no value of E* at e', (E, M, sgnS))
            else:
                cert = ('S', e)
        stats['decorations built (p=%d, M=%d)' % (p, M)] += 1
        sizes[len(E)] += 1
        check_part(E, M, b1, b2, p, cert, 'target')
        if q >= 5 and nrows(E, q) <= maxrows and nrows([x for x in E if x != b2] + [b2] * (E.count(b2) - 1), q) <= maxrows:
            check_part(E, M, b1, b2, q, None, 'target, the other prime')
    print('== targeted p=%d q=%d seed=%d scale=%d' % (p, q, seed, scale))
    print('  sizes of the decorations: min %d max %d' % (min(sizes), max(sizes)))
    for k in sorted(stats):
        print('  %-100s %d' % (k, stats[k]))
    for k in sorted(maxima, key=str):
        v, info = maxima[k]
        print('  max', k, v, float(v), 'r=%d' % len(info[1]), info if len(info[1]) <= 40 else info[:1] + info[2:])
    print('  failures:', len(fails), flush=True)
