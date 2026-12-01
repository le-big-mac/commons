# The main referee's own short check (uses the second counter cb_lib.Count, written by copy COUNTS-B from the definition).
# 1. the multiset with 237842 on Z_37182145 (found by copy COUNTS-A with ITS counter): recount with the other counter.
# 2. the multiset on Z_35 with |N_7| = 49132 (heavy at 7, not heavy at 5): recount.
# 3. Lemma D23 signing by signing: Bad = X u N u Y, |X| = 705432, eta maps Y into N'(D), on multisets with 3-split (21,1,1).
import sys, random, time
import numpy as np
from cb_lib import Count, divisors, cnt

t0 = time.time()
which = sys.argv[1]

if which == 'a':
    n = 37182145
    B = [5717712, 6770764, 7599865, 8530555, 11623325, 11783835, 11809270, 12422060, 12713750, 14254075, 17272255,
         17287725, 23098075, 23874851, 24863223, 26151125, 26780705, 27064290, 30719360, 33067125, 34744255, 35429680,
         35540780]
    assert len(B) == 23
    C = Count(B, n)
    tot = np.zeros(C.size, dtype=bool)
    least = {}
    for d in divisors(n):
        if d == 1:
            continue
        b = C.bad(d)
        new = b & ~tot
        k = cnt(new)
        if k:
            least[d] = k
        tot |= b
        C._bad.pop(d, None)
    print('Z_%d: bad signings %d ; by least divisor %s ; seconds %.1f' % (n, cnt(tot), least, time.time() - t0), flush=True)
    n = 35
    B = [4, 4, 4, 9, 11, 11, 11, 11, 14, 18, 18, 19, 24, 25, 25, 25, 25, 29, 32, 32, 32, 32, 34]
    C = Count(B, n)
    print('Z_35: classes mod 7 %s mod 5 %s ; bad at 5: %d ; bad at 7: %d ; bad at 35: %d ; bad at 7 or 35: %d ; all: %d' % (
        sorted([sum(1 for b in B if b % 7 == r) for r in range(7)], reverse=True),
        sorted([sum(1 for b in B if b % 5 == r) for r in range(5)], reverse=True),
        cnt(C.bad(5)), cnt(C.bad(7)), cnt(C.bad(35)), cnt(C.bad(7) | C.bad(35)), cnt(C.bad(5) | C.bad(7) | C.bad(35))), flush=True)

if which == 'd':
    seed = int(sys.argv[2]); secs = float(sys.argv[3])
    rnd = random.Random(seed)
    nm = 0; nY = 0; maxY = 0; kinds = {}
    brief = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155,
             108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970,
             81964155, 88174800]
    propx = [6933990, 16166150, 16418535, 19702155, 21609000, 34575015, 42687480, 48939345, 51765714, 60920860, 61056996,
             67301325, 72645573, 72722925, 76271580, 88174800, 93525432, 95708250, 97899360, 108263265, 109108545,
             109783800, 109793970]
    while time.time() - t0 < secs:
        kind = rnd.choice(['brief', 'propx', 'rand105', 'rand315', 'rand1155'])
        if kind in ('brief', 'propx'):
            n = rnd.choice([105, 1155, 15015])
            B = [b % n for b in (brief if kind == 'brief' else propx)]
            for _ in range(rnd.choice([0, 0, 1, 2])):      # change the residue of one element modulo one prime other than 3
                j = rnd.randrange(23); p = rnd.choice([q for q in (5, 7, 11, 13) if n % q == 0])
                B[j] = (B[j] + (n // p) * rnd.randrange(1, p)) % n
            j0 = 1
        else:
            n = {'rand105': 105, 'rand315': 315, 'rand1155': 1155}[kind]
            j0 = 2 if n == 315 else 1
            m35 = n // (3 ** j0)
            pool = [rnd.randrange(m35) for _ in range(rnd.choice([3, 4, 6, 9]))]
            def el(r3):
                r = rnd.choice(pool) if rnd.random() < 0.8 else rnd.randrange(m35)
                # CRT: x = r3 mod 3^j0, x = r mod m35
                for x in range(r, n, m35):
                    if x % (3 ** j0) == r3:
                        return x
            if j0 == 1:
                rs = [0] * 21 + [1, 2]
            else:
                rs = [1] * 21 + [4, 7]          # one class modulo 3, classes (21,1,1) modulo 9
            B = [el(r3) for r3 in rs]
        # order: C (21), then u1, u2
        q3 = 3 ** j0
        cls = {}
        for b in B:
            cls.setdefault(b % q3, []).append(b)
        sizes = sorted(len(v) for v in cls.values())
        assert sizes == [1, 1, 21], sizes
        if j0 > 1:
            assert len(set(b % (q3 // 3) for b in B)) == 1
        Cc = [v for v in cls.values() if len(v) == 21][0]
        us = [v[0] for v in cls.values() if len(v) == 1]
        Bo = Cc + us
        D = Cc + [us[0]]
        CB = Count(Bo, n); CD = Count(D, n)
        size = CB.size
        X = CB.bad(q3)
        N = np.zeros(size, dtype=bool); Y = np.zeros(size, dtype=bool); other = np.zeros(size, dtype=bool); allbad = np.zeros(size, dtype=bool)
        for d in divisors(n):
            if d == 1:
                continue
            b = CB.bad(d)
            allbad |= b
            v = 0
            dd = d
            while dd % 3 == 0:
                dd //= 3; v += 1
            if v == 0:
                N |= b
            elif v == j0:
                if dd > 1:
                    Y |= b
            else:
                other |= b
        Y &= ~X
        assert cnt(X) == 705432, cnt(X)
        assert not (other & ~N).any(), 'a signing bad at a divisor with another power of 3 is outside N'
        assert not (allbad & ~(X | N | Y)).any()
        ND = np.zeros(CD.size, dtype=bool)
        for e in divisors(n // q3):
            if e > 1:
                ND |= CD.bad(e)
        ND &= ~CD.bad_items(CD.all_items, 1)
        I = np.nonzero(Y)[0]
        b20 = (I >> 20) & 1; b21 = (I >> 21) & 1
        assert (b20 == b21).all(), 'a signing of Y with different signs on u1, u2'
        J = (I & ((1 << 20) - 1)) | ((1 - b20) << 20)
        assert ND[J].all(), 'eta does not map Y into N prime of D'
        assert len(set(J.tolist())) == len(J)
        total = cnt(allbad)
        assert total <= 705432 + cnt(N) + cnt(ND)
        nm += 1; kinds[kind] = kinds.get(kind, 0) + 1
        if len(I):
            nY += 1
        maxY = max(maxY, 2 * len(I))
    print('Lemma D23 signing by signing: seed %d, %.0f s: multisets %d %s ; with Y not empty: %d ; largest |Y| %d ; ASSERTED in each: |X| = 705432; '
          'Bad = X u N u Y; signings bad at other powers of 3 lie in N; on Y the signs of u1 and u2 agree; eta(Y) inside N\'(D), one-to-one; '
          'count <= 705432 + |N(B)| + |N\'(D)|. No assertion failed.' % (seed, time.time() - t0, nm, kinds, nY, maxY), flush=True)
