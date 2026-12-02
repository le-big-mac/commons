# Referee z20a: the parts of Z(C) for a multiset with three classes at its split level, from the text's definitions
# (E(C), Y(C) = S'(C) n Z_II(C), Y_E(C), Y_5(C), Z_III(C)), on top of my counter zdef.py.
import numpy as np
import zdef


def kindE_of(U, sg, n):
    """is the signing sg of the multiset U bad at some e > 1 prime to 15 (e | n)?  exact."""
    for e in zdef.divisors(n):
        if e > 1 and e % 3 and e % 5:
            V = zdef.tensor_rows(U, e)
            if not np.any(np.array(sg, dtype=np.int64) @ V):
                return True
    return False


def bad_divs(U, sg, n):
    out = []
    for e in zdef.divisors(n):
        V = zdef.tensor_rows(U, e)
        if not np.any(np.array(sg, dtype=np.int64) @ V):
            out.append(e)
    return out


def parts3(C, n, P):
    m = len(C)
    j1, cl = zdef.split_level(C, n)
    res = dict(j1=j1)
    if j1 is None:
        return res
    q = 3 ** j1
    K = [[t for t in range(m) if C[t] % q == c] for c in cl]
    K.sort(key=lambda x: -len(x))
    res['sizes'] = tuple(len(k) for k in K)
    res['K'] = K
    N = 1 << m
    zII = P['wit_j'].get(j1, np.zeros(N, dtype=bool))
    zIII = np.zeros(N, dtype=bool)
    for j, w in P['wit_j'].items():
        if j > j1:
            zIII |= w
    res['ZII'] = zII
    res['ZIII'] = zIII
    if len(K) != 3:
        return res
    a = zdef.class_sums(C, m, K)
    eq = (a[0] == a[1]) & (a[1] == a[2])
    E = eq & (a[0] != 0)
    res['E'] = E
    res['E_in_Z'] = int((E & P['Z']).sum())
    Y = zII & ~eq
    res['Y'] = Y
    yi = np.nonzero(Y)[0]
    YE = []
    Y5 = []
    info = []
    for c in yi:
        sg = zdef.signs_of([c], m)[0]
        sums = tuple(int(a[t][c]) for t in range(3))
        isE = False
        kinds = {}
        for s in range(3):
            for t in range(s + 1, 3):
                if sums[s] != sums[t]:
                    U = [C[x] for x in K[s]] + [C[x] for x in K[t]]
                    eta = [int(sg[x]) for x in K[s]] + [-int(sg[x]) for x in K[t]]
                    kE = kindE_of(U, eta, n)
                    kinds[(s, t)] = kE
                    isE = isE or kE
        (YE if isE else Y5).append(int(c))
        info.append((int(c), sums, kinds))
    res['YE'] = YE
    res['Y5'] = Y5
    res['info'] = info
    res['a'] = a
    return res


def line3(res):
    if 'E' not in res:
        return "split level %s, sizes %s" % (res.get('j1'), res.get('sizes'))
    cover = res['E'] | res['Y'] | res['ZIII']
    return "sizes %s at 3^%d: |E(C)| = %d (in Z: %d), |Y| = %d = |Y_5| %d + |Y_E| %d, |Z_III| = %d, |Z_III \\ (E u Y)| = %d" % (
        res['sizes'], res['j1'], int(res['E'].sum()), res['E_in_Z'], int(res['Y'].sum()), len(res['Y5']), len(res['YE']),
        int(res['ZIII'].sum()), int((res['ZIII'] & ~res['E'] & ~res['Y']).sum()))
