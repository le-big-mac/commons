"""R20h, after the reports: referee r20ha's X2, X and X' (Statement 10 of result.md), asserted on exact counts.
For B = C + P + P' (the classes modulo 3^(j_0)), over all 16777216 signings (cnt24.bad_sets), the program ASSERTS:
 X2   if B is heavy at level i and P u P' lies inside one class modulo 5^i: the signings of S whose eta is bad at 5^i
      (the set S_1) are exactly the signings of S that are bad at 3^(j_0) 5^i
 X    if P is a whole class of A = C + P modulo 5^i (two elements): no signing of S is bad at a 3^(j_0) e with
      3 not dividing e and 5^(i+1) | e; the same for P' and A'
 X'   if B is heavy and P u P' is a class of four: eta and eta' are one-to-one on S, and
      |S| <= p(s^(a)) + t'' + 514, t'' = 8 for A (12,4,2,2,2), 64 for (14,2,2,2,2), 0 otherwise
and then runs sptest.analyse on the same multiset (every assertion of sptest.py).
Families: in (my builds on Z_105, every list and class size), ten (Z_525, the classes of A two and two modulo 25),
eleven (Z_1155, P u P' a class of four, every list with a class of four), u22 (U22's named A on Z_2975 with every two
elements of one class modulo 5 as P, on Z_8925), ref (the multisets of referee r20ha's run-sharp.out and
run-pi1.out, read from its folder), refk (those of its run-kind14.out and run-kind2.out).
usage: sptest5.py FAMILY SEED SECONDS"""
import re, sys, time
import numpy as np
import cnt24
from sptest import analyse, build, show, crt, v3, PC, lvl5, heavy_list, sizes
from lib20h import *
TPP = {(12,4,2,2,2): 8, (14,2,2,2,2): 64}
def xcheck(C, P, Pp, n):
    B = list(C) + list(P) + list(Pp); j0 = 1
    while len(set(b % 3 ** j0 for b in B)) == 1: j0 += 1
    bs = cnt24.bad_sets(B, n); F0 = bs[1]; i = lvl5(B, n); q = 5 ** i
    Np = np.zeros_like(F0); II = np.zeros_like(F0)
    for d in bs:
        if d == 1: continue
        if d % 3: Np |= bs[d]
        elif v3(d) == j0: II |= bs[d]
    Np &= ~F0
    I = np.arange(2048); J = np.arange(4096)
    sC = (12 - 2 * PC[I])[:, None] + (8 - 2 * PC[J & 0xFF])[None, :]; sP = 2 - 2 * PC[(J >> 8) & 3]; sPp = 2 - 2 * PC[(J >> 10) & 3]
    eq = (sC == sP[None, :]) & (sP == sPp)[None, :]
    S = II & ~F0 & ~eq & ~Np; Is, Js = np.nonzero(S); nS = 2 * len(Is)
    n3 = n
    while n3 % 3 == 0: n3 //= 3
    lB, _ = heavy_list(B, n); cB = sizes(B, q); res = {'S': nS, 'listB': lB, 'X2': None, 'X': None, 'Xp': None}
    rP = sorted(p % q for p in P); rPp = sorted(x % q for x in Pp)
    one = rP == rPp and rP[0] == rP[1]
    IA = Is & 0x3FF; JA = ((Is >> 10) & 1) | (((Js & 0x3FF) ^ 0x300) << 1)
    JA2 = ((Is >> 10) & 1) | ((Js & 0xFF) << 1) | ((((Js >> 10) & 3) ^ 3) << 9)
    if lB is not None and one:
        bsA = cnt24.bad_sets(list(C) + list(P), n3, [q]); in1 = bsA[q][IA, JA]; at = bs[3 ** j0 * q][Is, Js]
        assert (in1 == at).all(), 'X2 fails'
        res['X2'] = 2 * int(in1.sum())
    for pair, tag in ((P, 'A'), (Pp, 'A2')):
        other = Pp if tag == 'A' else P
        cA = sizes(list(C) + list(pair), q)
        if pair[0] % q == pair[1] % q and cA[pair[0] % q] == 2:                 # the pair is a whole class of A (or A') modulo 5^i
            k = 0
            for d in bs:
                if d % 3 == 0 and v3(d) == j0 and (d // 3 ** j0) % (5 * q) == 0:
                    assert not bs[d][Is, Js].any(), 'X fails at d = %d (%s)' % (d, tag)
                    k += 1
            res['X'] = (res['X'] or 0) + k
    if lB is not None and one and cB[rP[0]] == 4:
        la = less(lB, lB.index(4), 2); bnd = P22[la] + TPP.get(la, 0) + A22
        for JX in (JA, JA2):
            key = IA.astype(np.int64) * 4096 + JX
            assert len(np.unique(key)) == len(key), 'X\': eta not one-to-one'
        assert nS <= bnd, 'X\': |S| = %d > %d' % (nS, bnd)
        res['Xp'] = bnd; res['listA'] = la
    return res
def one(C, P, Pp, n, label, note, old=True):
    try:
        r = xcheck(C, P, Pp, n)
        o = analyse(C, P, Pp, n, label=label) if old else None
    except AssertionError as ex:
        print('FAIL %s: C = %s, P = %s, P\' = %s on Z_%d (%s)' % (ex, C, P, Pp, n, note), flush=True); raise
    if o is not None: assert o['S'] == r['S']
    print('%s Z_%d: listB %s; placement %s; S %d; X2 %s; X %s; Xbound %s; listA %s; boundS %s; %s; C = %s, P = %s, P\' = %s' % (
        label, n, str(r['listB']).replace(' ', ''), (o['placement'].replace(' ', '') if o else '-'), r['S'], r['X2'], r['X'], r['Xp'], str(r.get('listA')).replace(' ', ''),
        (o.get('boundS') if o else '-'), note, list(C), list(P), list(Pp)), flush=True)
    return r, o
if __name__ == '__main__':
    fam = sys.argv[1]; seed = int(sys.argv[2]); limit = float(sys.argv[3]); rng = np.random.default_rng(seed); t0 = time.time(); done = 0
    print('family %s, seed %d' % (fam, seed), flush=True)
    if fam in ('in', 'ten', 'eleven'):
        jobs = []
        for l in HEAVY24:
            for sa in sorted(set(l), reverse=True):
                if sa < 4: continue
                if fam == 'in':
                    for seven in ('full', 'eq'): jobs.append((105, l, dict(sa=sa, seven=seven)))
                elif fam == 'ten':
                    if max(less(l, l.index(sa), 2)) >= 10: jobs.append((525, l, dict(sa=sa, seven='full', sub25='ten', three='eqpairs')))
                elif sa == 4: jobs.append((1155, l, dict(sa=sa, seven='full')))
        while time.time() - t0 < limit:
            n, l, kw = jobs[done % len(jobs)]
            C, P, Pp = build(rng, n, l, 'in', **kw)
            one(C, P, Pp, n, '%s-%d-%d' % (fam, seed, done), 'seven %s' % kw['seven']); done += 1
    elif fam == 'u22':
        SRC = '/home/agent3/lean/lift-check/even/round24b/u22/named-100.out'
        line = [x for x in open(SRC) if x.startswith('kind 17 at the second level of 5')]; assert len(line) == 1
        A = [int(x) for x in re.search(r'A = \[([0-9, ]+)\] on Z_2975', line[0]).group(1).split(',')]
        for x in range(22):
            for y in range(x + 1, 22):
                if A[x] % 5 != A[y] % 5: continue
                for way in ('25 straight, 119 crosswise', '25 crosswise, 119 straight', 'both straight'):
                    if time.time() - t0 > limit: break
                    C = [crt([0, A[k]], [3, 2975]) for k in range(22) if k not in (x, y)]; P = [crt([1, A[x]], [3, 2975]), crt([1, A[y]], [3, 2975])]
                    a25 = (A[y], A[x]) if way.startswith('25 crosswise') else (A[x], A[y]); a119 = (A[y], A[x]) if '119 crosswise' in way else (A[x], A[y])
                    Pp = [crt([2, a25[0] % 25, a119[0] % 119], [3, 25, 119]), crt([2, a25[1] % 25, a119[1] % 119], [3, 25, 119])]
                    one(C, P, Pp, 8925, 'u22-%d' % done, 'P = elements %d, %d of U22\'s A, P\' modulo %s' % (x, y, way)); done += 1
    elif fam in ('ref', 'refk'):
        D = '/home/agent3/lean/lift-check/even/round24d/referee-r20ha/'
        files = ('run-sharp.out', 'run-pi1.out') if fam == 'ref' else ('run-kind14.out', 'run-kind2.out')
        seen = set()
        for f in files:
            for x in open(D + f):
                m = re.search(r'C = \[([0-9, ]+)\],? P = \[([0-9, ]+)\],? P\' = \[([0-9, ]+)\]', x)
                if not m: continue
                C, P, Pp = ([int(v) for v in m.group(k).split(',')] for k in (1, 2, 3))
                mn = re.search(r'\| n (\d+) ', x); n = int(mn.group(1)) if mn else 5775
                key = (tuple(C), tuple(P), tuple(Pp), n)
                if key in seen or len(C) != 20: continue
                seen.add(key)
                if time.time() - t0 > limit: break
                assert max(C + P + Pp) < n
                one(C, P, Pp, n, '%s-%d' % (fam, done), 'referee r20ha\'s, %s' % f); done += 1
    else: raise SystemExit('unknown family')
    print('multisets counted: %d (each over all 16777216 signings); failed assertions: 0; %.0f s' % (done, time.time() - t0))
