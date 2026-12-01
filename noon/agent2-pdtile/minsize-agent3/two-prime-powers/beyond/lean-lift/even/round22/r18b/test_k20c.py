"""R18b: Fact K20 and the sentences on Exc of Lemma F22 (F.3), (F.4) (i), on multisets of TWENTY elements, exactly over
all signings (lib22.py, counter exactn.py).  Kinds: 'k11', 'k13' (a full group at the level of 11 or 13 with single
elements congruent modulo 7; the builders are R16b's, from its test_e20.py, with R = 0), 'rand', and two named multisets
(R16b's referee's on Z_1001 with the kinds 11 and 13 together; R16a's Remark U20 on Z_455); each built multiset also
with a structure of 5 laid over it (one full group (4,4,4,4,4), (6,4,4,4,2), (8,4,4,2,2), (6,6,4,2,2), or four classes,
or at random), on 5 times the modulus.
ASSERTED for every multiset A: |E(A)| <= 128; Fact K20 (each signing of E(A) has ONE minimal divisor prime to 15; it has
its top levels live; its form and the sum by kind); every signing of Exc(A) is bad at a multiple of 5 with its top
levels live; if A is one full group at a level of 5 with five even sizes of at most 8: N'(A) = Pure u E(A), Exc(A)
lies in Pure and E, is empty if a class has two elements, and has at most the two constant signings under (4,4,4,4,4);
if all classes of 5 are even and one of the five is missed (one class modulo 5^(i-1), four classes modulo 5^i): N'(A) = E(A), Exc(A) empty.
usage: test_k20.py SEED SECONDS"""
import sys, time, random, math
from collections import Counter
import numpy as np
import lib22
from lib22 import exactn

seed = int(sys.argv[1]); secs = float(sys.argv[2]); rnd = random.Random(seed); t0 = time.time()
STAT = Counter(); MAXV = {}; FAILS = 0


def check(cond, name, info):
    global FAILS
    STAT['asserted ' + name] += 1
    if not cond:
        FAILS += 1
        print('FAIL %s %s' % (name, info), flush=True)


def mx(k, v):
    if k not in MAXV or v > MAXV[k]:
        MAXV[k] = v


def crt(res, mods):
    n = math.prod(mods); x = 0
    for r, m in zip(res, mods):
        M = n // m; x += r * M * pow(M, -1, m)
    return x % n


def build():
    kind = rnd.choice(['k11', 'k11', 'k13', 'k13', 'rand'])
    if kind == 'k11':
        big = rnd.choice([(10,), (6, 5), (8, 3), (6, 3, 3)])
        k = 11 - len(big); cls = rnd.sample(range(11), 11); r0 = rnd.randrange(7); oth = [r for r in range(7) if r != r0]; rnd.shuffle(oth)
        E = [(cls[len(big) + t], r0) for t in range(k)]
        for t, sz in enumerate(big):
            if sz == 3: pat = [r0, oth[0], oth[0]]
            elif sz == 5: pat = [r0, oth[0], oth[0], oth[1], oth[1]]
            elif sz == 6: pat = oth[:6]
            elif sz == 8: pat = rnd.choice([[r0, r0] + oth[:6], oth[:6] + [oth[0], oth[0]]])
            elif sz == 10: pat = rnd.choice([[r0] * 4 + oth[:6], [r0, r0, oth[0], oth[0], oth[0]] + oth[1:6], oth[:6] + [oth[0], oth[0], oth[1], oth[1]]])
            if rnd.random() < 0.1: pat[rnd.randrange(len(pat))] = rnd.randrange(7)
            E += [(cls[t], r) for r in pat]
        return kind, [crt(e, [11, 7]) for e in E], 77
    if kind == 'k13':
        big = rnd.choice([(8,), (6, 3)]); k = 13 - len(big); cls = rnd.sample(range(13), 13); r0 = rnd.randrange(7); oth = [r for r in range(7) if r != r0]; rnd.shuffle(oth)
        E = [(cls[len(big) + t], r0) for t in range(k)]
        for t, sz in enumerate(big):
            pat = [r0, oth[0], oth[0]] if sz == 3 else oth[:6] if sz == 6 else rnd.choice([[r0, r0] + oth[:6], oth[:6] + [oth[0], oth[0]]])
            E += [(cls[t], r) for r in pat]
        return kind, [crt(e, [13, 7]) for e in E], 91
    n = rnd.choice([77, 91, 1001]); m = rnd.choice([10, 12, 14, 20]); base = [rnd.randrange(n) for _ in range(m)]
    return kind, [base[i % m] for i in range(20)], n


