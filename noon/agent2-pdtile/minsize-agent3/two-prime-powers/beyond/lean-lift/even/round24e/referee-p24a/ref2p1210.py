# Referee, second look: clause (ii') of Statement 4 (referee p24b's argument), by my own program.
#  (1) the list by the 3-split of the class of ten, with o_10 parsed from N1's Theorem 5 and o_12 from T12's table;
#  (2) pairs of a class of twelve and a class of ten from the definition (refcount), every pair with j_K < j_C held
#      against (ii') with its step, both parts and the total; built families and a climb for K = (6,2,2) first.
import re, sys, time, random
import numpy as np
from math import comb
import refcount as rc
import importlib.util

spec = importlib.util.spec_from_file_location('reflists_mod', 'reflists_tables.py')
tb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tb)
E, b = tb.E, tb.b
INF = 10 ** 9
o12 = {s: v[0] for s, v in tb.table(E + 'twelve/t12/result.final.md', '**Theorem A.**', 3).items()}
assert len(o12) == 19 and max(o12.values()) == 154 and sorted(o12) == sorted(tb.splits(12))
txt = open(E + 'nine/n1/result.final.md', encoding='utf-8').read().replace('\n', ' ')
seg = txt[txt.index('**Theorem 5.**'):]
seg = seg[seg.index('number of 512ths'):seg.index('So every multiset of ten')]
o10 = {tuple(int(x) for x in a.split(',')): 2 * int(v) for a, v in re.findall(r'\(([0-9,]+)\): (\d+)', seg)}
assert len(o10) == 14 and sorted(o10) == sorted(tb.splits(10)) and max(o10.values()) == 40
# typed from the text (its "Setting and words"): T22's Lemma M10 (b) and the text's Lemma M12 (b)
M10 = {(10,): 0, (9, 1): 0, (8, 2): 140, (7, 3): 28, (6, 4): 120, (5, 5): 34, (8, 1, 1): 26, (7, 2, 1): 0, (6, 3, 1): 24,
       (5, 4, 1): 0, (6, 2, 2): 80, (5, 3, 2): 24, (4, 4, 2): 72, (4, 3, 3): 36}
M12 = {(12,): 0, (11, 1): 0, (10, 2): 504, (9, 3): 96, (8, 4): 420, (7, 5): 112, (6, 6): 402, (10, 1, 1): 92, (9, 2, 1): 0,
       (8, 3, 1): 78, (8, 2, 2): 282, (7, 4, 1): 0, (7, 3, 2): 42, (6, 5, 1): 80, (6, 4, 2): 240, (6, 3, 3): 120,
       (5, 5, 2): 96, (5, 4, 3): 128, (4, 4, 4): 216}


def m(s):
    if len(s) == 1:
        return 0
    p = 1
    for c in s:
        p *= b[c]
    return p


IIP = {s: 924 * o10[s] + 146 * m(s) + 8 * 292 for s in o10 if len(s) > 1}


