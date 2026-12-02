"""Referee z20bb, second look.  Counts against Statement 7 (b''), Statement 7 (b') and Statement 4 as revised
(the words "k < i" in (i); k = i never; (ii) with the congruences modulo m), with my own counter (rz_lib.py).
Every clause is ASSERTED per multiset through a list of violations that must stay empty (the program ends with
an assertion on the total).   usage: rz2_main.py SEED SECONDS_PER_FAMILY"""
import sys
import io
import time
import random
import contextlib
import numpy as np

_argv = sys.argv[:]
sys.argv = ['x', '5', '0']
with contextlib.redirect_stdout(io.StringIO()):
    import rz_search as S
    import rz_copy as CP
sys.argv = _argv
from rz_lib import analyse, Counter, vp, divisors, structure_of_D, factor, YE_ROW9
MAXYE = {}

seed = int(sys.argv[1])
per = float(sys.argv[2])
rng = random.Random(seed)
EVEN = {(16, 2, 2), (14, 4, 2), (12, 6, 2), (12, 4, 4), (10, 8, 2), (10, 6, 4), (8, 8, 4), (8, 6, 6)}
tot = {}


def add(key, x=1):
    tot[key] = tot.get(key, 0) + x


def lift(B, n):
    """one level of 5 up: all of B in one class modulo 5, its classes modulo 5^j become classes modulo 5^(j+1)"""
    m5 = 5 ** vp(n, 5)
    rest = n // m5
    n2 = 5 * n
    out = []
    for b in B:
        r5 = (1 + 5 * (b % m5)) % (5 * m5)
        rr = b % rest
        M1 = n2 // (5 * m5)
        M2 = n2 // rest
        x = r5 * M1 * pow(M1, -1, 5 * m5) + (rr * M2 * pow(M2, -1, rest) if rest > 1 else 0)
        out.append(x % n2)
    return n2, out


def s4check(ct, U, n, i5, Dres_all, name):
    """Statement 4 for the multiset U (with its Counter ct): every signing with sum != 0 and every divisor
    5^k m (k >= 1, m prime to 15) at which it is bad.  Dres_all: the residues of all of D (in B)."""
    viol = []
    m = len(U)
    assert m % 2 == 0
    cls5 = {}
    for t, b in enumerate(U):
        cls5.setdefault(b % 5 ** i5, []).append(t)
    assert len(cls5) <= 4
    dcl = Dres_all[0] % 5 ** i5 if Dres_all else None
    DU = cls5.get(dcl, [])
    notf0 = ~ct.has(1)
    first_plus = (np.arange(1 << m) & 1) == 0
    for d in ct.divs:
        if d % 3 == 0 or d % 5:
            continue
        k = vp(d, 5)
        mm = d // 5 ** k
        idx = np.nonzero(ct.has(d) & notf0 & first_plus)[0]
        if len(idx) == 0:
            continue
        if k < i5:
            add('S4 pairs with k < i', len(idx))
            if mm == 1 or not ct.has(mm)[idx].all():
                viol.append('S4 (i): k < i and not bad at m > 1')
            continue
        if k == i5:
            add('S4 pairs with k = i', len(idx))
            viol.append('S4: a signing with sum != 0 bad at 5^i m')
            continue
        add('S4 pairs with k > i', len(idx))
        st = structure_of_D(Dres_all, n, i5) if len(Dres_all) == 10 else None
        if len(DU) != 10 or st is None or st[1] != k:
            viol.append('S4 (ii): k > i without ten elements of D in U in a structure at this k (%s, k=%d)' % (st, k))
            continue
        add('S4 (ii) structure ' + st[0], len(idx))
        sub = {}
        for t in DU:
            sub.setdefault(U[t] % 5 ** k, []).append(t)
        others = {}
        for t in range(m):
            if t not in DU:
                others.setdefault(U[t] % 5 ** k, []).append(t)
        for V in others.values():
            if len(V) not in (2, 4):
                viol.append('S4 (ii): a class V of %d elements' % len(V))
        # the congruences modulo m (F4)
        if st[0] == 'a':
            grp = {}
            for t in DU:
                grp.setdefault(U[t] % 5 ** (k - 1), []).append(t)
            for G in grp.values():
                if len(set(U[t] % mm for t in G)) != 1:
                    viol.append('F4 (a): a group of five not congruent modulo m')
        elif st[0] == 'b':
            if len(set(tuple(sorted(U[t] % mm for t in T)) for T in sub.values())) != 1:
                viol.append('F4 (b): the five pairs have not the same two residues modulo m')
        else:
            six = [T for T in sub.values() if len(T) == 6][0]
            sing = [T[0] for T in sub.values() if len(T) == 1]
            if len(set(U[t] % mm for t in sing)) != 1:
                viol.append('F4 (c): the four single elements not congruent modulo m')
            if mm % 7:
                viol.append('S4 (ii) (c): 7 does not divide m')
            else:
                ok7 = False
                for j in range(1, vp(mm, 7) + 1):
                    for b0 in sing:
                        seven = six + [b0]
                        if len(set(U[t] % 7 ** j for t in seven)) == 7 and len(set(U[t] % 7 ** (j - 1) for t in seven)) == 1:
                            ok7 = True
                if not ok7:
                    viol.append('S4 (ii) (c): the six and a single element are not seven classes at a level of 7 in m')
        for s in idx:
            v = ct.vec(s)
            sg = int(v.sum())
            if st[0] in ('a', 'b'):
                if len(set(int(v[t]) for t in DU)) != 1 or sg != 10 * int(v[DU[0]]):
                    viol.append('S4 (ii): signs or sum in the structure ' + st[0])
            else:
                vs = int(v[sing[0]])
                if any(int(v[t]) != vs for t in sing) or any(int(v[t]) != -vs for t in six) or sg != -2 * vs:
                    viol.append('S4 (ii): signs or sum in the structure c')
            for V in others.values():
                if int(v[V].sum()) != 0:
                    viol.append('S4 (ii): a class V with sum != 0')
                w = np.zeros(m, dtype=np.int64)
                w[V] = v[V]
                if not ct.bad_vec(w, mm):
                    viol.append('S4 (ii): eta|V not bad at m')
    return viol