FIVE = [(4, 4, 4, 4, 4), (4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (8, 4, 4, 2, 2), (6, 6, 4, 2, 2), (8, 6, 2, 2, 2), (6, 6, 4, 4), (8, 4, 4, 4), 'rand']


def with_five(B, n):
    s = rnd.choice(FIVE)
    if s == 'rand':
        r5 = [rnd.randrange(5) for _ in B]
    else:
        perm = rnd.sample(range(5), 5)
        r5 = [perm[t] for t, sz in enumerate(s) for _ in range(sz)]
        if rnd.random() < 0.7:
            rnd.shuffle(r5)
    return [crt((b, r), [n, 5]) for b, r in zip(B, r5)], 5 * n, s


def analyse(A, n, tag):
    info = (tag, n, A)
    dat = lib22.nprime_data(A, n)
    e = int(dat['E'].sum()); npr = int(dat['Np'].sum())
    check(e <= 128, 'E20 |E(A)| <= 128', info)
    mx('E(A)', e); mx('N\'(A)', npr)
    # Fact K20+ (added after the reports): the signings of sum 0
    f0 = dat['F0']
    for d_, idx_ in dat['sets'].items():
        if d_ > 1 and d_ % 5 and lib22.top_live(A, n, d_):
            hit = int(f0[idx_].sum())
            if d_ == 7 ** lib22.vp(d_, 7):
                if hit:
                    STAT['[number] multisets with a signing of sum 0 bad at a power of 7 with its level live'] += 1
            else:
                check(hit == 0, 'A: K20+ no signing of sum 0 is bad at a divisor prime to 15 with its top levels live that is not a power of 7', (info, d_, hit))
                STAT['[number] divisors prime to 15 with top levels live, not powers of 7, looked at for sum 0'] += 1
    idx = np.flatnonzero(dat['E'])
    kinds = set()
    if len(idx):
        cnt, mins = lib22.minimal_counts(dat, idx, only15=True)
        check(bool(np.all(cnt == 1)), 'K20 chain: one minimal divisor prime to 15', info)
        sm = lib22.ssum(idx, range(20))
        for d, mn in mins.items():
            if not mn.any():
                continue
            q = max(exactn.factor(d)); kinds.add(q)
            allowed = {7: (14,), 11: (4, 18), 13: (6, 20)}.get(q, ())
            check(bool(np.all(np.isin(np.abs(sm[mn]), allowed))), 'K20 sums by kind', (info, d))
            check(lib22.top_live(A, n, d), 'K20 a minimal divisor has its top levels live', (info, d))
            if q == 7:
                check(d == 7 ** lib22.vp(d, 7), 'K20 kind 7: a power of 7', (info, d))
            else:
                check(lib22.vp(d, 7) >= 1 and d == q ** lib22.vp(d, q) * 7 ** lib22.vp(d, 7), 'K20 kinds 11, 13: q^c 7^m, m >= 1', (info, d))
            for v_ in set(np.abs(sm[mn]).tolist()):
                STAT['[number] multisets with a signing of kind %d and sum +-%d' % (q, v_)] += 1
    for q in kinds:
        STAT['[number] multisets with kind %d' % q] += 1
    if len(kinds) >= 2:
        STAT['[number] multisets with two kinds'] += 1
    # Exc
    idn = np.flatnonzero(dat['Np'])
    exc = 0
    if len(idn):
        cnt, mins = lib22.minimal_counts(dat, idn, only15=False)
        isx = cnt >= 2
        exc = int(isx.sum())
        if exc:
            STAT['[number] multisets with Exc not empty'] += 1
            m5 = np.zeros(len(idn), dtype=bool)
            for d, mn in mins.items():
                if d % 5 == 0:
                    check(lib22.top_live(A, n, d) or not mn.any(), 'a minimal divisor has its top levels live', (info, d))
                    m5 |= mn
            check(bool(np.all(m5[isx])), 'K20 consequence: a signing of Exc is bad at a multiple of 5 that is minimal', info)
    mx('Exc(A)', exc)
    if n % 5 == 0:
        i5, cls5 = lib22.struct(A, n, 5)
        if i5 is not None:
            szs = tuple(sorted((len(v) for v in cls5.values()), reverse=True))
            pu = dat['P5'].get(i5, np.zeros(1 << 20, dtype=bool)) & ~dat['F0']
            if len(szs) == 5 and all(x % 2 == 0 and x <= 8 for x in szs):
                STAT['[number] multisets that are one full group %s at 5' % (szs,)] += 1
                check(np.array_equal(dat['Np'], pu | dat['E']), 'F22 (F.3) N\' = Pure u E', info)
                both = pu & dat['E']
                if exc:
                    check(bool(np.all(both[idn[isx]])), 'F22 (F.3) Exc lies in Pure and E', info)
                if szs == (4, 4, 4, 4, 4):
                    check(int(both.sum()) <= 2, 'F22 (F.3) at most two signings in Pure and E under (4,4,4,4,4)', info)
                    if both.any():
                        check(set(np.flatnonzero(both).tolist()) <= {0, (1 << 20) - 1}, 'F22 (F.3) they are the constant signings', info)
                    mx('Pure and E under (4,4,4,4,4)', int(both.sum())); mx('Exc under (4,4,4,4,4)', exc)
                else:
                    check(not both.any() and exc == 0, 'F22 (F.3) Pure and E disjoint, Exc empty (a class of two)', info)
            elif len(szs) == 4 and all(x % 2 == 0 and x <= 8 for x in szs):
                STAT['[number] multisets with four even classes %s at 5' % (szs,)] += 1
                check(np.array_equal(dat['Np'], dat['E']) and exc == 0, 'F22 (F.4) (i) N\' = E and Exc empty when a class is missed', info)
    STAT['multisets'] += 1
    return e, npr, exc


Z1001 = [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]
Z455 = [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104]
r = analyse(Z1001, 1001, 'Z1001'); print('the multiset on Z_1001 (kinds 11 and 13 together): |E| = %d, |N\'| = %d, |Exc| = %d' % r)
check(r[0] == 26, 'Z1001 has |E| = 26', r)
r = analyse(Z455, 455, 'Z455'); print('Remark U20\'s multiset on Z_455: |E| = %d, |N\'| = %d, |Exc| = %d' % r)
check(r[2] == 2, 'Z455 has |Exc| = 2', r)
while time.time() - t0 < secs:
    kind, B, n = build()
    STAT['kind ' + kind] += 1
    analyse(B, n, kind)
    if rnd.random() < 0.8:
        A, n5, s = with_five(B, n)
        analyse(A, n5, kind + '+5:%s' % (s,))
print('SUMMARY seed %d seconds %d: multisets %d, failures of asserted clauses %d' % (seed, time.time() - t0, STAT['multisets'], FAILS))
for k in sorted(STAT):
    print('STAT %s: %d' % (k, STAT[k]))
for k in sorted(MAXV):
    print('MAX %s: %d' % (k, MAXV[k]))
