# Second look: Statement S15982 on multisets of the row, by my own counter (rlib86.py; all 16777216 signings,
# every divisor, integer arithmetic).  X, Y, Z = the classes 0, 1, 2 modulo 3 on Z_(3M); the residues modulo the
# primes of M are laid so that the unions X u Z (sixteen) and Y u Z (fourteen) are full groups with one of the
# lists, lie in one class, or are neither, at the first or at the second level of 5, with or without a full
# group at 7.  For each multiset, ASSERTED:
#   |S_X| <= sum over N'(X u Z) of p(8, sum on Z) <= 7280;   |S_Y| <= sum over N'(Y u Z) of p(10, sum on Z) <= 6390;
#   |S_Z u D| <= n_XZ n_YZ / 2 <= 2312;   |S'| <= 15982;
#   X u Z not large: n_XZ <= 96;  large: N_5 is the set with five equal class sums +-2, at most 8 others;
#   Y u Z not a full group (4,4,2,2,2) or (6,2,2,2,2): n_YZ <= 22;  full: N_5 the pure set, the others have
#   fourteen equal signs.
# usage: s86r.py M SEED NREP MODE     MODE = level1 | level2 | seven
import sys, time, random
from math import comb
import numpy as np
from rlib86 import divisors, v3, forms, signs, sums, bad_set, crt

L16 = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]
L14 = [(4, 4, 2, 2, 2), (6, 2, 2, 2, 2)]