def one(B, n, i5, fam, unions=True):
    r = analyse(B, n, i5)
    viol = list(r['viol'])
    sp = r['split']
    add(fam + ': multisets')
    even = sp in EVEN
    if even:
        add(fam + ': even rows')
        MAXYE[sp] = max(MAXYE.get(sp, 0), r['YE'])
        if r['YE'] > YE_ROW9[sp]:
            viol.append("7 (b'): |Y_E| = %d above the number of the row %s" % (r['YE'], sp))
    # Statement 7 (b''), (b')
    if even:
        if r.get('mixed', 0):
            viol.append("7 (b''): %d signings of Y_E with a pair not of the kind E" % r['mixed'])
        for (s, sums, wits, isE) in r['info']:
            ks = set(vp(e, 5) for e in wits)
            add("7 (b''): signings of Y checked")
            add("7 (b''): of the kind E" if isE else "7 (b''): of the new kind")
            if len(wits) > 1:
                add("7 (b''): signings with several witnesses")
            if len(ks) > 1:
                add("7 (b''): signings with witnesses of several v_5")
            if any(k == i5 for k in ks):
                viol.append("7 (b''): a witness with v_5(e) = i")
            if isE and any(k > i5 for k in ks):
                viol.append("7 (b''): a signing of Y_E with a witness v_5(e) > i")
            if (not isE) and any(k < i5 for k in ks):
                viol.append("7 (b''): a signing of Y_new with a witness v_5(e) < i")
            if sp == (10, 6, 4) and abs(sums[0]) == 10 and sums[1] == sums[0] * 6 // 10 and sums[2] == -sums[0] * 4 // 10:
                add('signings of Y with the sums +-(10, 6, -4)')
                viol.append("7 (b''): a signing of Y with the sums +-(10, 6, -4)")
        if sp == (10, 6, 4):
            add(fam + ': row (10,6,4)')
            if r['Y']:
                add(fam + ': row (10,6,4) with Y not empty')
    # Statement 4 for U = C and for the three unions
    c5 = {}
    for b in B:
        c5.setdefault(b % 5 ** i5, []).append(b)
    Dres = max(c5.values(), key=len)
    viol += s4check(r['ct'], B, n, i5, Dres, 'C')
    add('S4: multisets U checked')
    if unions and even:
        K = r['K']
        for (p, q) in ((0, 1), (0, 2), (1, 2)):
            U = [B[t] for t in K[p] + K[q]]
            ctU = Counter(U, n)
            viol += s4check(ctU, U, n, i5, Dres, 'U')
            add('S4: multisets U checked')
    if viol:
        add('VIOLATIONS')
        print('VIOLATION', fam, n, B, sp, sorted(set(viol)), flush=True)
    return r


