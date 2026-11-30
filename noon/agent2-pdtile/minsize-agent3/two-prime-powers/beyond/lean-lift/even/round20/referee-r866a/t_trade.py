# t_trade.py MODE SEED SECONDS -- second look: every clause of Lemma S866+ (e), (f), (g) and of Theorem R866+ (second.check)
# on whole multisets of twenty elements with first split (8,6,6), all signings, every divisor.
#   MODE near: neighbours of the multiset with 218824 on Z_14175 (residues modulo 81 kept; residues modulo 7 and 25, and
#              at times modulo 5, of some pairs changed)
#   MODE fam:  multisets on Z_105, Z_525, Z_735 built from the class vectors modulo 5 (both unions large, one large, free),
#              pairs or single elements, with structures of 7
import sys, time
from itertools import permutations, product
import numpy as np
import second as sc, gen

mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = np.random.default_rng(seed)
t0 = time.time()
FAIL = []
st = {}
best = {}


def note(r, case, B, n):
    s = r.get('s') if r['one_group'] else None
    key = (case, s)
    e = st.setdefault(key, dict(n=0, Sp=0, SN=0, out=0, TXeq=0, TY=0))
    e['n'] += 1
    e['Sp'] = max(e['Sp'], r['Sp'])
    e['SN'] = max(e['SN'], r['Sp'] + r['Np'])
    e['out'] = max(e['out'], r['outside'])
    e['TY'] = max(e['TY'], r['TY'], r['TZ'])
    if case == 'both' and r['TX'] == r['FF_X'] + 2:
        e['TXeq'] += 1
    if r['outside'] > best.get('out', (0,))[0]:
        best['out'] = (r['outside'], r['total'], n, list(B), {k: r[k] for k in ('E', 'Sp', 'TX', 'TY', 'TZ', 'III', 'Np')})
    if r['total'] > 219190:
        print("ABOVE 219190:", r['total'], B, n, flush=True)


def run(B, n, tag):
    r = sc.row(B, n)
    f0 = len(FAIL)
    case = sc.check(r, FAIL, (tag, list(B), n))
    if len(FAIL) > f0 and len(FAIL) <= 12:
        print("FAIL", FAIL[f0:], {k: v for k, v in r.items()}, flush=True)
    note(r, case, B, n)
    return r


if mode == 'near':
    B0 = [1435, 1435, 1940, 1940, 5004, 5004, 5125, 5125, 7070, 7070, 8150, 8150, 8151, 8151, 9678, 9678, 10705, 10705, 11877, 11877]
    n = 14175
    pairs0 = [(b % 81, b % 25, b % 7) for b in B0[::2]]
    r = run(B0, n, 'the multiset itself')
    print("the multiset itself:", {k: r[k] for k in ('total', 'outside', 'E', 'Sp', 'TX', 'TY', 'TZ', 'III', 'Np')}, flush=True)
    while time.time() - t0 < secs:
        pr = [list(x) for x in pairs0]
        for _ in range(int(rng.integers(1, 4))):
            i = int(rng.integers(10))
            u = rng.random()
            if u < 0.4:
                pr[i][2] = int(rng.integers(7))
            elif u < 0.6:
                j = int(rng.integers(10))
                pr[i][2], pr[j][2] = pr[j][2], pr[i][2]
            elif u < 0.9:
                pr[i][1] = pr[i][1] % 5 + 5 * int(rng.integers(5))
            else:
                pr[i][1] = int(rng.integers(25))
        B = []
        for t81, r25, r7 in pr:
            b = gen.crt(gen.crt(t81, r25, 81, 25), r7, 2025, 7)
            B += [b, b]
        run(sorted(B), n, 'near')
