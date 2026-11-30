# Referee's own list for Lemma S866 (c), from the text's definitions (not from caseiv.py).
import itertools, json
from math import comb


def p(k, s):
    """number of signings of k elements with sum s"""
    if abs(s) > k or (k + s) % 2:
        return 0
    return comb(k, (k + s) // 2)


def orders(lst):
    return sorted(set(itertools.permutations(lst)))


A_LIST = orders((4, 4, 2, 2, 2)) + orders((6, 2, 2, 2, 2))
N5 = {(4, 4, 2, 2, 2): 32, (6, 2, 2, 2, 2): 30}
NBH = {(4, 4, 4, 4, 4): 2178, (6, 4, 4, 4, 2): 2048, (6, 6, 4, 2, 2): 1928, (8, 4, 4, 2, 2): 1920, (8, 6, 2, 2, 2): 1808,
       (10, 4, 2, 2, 2): 1904, (12, 2, 2, 2, 2): 1842}


def NB(s):
    return NBH.get(tuple(sorted(s, reverse=True)), 2076)


def FF(kX, kY, kZ):
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            prod = 1
            for c in range(5):
                prod *= sum(p(kX[c], sg) * p(kY[c], sg - 2 * u) * p(kZ[c], sg - 2 * u2) for sg in range(-kX[c], kX[c] + 1))
            tot += prod
    return tot


def FC(kX, kY):
    """(eps|X, -eps|Y) five equal sums 2u, eps = u2 on X (and -u2 on the third class)"""
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            prod = 1
            for c in range(5):
                prod *= p(kY[c], u2 * kX[c] - 2 * u)
            tot += prod
    return tot


def brute_FF(kX, kY, kZ):
    """the same number by listing the signings class by class (a check of the formula on a few triples)"""
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            prod = 1
            for c in range(5):
                cnt = 0
                for sx in itertools.product((1, -1), repeat=kX[c]):
                    for sy in itertools.product((1, -1), repeat=kY[c]):
                        if sum(sx) - sum(sy) != 2 * u:
                            continue
                        for sz in itertools.product((1, -1), repeat=kZ[c]):
                            if sum(sx) - sum(sz) == 2 * u2:
                                cnt += 1
                prod *= cnt
            tot += prod
    return tot


def triples():
    out = []
    for a in A_LIST:
        for a2 in A_LIST:
            lim = [min(x, y) for x, y in zip(a, a2)]
            for kX in itertools.product(*[range(l + 1) for l in lim]):
                if sum(kX) != 8:
                    continue
                kY = tuple(x - y for x, y in zip(a, kX))
                kZ = tuple(x - y for x, y in zip(a2, kX))
                out.append((kX, kY, kZ, a, a2))
    return out


def canon(kX, kY, kZ):
    best = None
    for perm in itertools.permutations(range(5)):
        t = (tuple(kX[i] for i in perm), tuple(kY[i] for i in perm), tuple(kZ[i] for i in perm))
        if best is None or t < best:
            best = t
    return best


if __name__ == '__main__':
    T = triples()
    print('triples (pairs of orders, k_X below both, eight elements):', len(T), ' distinct triples:', len(set((t[0], t[1], t[2]) for t in T)))
    cls = {}
    for kX, kY, kZ, a, a2 in T:
        cls.setdefault(canon(kX, kY, kZ), []).append((kX, kY, kZ, a, a2))
    print('up to the order of the five classes:', len(cls))
    rows = []
    bys = {}
    import random
    random.seed(1)
    chk = 0
    for key, mem in sorted(cls.items()):
        kX, kY, kZ, a, a2 = mem[0]
        ff = FF(kX, kY, kZ); fc = FC(kX, kY); cf = FC(kX, kZ)
        if random.random() < 0.15:
            assert brute_FF(kX, kY, kZ) == ff
            chk += 1
        tau = ff + fc + cf + 2
        sa = tuple(sorted(a, reverse=True)); sa2 = tuple(sorted(a2, reverse=True))
        nXY = N5[sa] + 2; nXZ = N5[sa2] + 2
        bound = tau + 4 * (nXY + nXZ)
        # the finer variant offered in my report: T_X also at most n_XY*n_XZ/2
        s = tuple(sorted((x + y + z for x, y, z in zip(kX, kY, kZ)), reverse=True))
        rows.append(dict(kX=kX, kY=kY, kZ=kZ, a=sa, a2=sa2, FF=ff, FC=fc, CF=cf, tau=tau, nXY=nXY, nXZ=nXZ, bound=bound, s=s, NB=NB(s), tot=bound + NB(s), mult=len(mem)))
        assert tau <= nXY * nXZ // 2 + 2
        d = bys.setdefault(s, dict(bound=0, tau=0, n=0))
        d['n'] += 1
        if bound > d['bound']:
            d['bound'] = bound; d['tau'] = tau; d['arg'] = (kX, kY, kZ)
    print('FF formula checked against a listing of signings on', chk, 'of the classes of triples')
    print('number of vectors s:', len(bys))
    print('largest bound for |S\'|:', max(r['bound'] for r in rows), ' largest tau:', max(r['tau'] for r in rows))
    print('largest bound + NB(s):', max(r['tot'] for r in rows))
    print('largest bound under (4,4,4,4,4):', max(r['bound'] for r in rows if r['s'] == (4, 4, 4, 4, 4)))
    print('s, NB(s), triples up to order, largest bound (tau), bound + NB, a triple with it')
    for s, d in sorted(bys.items(), key=lambda kv: -(kv[1]['bound'] + NB(kv[0]))):
        print(s, NB(s), d['n'], d['bound'], '(tau %d)' % d['tau'], d['bound'] + NB(s), d['arg'])
    json.dump(rows, open('list_c.json', 'w'))
    # which triples carry the largest values
    print('triples (up to order) with bound + NB(s) >= 2500:')
    for r in sorted(rows, key=lambda r: -r['tot']):
        if r['tot'] >= 2500:
            print(r['tot'], r['bound'], 'tau', r['tau'], 'FF', r['FF'], 'FC', r['FC'], 'CF', r['CF'], 's', r['s'], 'kX', r['kX'], 'kY', r['kY'], 'kZ', r['kZ'])