def lists():
    print('o_10 parsed from N1 (512ths doubled):', sorted(o10.items()))
    print("(ii') by the 3-split of K:", sorted(IIP.items(), key=lambda kv: -kv[1]))
    want = {(6, 2, 2): 52144, (7, 3): 45624, (4, 4, 2): 44264, (5, 5): 43096, (8, 2): 41744, (4, 3, 3): 40952}
    assert all(IIP[s] == v for s, v in want.items()) and max(v for s, v in IIP.items() if s not in want) == 34728 and len(IIP) == 13
    assert max(m(s) for s in o10) == 156 and max(m(s) for s in o12) == 584
    plain = {s: 924 * o10[s] + 154 * m(s) + 8 * 292 for s in IIP}
    print("(ii') WITHOUT the step of T22's Remark P1010' (154 m(K) for 146 m(K)):", sorted(plain.items(), key=lambda kv: -kv[1])[:3])
    i38 = {s: 38 * m(s) + 2 * 1078 + 252 * o12[s] for s in o12}
    i40 = {s: 40 * m(s) + 2 * 1078 + 252 * o12[s] for s in o12}
    ii = {s: 1078 * o10[s] + 146 * M10[s] + 2016 for s in o10}
    print('(i):', sorted(i38.items(), key=lambda kv: -kv[1])[:6], '; with 40 for 38:', sorted(i40.items(), key=lambda kv: -kv[1])[:2])
    print('(ii):', sorted(ii.items(), key=lambda kv: -kv[1])[:7], '; neither splits:', ii[(10,)])
    assert max(i38.values()) == i38[(8, 2, 2)] == 52820 and max(i40.values()) == i40[(8, 2, 2)] == 53444
    assert [i38[s] for s in ((6, 4, 2), (7, 5), (10, 2), (4, 4, 4))] == [50492, 48972, 47532, 45140] and sorted(i38.values())[-6] == 43732
    assert ii[(6, 2, 2)] == 56816 and ii[(10,)] == 4172

    def iii(M12tab):
        out = {}
        for sC in o12:
            if len(sC) == 1:
                continue
            for sK in o10:
                if len(sK) == 1:
                    continue
                oC, oK = o12[sC], o10[sK]
                y = min(8, oC)
                x = min(2, oK)
                out[(sC, sK)] = oC * oK + (oC - y) * M10[sK] + 252 * y + (oK - x) * M12tab[sC] + 924 * x
        return out
    e3 = iii(M12)
    assert len(e3) == 234 and max(e3.values()) == e3[((10, 2), (6, 2, 2))] == 33416 and e3[((8, 2, 2), (6, 2, 2))] == 32420
    assert all(v <= ii[k[1]] for k, v in e3.items())
    triv = iii({s: 924 for s in o12})
    # the largest common value M of Lemma M12 (b) with which (iii) stays at most 52820
    lim = max(M for M in range(0, 925) if max(iii({s: M for s in o12}).values()) <= 52820)
    print('(iii): 234 pairs, largest', max(e3.values()), '; each at most (ii) of its s_K (asserted); with 924 for every number of Lemma M12 (b) the largest is',
          max(triv.values()), 'at', max(triv, key=triv.get), '; (iii) stays at most 52820 as long as every number of Lemma M12 (b) is at most', lim)
    eq_by_ii = max(ii[s] for s in ii if len(s) > 1)
    new = max(max(i38.values()), max(IIP.values()), max(e3.values()), ii[(10,)])
    print("with (ii'): (i) %d, (ii') %d, equal finite levels by (iii) %d (by (ii) alone: %d), neither splits %d: the lemma reads %d; III at most %d; the row %d; to spare %d"
          % (max(i38.values()), max(IIP.values()), max(e3.values()), eq_by_ii, ii[(10,)], new, 2 * new, 332640 + 16096 + 2 * new + 30928, 501954 - (332640 + 16096 + 2 * new + 30928)))
    assert new == 52820 and 332640 + 16096 + 2 * new + 30928 == 485304 and 501954 - 485304 == 16650
    print('with (ii\') and its plain form (154 m(K)): the lemma would read', max(max(i38.values()), max(plain.values()), max(e3.values())))
    print('lists: no assertion failed')


cache = {}
stats = {}


def tabs(A, n):
    key = (tuple(A), n)
    if key not in cache:
        if len(cache) > 400:
            cache.clear()
        t = rc.bad_table(A, n)
        cache[key] = (t, rc.facts(A, n, t))
    return cache[key]