else:
    def arr(sizes):
        return sorted(set(permutations(sizes)))
    ALL = arr((4, 4, 2, 2, 2)) + arr((6, 2, 2, 2, 2))

    def below(lim, total):
        return [k for k in product(*[range(l + 1) for l in lim]) if sum(k) == total]
    BOTH = []
    for a, a2 in product(ALL, ALL):
        for kX in below([min(x, y) for x, y in zip(a, a2)], 8):
            BOTH.append((kX, tuple(x - y for x, y in zip(a, kX)), tuple(x - y for x, y in zip(a2, kX))))
    BOTH_EVEN = [t for t in BOTH if all(x % 2 == 0 for k in t for x in k)]
    TWELVE = [t for t in BOTH if sorted(x + y + z for x, y, z in zip(*t)) == [2, 2, 2, 2, 12]]
    H7 = [(4, 4, 4, 2, 2, 2, 2), (6, 4, 2, 2, 2, 2, 2), (20,), (8, 2, 2, 2, 2, 2, 2), (4, 4, 2, 2, 2, 2, 2, 2)[:7]]
    while time.time() - t0 < secs:
        u = rng.random()
        pairmode = rng.random() < 0.6
        if u < 0.25:
            kX, kY, kZ = TWELVE[int(rng.integers(len(TWELVE)))]
            tag = 'twelve'
        elif u < 0.6:
            L = BOTH_EVEN if pairmode else BOTH
            kX, kY, kZ = L[int(rng.integers(len(L)))]
            tag = 'both'
        elif u < 0.9:                       # one union an order of a large list, the third class free
            a = ALL[int(rng.integers(len(ALL)))]
            c = below(a, 8)
            kX = c[int(rng.integers(len(c)))]
            kY = tuple(x - y for x, y in zip(a, kX))
            kZ = tuple(int(x) for x in rng.multinomial(6, [0.2] * 5))
            if pairmode:
                kZ = tuple(2 * int(x) for x in rng.multinomial(3, [0.2] * 5))
            tag = 'one'
        else:
            kX = tuple(int(x) for x in rng.multinomial(8, [0.2] * 5))
            kY = tuple(int(x) for x in rng.multinomial(6, [0.2] * 5))
            kZ = tuple(int(x) for x in rng.multinomial(6, [0.2] * 5))
            tag = 'free'
        if pairmode and any(x % 2 for k in (kX, kY, kZ) for x in k):
            pairmode = False
        m = [35, 175, 245, 35, 175][int(rng.integers(5))]
        n = 3 * m
        five = 25 if m == 175 else 5
        seven = 49 if m == 245 else 7
        step = 2 if pairmode else 1
        els = []
        for dg, k in ((0, kX), (1, kY), (2, kZ)):
            for c in range(5):
                for _ in range(k[c] // step):
                    els.append([dg, c])
        cnt = len(els)
        # residues modulo 25: random lifts, at times so that the elements = 0 modulo 5 form a full group of the next level
        if five == 25:
            lifts = [int(rng.integers(5)) for _ in range(cnt)] if rng.random() < 0.5 else [i % 5 for i in rng.permutation(cnt)]
        else:
            lifts = [0] * cnt
        # residues modulo 7 (or 49)
        v = rng.random()
        if v < 0.5:
            sizes = H7[int(rng.integers(len(H7)))]
            lst = []
            cl = [int(x) for x in rng.permutation(7)]
            for c7, s in zip(cl, sizes):
                lst += [c7] * (s // step if step == 2 else s)
            lst = (lst + [int(rng.integers(7)) for _ in range(cnt)])[:cnt]
            r7 = [lst[int(i)] for i in rng.permutation(cnt)]
        elif v < 0.8:
            pool = [int(x) for x in rng.integers(7, size=int(rng.integers(1, 8)))]
            r7 = [pool[int(rng.integers(len(pool)))] for _ in range(cnt)]
        else:
            r7 = [int(rng.integers(7)) for _ in range(cnt)]
        if seven == 49:
            r7 = [x + 7 * int(rng.integers(2)) * int(rng.integers(7)) for x in r7]
        B = []
        for (dg, c), lf, x7 in zip(els, lifts, r7):
            b = gen.crt(gen.crt(dg, c + 5 * lf, 3, five), x7, 3 * five, seven)
            B += [b] * step
        if len(B) != 20:
            continue
        run(sorted(B), n, tag)

print("mode", mode, "seed", seed, "seconds %.0f" % (time.time() - t0))
print("multisets:", sum(e['n'] for e in st.values()))
agg = {}
for (case, s), e in st.items():
    a = agg.setdefault(case, dict(n=0, Sp=0, SN=0, out=0))
    a['n'] += e['n']
    for k in ('Sp', 'SN', 'out'):
        a[k] = max(a[k], e[k])
print("by case (number; largest S'; largest S' + N'; largest outside F_0):", sorted((c, a['n'], a['Sp'], a['SN'], a['out']) for c, a in agg.items()))
print("by case and sizes of the one full group of 5 (number, largest S', largest S'+N', multisets with T_X = FF + 2, largest T_Y or T_Z):")
for (case, s), e in sorted(st.items(), key=lambda t: -t[1]['Sp'])[:14]:
    print("   ", case, s, e['n'], e['Sp'], e['SN'], e['TXeq'], e['TY'])
print("largest number outside F_0:", best.get('out'))
print("FAILURES:", len(FAIL))
for f in FAIL[:10]:
    print("   ", f)