def crt(parts):
    n = 1
    for _, mm in parts:
        n *= mm
    x = 0
    for r, mm in parts:
        if mm > 1:
            M = n // mm
            x += (r % mm) * M * pow(M, -1, mm)
    return x % n


def gen1064(rng):
    """the row (10,6,4) with D = K_6 and K_4 together (the only place where Statement 7 (b') leaves a triple)"""
    m5 = rng.choice([25, 25, 125])
    mq = rng.choice([7, 77, 77, 49])
    nl = vp(m5, 5) - 1
    struct = rng.choice(['b', 'b', 'a', 'c', 'rand'])
    if struct == 'a' and nl < 2:
        struct = 'b'
    d1 = {'b': [0, 0, 1, 1, 2, 2, 3, 3, 4, 4], 'c': [0, 0, 0, 0, 0, 0, 1, 2, 3, 4], 'a': [0] * 5 + [1] * 5,
          'rand': [rng.randrange(5) for _ in range(10)]}[struct]
    digs = []
    for idx in range(10):
        dg = [d1[idx]]
        if struct == 'a':
            dg.append(idx % 5)
        while len(dg) < nl:
            dg.append(0 if rng.random() < 0.7 else rng.randrange(5))
        digs.append(dg[:nl])
    order = list(range(10))
    mode = rng.choice(['shuffle', 'aligned', 'aligned2'])
    if mode == 'shuffle':
        rng.shuffle(order)
    elif mode == 'aligned2':
        order = [0, 2, 4, 6, 8, 1, 3, 5, 7, 9]
    # the first six go to K_6, the last four to K_4
    elems = []
    for pos, idx in enumerate(order):
        r5 = sum(x * 5 ** (1 + lev) for lev, x in enumerate(digs[idx]))
        elems.append([1 if pos < 6 else 2, r5])
    sizes = rng.choice([(4, 4, 2), (4, 3, 3)])
    for ci, sz in enumerate(sizes, start=1):
        dg0 = [rng.randrange(5) for _ in range(nl)]
        same = rng.random() < 0.8
        for _ in range(sz):
            dg = dg0 if same else [rng.randrange(5) for _ in range(nl)]
            elems.append([0, ci + sum(x * 5 ** (1 + lev) for lev, x in enumerate(dg))])
    K10 = [e for e in elems if e[0] == 0]
    K6 = [e for e in elems if e[0] == 1]
    K4 = [e for e in elems if e[0] == 2]
    ov = rng.choice(['o1', 'o1b', 'o2', 'o3', 'o4']) if mq % 11 == 0 else rng.choice(['o1', 'o1b', 'o3', 'o4'])
    c7 = list(range(7))
    rng.shuffle(c7)
    base = rng.randrange(mq)
    hi = base - base % 7

    def r7(x):
        return (hi + x) % mq
    if ov in ('o1', 'o1b'):
        # K_10 and K_4 together (2^7) modulo 7
        slots = [x for x in range(7) for _ in range(2)]
        rng.shuffle(slots)
        for e, x in zip(K10 + K4, slots):
            e.append(r7(x))
        a = [sum(1 for e in K10 if e[2] % 7 == r7(x) % 7) for x in range(7)]
        if ov == 'o1b' and all(v <= 2 for v in a):
            # K_10 and K_6 together (4,2^6) modulo 7
            j0 = rng.randrange(7)
            res = [x for x in range(7) for _ in range(2 - a[x])] + [j0, j0]
            rng.shuffle(res)
            for e, x in zip(K6, res):
                e.append(r7(x))
        else:
            for e in K6:
                e.append(rng.choice(K10 + K4)[2])
    elif ov == 'o2':
        # K_10 and K_6 together (6,1^10) at 11, the six with a single element (1^7) at 7
        cq = list(range(11))
        rng.shuffle(cq)
        beta = c7[6]
        for pos, e in enumerate(K6):
            e.append(crt([(c7[pos], 7), (cq[0], 11)]) % mq if mq == 77 else c7[pos])
        for pos, e in enumerate(K10):
            e.append(crt([(beta, 7), (cq[1 + pos], 11)]) % mq)
        for e in K4:
            e.append(rng.choice([K10[0][2], K6[0][2], rng.randrange(mq)]))
    elif ov == 'o3':
        for e in elems:
            e.append(base)
    else:
        pal = [rng.randrange(mq) for _ in range(2)]
        for e in elems:
            e.append(rng.choice(pal))
    n = 3 * m5 * mq
    B = [crt([(kc, 3), (r5 % m5, m5), (rq % mq, mq)]) for (kc, r5, rq) in elems]
    return n, B