def one(C, K, n, label=None, show=False):
    tC, fc = tabs(C, n)
    tK, fk = tabs(K, n)
    jC = INF if fc['j'] is None else fc['j']
    jK = INF if fk['j'] is None else fk['j']
    P = np.zeros((1 << 12, 1 << 10), dtype=bool)
    IIIK = np.zeros(1 << 10, dtype=bool)
    for d in tC:
        if tC[d].any() and tK[d].any():
            P |= np.outer(tC[d], tK[d])
        if fk['j'] is not None and rc.v3(d) > fk['j']:
            IIIK |= tK[d]
    zC, zK = tC[1], tK[1]
    P &= ~np.outer(zC, zK)
    total = int(P.sum())
    assert fc['O'] <= o12[fc['s']] and fk['O'] <= o10[fk['s']] and fc['NP'] <= 8 and fk['NP'] <= 2
    assert fk['bad'] <= 292 and fc['bad'] <= 1078 and fc['P1'] and fk['P1'] and int(IIIK.sum()) <= m(fk['s'])
    case = 'other'
    if jK < jC:
        sK = fk['s']
        OC = fc['Oset']
        NpC = fc['Nset'] & ~zC
        # the step: every partner of a signing of O_C outside N'(C) lies in III(K)
        assert not P[OC & ~NpC][:, ~IIIK].any(), ("(ii') step fails", C, K, n)
        part1 = int(P[OC].sum())
        part2 = int(P[zC].sum())
        assert part1 + part2 == total
        assert not P[zC][:, zK].any() and not P[zC][:, ~fk['Oset']].any()
        y = int(NpC.sum())
        assert part1 <= (fc['O'] - y) * m(sK) + 292 * y <= 146 * m(sK) + 2336, ("(ii') part 1", C, K, n, part1)
        assert part2 <= 924 * fk['O'] <= 924 * o10[sK], ("(ii') part 2", C, K, n, part2)
        assert total <= IIP[sK] <= 52144, ("(ii') FAILS", C, K, n, total)
        case = sK
        st = stats.setdefault(sK, dict(n=0, best=-1, arg=None))
        st['n'] += 1
        if total > st['best']:
            st['best'] = total
            st['arg'] = (n, list(C), list(K), fc['s'], fc['j'], fk['j'], part1, part2, fc['O'], y, fk['O'], int(IIIK.sum()))
    else:
        st = stats.setdefault('not j_K < j_C', dict(n=0, best=-1, arg=None))
        st['n'] += 1
    if show:
        print('%s: Z_%d: %d pairs; C: level %s, 3-split %s, |O| %d, |N\'| %d; K: level %s, 3-split %s, |O| %d, |III| %d; case %s%s'
              % (label, n, total, fc['j'], fc['s'], fc['O'], fc['NP'], fk['j'], fk['s'], fk['O'], int(IIIK.sum()), case,
                 '' if case == 'other' else ' (its number %d)' % IIP[case]), flush=True)
    return total, case


T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
N10 = [2, 9, 15, 18, 20, 21, 22, 31, 33, 39]


def crt(r3, r5, a):
    """the element of Z_(3^a * 5) that is r3 modulo 3^a and r5 modulo 5"""
    q = 3 ** a
    return next(x for x in range(r3 % q, q * 5, q) if x % 5 == r5 % 5)