def p(k, s):
    if (k + s) % 2 or abs(s) > k:
        return 0
    return comb(k, (k + s) // 2)


def group_kind(elems, M, lists):
    """('full', level, list) if the multiset is one full group at a level of 5 with one of the lists; else ('other',)"""
    q = 1
    while M % (q * 5) == 0:
        q5 = q * 5
        cl = {}
        for b in elems:
            cl[b % q5] = cl.get(b % q5, 0) + 1
        if len(cl) > 1:
            sizes = tuple(sorted(cl.values(), reverse=True))
            if len(cl) == 5 and sizes in lists:
                return ('full', q5, sizes)
            return ('other',)
        q = q5
    return ('other',)


def union_data(W, Z, n, M, lists, m):
    """N'(W u Z) with: its number, the sum of the weights p(m, sum on Z), the pure set if the union is a full group"""
    U = W + Z
    k = len(U)
    N = np.zeros(1 << k, dtype=bool)
    for e in divisors(M):
        N |= bad_set(U, e)
    S = signs(k)
    Np = N & (S.sum(axis=1) != 0)
    sz = S[:, len(W):].sum(axis=1)
    wt = np.array([p(m, s) for s in range(-6, 7)])[sz + 6]
    out = {'n': int(Np.sum()), 'sum': int(wt[Np].sum()), 'Np': Np}
    gk = group_kind(U, M, lists)
    out['kind'] = gk[0]
    if gk[0] == 'full':
        q5 = gk[1]
        res = sorted(set(b % q5 for b in U))
        cs = np.stack([S[:, [i for i, b in enumerate(U) if b % q5 == r]].sum(axis=1) for r in res], axis=1)
        pure = (np.abs(cs[:, 0]) == 2) & (cs == cs[:, :1]).all(axis=1)
        assert not (pure & ~Np).any(), ('a pure signing is not in N-prime', U)
        others = Np & ~pure
        out['others'] = int(others.sum())
        out['npure'] = int(pure.sum())
        out['list'] = gk[2]
        out['others_const'] = bool((np.abs(S[others].sum(axis=1)) == k).all())
    return out


def count(B, n):
    """B = X + Y + Z in this order (bits 0..9, 10..17, 18..23); the sizes of S_X, S_Y, S_Z u D by the full count"""
    S = signs(12)
    g = np.arange(1 << 24, dtype=np.int32)
    xi, yi, zi = (g & 1023).astype(np.int16), ((g >> 10) & 255).astype(np.int16), (g >> 18).astype(np.int16)
    del g
    sX, sY, sZ = sums(10).astype(np.int8)[xi], sums(8).astype(np.int8)[yi], sums(6).astype(np.int8)[zi]
    II = np.zeros(1 << 24, dtype=bool)
    for d in divisors(n):
        if d % 3:
            continue
        F = forms(B, d)
        V1 = S @ F[:12]
        V2 = -(S @ F[12:])
        _, inv = np.unique(np.concatenate([V1, V2]), axis=0, return_inverse=True)
        inv = inv.reshape(-1)
        II |= (inv[4096:][:, None] == inv[:4096][None, :]).reshape(-1)
    F0 = (sX + sY + sZ) == 0
    alleq = (sX == sY) & (sY == sZ)
    Sp = II & ~F0 & ~alleq
    SXm = Sp & (sY == sZ)
    SYm = Sp & (sX == sZ)
    return int(SXm.sum()), int(SYm.sum()), int((Sp & ~SXm & ~SYm).sum()), int(Sp.sum())


def lay(kvec, rng):
    """a list of class numbers with kvec[c] entries c, in random order"""
    out = []
    for c, k in enumerate(kvec):
        out += [c] * k
    rng.shuffle(out)
    return out


def rand_vec(total, cap, rng):
    while True:
        v = [0] * 5
        for _ in range(total):
            v[rng.randrange(5)] += 1
        if all(a <= b for a, b in zip(v, cap)):
            return tuple(v)


def main():
    M, seed, nrep, mode = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    n = 3 * M
    rng = random.Random(seed)
    t0 = time.time()
    st = {'multisets': 0, 'max S_X': 0, 'max S_Y': 0, 'max S_Z u D': 0, 'max S-prime': 0, 'max sum for S_X': 0, 'max sum for S_Y': 0,
          'max n_XZ not large': 0, 'max n_YZ not full': 0, 'max others (sixteen)': 0, 'max others (fourteen)': 0}
    kinds = {}
    while st['multisets'] < nrep and time.time() - t0 < 600:
        # the classes of 5 (first digit)
        perm = list(range(5))
        rng.shuffle(perm)
        r = rng.random()
        if r < 0.45:
            L = rng.choice(L16)
            L = tuple(L[i] for i in perm)
            kZ = rand_vec(6, L, rng) if rng.random() < 0.6 else tuple(6 if i == max(range(5), key=lambda j: L[j]) else 0 for i in range(5))
            if any(a > b for a, b in zip(kZ, L)):
                continue
            kX = tuple(a - b for a, b in zip(L, kZ))
        elif r < 0.7:
            c = rng.randrange(5)
            kZ = tuple(6 if i == c else 0 for i in range(5))
            kX = tuple(10 if i == c else 0 for i in range(5))
        else:
            kZ = rand_vec(6, (6,) * 5, rng)
            kX = rand_vec(10, (10,) * 5, rng)
        r = rng.random()
        kY = None
        if r < 0.45:
            for _ in range(30):
                L2 = rng.choice(L14)
                p2 = list(range(5))
                rng.shuffle(p2)
                L2 = tuple(L2[i] for i in p2)
                if all(a <= b for a, b in zip(kZ, L2)):
                    kY = tuple(a - b for a, b in zip(L2, kZ))
                    break
        if kY is None:
            if r < 0.75 and max(kZ) == 6:
                kY = tuple(8 if a == 6 else 0 for a in kZ)
            else:
                kY = rand_vec(8, (8,) * 5, rng)
        d1 = {'X': lay(kX, rng), 'Y': lay(kY, rng), 'Z': lay(kZ, rng)}
        # second digit of 5 (mode level2): a union that lies in one class gets the digits of a full group
        d2 = {'X': [0] * 10, 'Y': [0] * 8, 'Z': [0] * 6}
        if mode == 'level2' and M % 25 == 0:
            if max(kZ) == 6:
                if max(kX) == 10 and kX.index(10) == kZ.index(6):
                    L = rng.choice(L16)
                    L = tuple(L[i] for i in perm)
                    kZ2 = rand_vec(6, L, rng)
                    d2['Z'] = lay(kZ2, rng)
                    d2['X'] = lay(tuple(a - b for a, b in zip(L, kZ2)), rng)
                    if max(kY) == 8 and kY.index(8) == kZ.index(6):
                        for _ in range(30):
                            L2 = rng.choice(L14)
                            p2 = list(range(5))
                            rng.shuffle(p2)
                            L2 = tuple(L2[i] for i in p2)
                            if all(a <= b for a, b in zip(kZ2, L2)):
                                d2['Y'] = lay(tuple(a - b for a, b in zip(L2, kZ2)), rng)
                                break
                elif max(kY) == 8 and kY.index(8) == kZ.index(6):
                    L2 = rng.choice(L14)
                    p2 = list(range(5))
                    rng.shuffle(p2)
                    L2 = tuple(L2[i] for i in p2)
                    kZ2 = rand_vec(6, L2, rng)
                    d2['Z'] = lay(kZ2, rng)
                    d2['Y'] = lay(tuple(a - b for a, b in zip(L2, kZ2)), rng)
        # residues at 7
        r7 = {'X': [0] * 10, 'Y': [0] * 8, 'Z': [0] * 6}
        if mode == 'seven' and M % 7 == 0:
            if rng.random() < 0.5:
                # X u Z one full group (4,2,2,2,2,2,2) at 7
                cl = [0] * 4 + [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
                rng.shuffle(cl)
                r7['X'], r7['Z'] = cl[:10], cl[10:]
                r7['Y'] = [rng.randrange(7) for _ in range(8)] if rng.random() < 0.5 else [0] * 8
            else:
                # Y u Z one full group (2,2,2,2,2,2,2) at 7
                cl = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]
                rng.shuffle(cl)
                r7['Y'], r7['Z'] = cl[:8], cl[8:]
                r7['X'] = [rng.randrange(7) for _ in range(10)] if rng.random() < 0.5 else [0] * 10
        cls = {}
        for name, c3, size in (('X', 0, 10), ('Y', 1, 8), ('Z', 2, 6)):
            el = []
            for i in range(size):
                res = [(c3, 3)]
                if M % 25 == 0:
                    res.append((d1[name][i] + 5 * d2[name][i], 25))
                else:
                    res.append((d1[name][i], 5))
                if M % 7 == 0:
                    res.append((r7[name][i], 7))
                if M % 11 == 0:
                    res.append((0, 11))
                el.append(crt(res))
            cls[name] = el
        X, Y, Z = cls['X'], cls['Y'], cls['Z']
        uxz = union_data(X, Z, n, M, L16, 8)
        uyz = union_data(Y, Z, n, M, L14, 10)
        sx, sy, szd, sp = count(X + Y + Z, n)
        st['multisets'] += 1
        key = (uxz['kind'] + ('' if uxz['kind'] != 'full' else ' at %d' % group_kind(X + Z, M, L16)[1]),
               uyz['kind'] + ('' if uyz['kind'] != 'full' else ' at %d' % group_kind(Y + Z, M, L14)[1]))
        kinds[key] = kinds.get(key, 0) + 1
        # the assertions
        assert sx <= uxz['sum'] <= 7280, ('S_X', X, Y, Z, sx, uxz['sum'])
        assert sy <= uyz['sum'] <= 6390, ('S_Y', X, Y, Z, sy, uyz['sum'])
        assert 2 * szd <= uxz['n'] * uyz['n'] and uxz['n'] <= 136 and uyz['n'] <= 34 and szd <= 2312, ('S_Z u D', X, Y, Z)
        assert sp == sx + sy + szd <= 15982
        if uxz['kind'] == 'full':
            assert uxz['npure'] == {(4, 4, 4, 2, 2): 128, (6, 4, 2, 2, 2): 120, (8, 2, 2, 2, 2): 112}[uxz['list']] and uxz['others'] <= 8, ('large', X, Z, uxz['others'])
            st['max others (sixteen)'] = max(st['max others (sixteen)'], uxz['others'])
        else:
            assert uxz['n'] <= 96, ('not large', X, Z, uxz['n'])
            st['max n_XZ not large'] = max(st['max n_XZ not large'], uxz['n'])
        if uyz['kind'] == 'full':
            assert uyz['npure'] == {(4, 4, 2, 2, 2): 32, (6, 2, 2, 2, 2): 30}[uyz['list']] and uyz['others'] <= 2 and uyz['others_const'], ('full fourteen', Y, Z)
            st['max others (fourteen)'] = max(st['max others (fourteen)'], uyz['others'])
        else:
            assert uyz['n'] <= 22, ('not full, fourteen', Y, Z, uyz['n'])
            st['max n_YZ not full'] = max(st['max n_YZ not full'], uyz['n'])
        for k_, v in (('max S_X', sx), ('max S_Y', sy), ('max S_Z u D', szd), ('max S-prime', sp), ('max sum for S_X', uxz['sum']), ('max sum for S_Y', uyz['sum'])):
            if v > st[k_]:
                st[k_] = v
                if k_ in ('max sum for S_X', 'max S-prime'):
                    st['at ' + k_] = (X, Y, Z)
    print('Z_%d (M = %d) seed %d mode %s: %s' % (n, M, seed, mode, {k: v for k, v in st.items() if not k.startswith('at ')}))
    print('   kinds of (X u Z, Y u Z): %s' % sorted(kinds.items()))
    for k in st:
        if k.startswith('at '):
            print('   %s: X %s Y %s Z %s' % (k, st[k][0], st[k][1], st[k][2]))
    print('   every assertion held; %d s' % (time.time() - t0))


if __name__ == "__main__":
    main()