t_all = time.time()
# 0. the two further multisets of my first report (they stand in rz_search-2.out), written out and counted again
TWO = [('3-split (9,7,4), sizes (10,4,3,3), D five and five in two classes of C', 3675,
        [1285, 3490, 2020, 2755, 550, 2510, 3245, 305, 1040, 1775, 3006, 3006, 556, 556, 3042, 592, 1817, 948, 2173, 3398]),
       ('3-split (10,7,3), sizes (9,4,4,3)', 3675,
        [425, 1160, 3365, 2030, 1895, 3500, 1895, 1895, 425, 3591, 3591, 1141, 1141, 2847, 2847, 2847, 2847, 348, 1573, 2798])]
for name, n, B in TWO:
    r = analyse(B, n, 1)
    ws = sorted(set(e for (_, _, w, _) in r['info'] for e in w))
    print('TWO:', name, B, 'on Z_%d:' % n, '3-split', r['split'], 'sizes modulo 5', r['sizes5'], '|Z(C)| =', r['Z'], '|Y(C)| =', r['Y'],
          'of them with a pair of the kind E:', r['YE'], 'with none:', r['Ynew'], 'witness e:', ws, flush=True)

FAMS = [('search i=1', lambda: (S.gen(rng), 1)), ('search i=2', None), ('copy', None), ('copy lifted to i=2', None), ('row (10,6,4), D = K_6 with K_4', None)]
for fam in ['search i=1', 'search i=2', 'copy', 'copy lifted to i=2', 'row (10,6,4), D = K_6 with K_4']:
    t0 = time.time()
    while time.time() - t0 < per:
        if fam == 'search i=1':
            S.I5 = 1
            g = S.gen(rng)
            if g is None:
                continue
            one(g[1], g[0], 1, fam)
        elif fam == 'search i=2':
            S.I5 = 2
            g = S.gen(rng)
            if g is None:
                continue
            one(g[1], g[0], 2, fam)
        elif fam == 'copy':
            g = CP.gen(rng)
            if g is None:
                continue
            one(g[1], g[0], 1, fam)
        elif fam == 'copy lifted to i=2':
            g = CP.gen(rng)
            if g is None or g[0] % 125 == 0:
                continue
            n2, B2 = lift(g[1], g[0])
            one(B2, n2, 2, fam)
        else:
            n, B = gen1064(rng)
            one(B, n, 1, fam)
    print('family', fam, 'done; %ds' % (time.time() - t0), flush=True)
for k in sorted(tot):
    print('COUNT', k, tot[k])
print('largest |Y_E| met by row (asserted: at most 32, 48, 30, 48, 0, 8, 0, 2, also with ten elements of D):', sorted(MAXYE.items(), reverse=True))
assert tot.get('VIOLATIONS', 0) == 0
print('no violation in any multiset (asserted); %ds' % (time.time() - t_all))