def built(a, seconds, rng):
    """K with 3-split (6,2,2) at level 1 on Z_(3^a*5); C at a higher level"""
    n = 3 ** a * 5
    q = 3 ** a
    Ks = []
    x6s = [[0] * 6]
    for L in range(2, a + 1):
        t = 3 ** (L - 1)
        x6s.append([0, 0, t, t, 2 * t, 2 * t])
        x6s.append([0, 0, 0, 0, t, t])
        x6s.append([0, q // 3, 2 * q // 3, t, t + q // 3, t + 2 * q // 3])
    for x6 in x6s:
        for pat in ('const', 'distinct', 'x6const'):
            vals = []
            pairs = []
            for i in range(0, 6, 2):
                pairs.append((x6[i], x6[i + 1]))
            pairs += [(1, 1), (2, 2)]
            for k, (u, v) in enumerate(pairs):
                r5 = {'const': 0, 'distinct': k, 'x6const': (0 if k < 3 else k)}[pat]
                vals += [crt(u, r5, a), crt(v, r5, a)]
            Ks.append(sorted(vals))
    Cs = []
    for k in range(1, a):
        for u in (1, 2, 4, 7):
            base = [(3 ** k * u * c) % n for c in T12]
            for sh in (0, q, 2 * q, 3 * q, 4 * q):
                Cs.append(sorted((c + sh) % n for c in base))
            Cs.append(sorted(crt(c % q, 0, a) for c in base))           # the same 3-structure, constant modulo 5
        # blocks at level k + 1
        t = 3 ** k
        for blk in ([0] * 4 + [t] * 4 + [2 * t] * 4, [0] * 8 + [t] * 2 + [2 * t] * 2, [0] * 6 + [t] * 4 + [2 * t] * 2,
                    [0] * 10 + [t] * 2, [0] * 6 + [t] * 6):
            Cs.append(sorted(crt(c, 0, a) for c in blk))
            Cs.append(sorted(crt(c, 1, a) for c in blk))
    Cs.append([0] * 12)
    t0 = time.time()
    res = []
    for K in Ks:
        for C in Cs:
            if time.time() - t0 > seconds:
                break
            tot, case = one(C, K, n)
            if case != 'other':
                res.append((tot, C, K))
    res.sort(key=lambda r: -r[0])
    return n, res


def climb(n, starts, seconds, rng):
    t0 = time.time()
    best = (-1, None)
    a = rc.factorize(n)[3]
    steps = 0
    for tot, C, K in starts:
        cur = (tot, list(C), list(K))
        for _ in range(60):
            if time.time() - t0 > seconds:
                break
            newC, newK = list(cur[1]), list(cur[2])
            A = newC if rng.random() < 0.5 else newK
            old = rng.choice(A)
            delta = rng.choice([3 ** rng.randrange(1, a + 1) * rng.randrange(1, 3), (n // 5) * rng.randrange(1, 5),
                                3 ** rng.randrange(1, a) * 5 * rng.randrange(1, 3)])
            new = (old + delta) % n
            idx = [i for i, v in enumerate(A) if v == old]
            for i in (idx if rng.random() < 0.85 else idx[:1]):
                A[i] = new
            tot2, case = one(sorted(newC), sorted(newK), n)
            steps += 1
            if case != 'other' and tot2 >= cur[0]:
                cur = (tot2, sorted(newC), sorted(newK))
        if cur[0] > best[0]:
            best = cur
    return best, steps


if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'lists':
        lists()
    elif what == 'named':
        one([45, 45, 198, 198, 234, 234, 243, 243, 261, 261, 342, 342], [171, 171, 171, 171, 291, 291, 366, 366, 366, 366], 405, "referee p24b's pair, K = (4,4,2) first (its count 42352)", True)
        one([15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114], [2, 2, 162, 162, 247, 247, 567, 567, 972, 972], 1215, "referee p24b's pair, K = (6,2,2) first (its count 42168)", True)
        one([6, 6, 6, 6, 246, 246, 251, 251, 541, 541, 981, 981], [0, 0, 9, 9, 18, 18, 81, 81, 162, 162], 1215, "referee p24b's pair, C = (8,2,2) first (its count 42072)", True)
        one([0] * 12, N10, 45, "twelve equal elements beside N1's ten (the author's 36960)", True)
        one([27 * x % 405 for x in T12], [3 * x for x in N10], 405, "C in one class modulo 27, K = 3*(N1's ten) (the author's 35576)", True)
        one([9 * x for x in T12], [3 * x for x in N10], 405, "C = 9*T12, K = 3*(N1's ten) (the author's 34904)", True)
        print('named: no assertion failed')
    else:
        seed, secs = int(sys.argv[2]), float(sys.argv[3])
        rng = random.Random(seed)
        t0 = time.time()
        for a in (4, 5):
            n, res = built(a, secs * 0.25, rng)
            print('built pairs on Z_%d with K = (6,2,2) at level 1 and j_K < j_C: %d counted; the five largest: %s' % (
                n, len(res), [(r[0], r[1], r[2]) for r in res[:5]]), flush=True)
            best, steps = climb(n, res[:12], secs * 0.25, rng)
            print('   climb from the twelve largest (%d steps): the largest %d at C = %s, K = %s' % (steps, best[0], best[1], best[2]), flush=True)
        print("every pair with j_K < j_C held against (ii') with its step, both parts and the total; by the 3-split of K (pairs; the largest count; its number):")
        for k, st in sorted(stats.items(), key=lambda kv: str(kv[0])):
            print('   %s: %d pairs; the largest %d%s; at %s' % (k, st['n'], st['best'], '' if k == 'not j_K < j_C' else ' of %d' % IIP[k], st['arg']))
        print('ref2p1210.py %s: %d seconds; no assertion failed' % (what, time.time() - t0))
