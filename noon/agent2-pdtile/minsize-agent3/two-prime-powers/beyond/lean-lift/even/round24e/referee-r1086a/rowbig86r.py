# Second look: recount of a multiset of twenty-four elements on a modulus with many divisors (Z_467775, 72 divisors),
# by my own forms (rlib86.form_dict), all 16777216 signings, every divisor, exact: the integer vectors of the two
# halves are built by doubling in 8-bit integers (every entry of a form is 0 or +-1, so every entry of a sum of
# twelve is at most 12 in absolute value: asserted) and the rows are compared whole, as byte strings.
# Prints the total, the pieces (sum 0, E, S' with S_X, III deg, N') and the numbers first bad at each divisor.
# usage: rowbig86r.py NAME
import sys, time
import numpy as np
from rlib86 import divisors, v3, factor, form_dict, sums, split_level

NAMED = {
    'b3192524': ([56620, 69310, 76330, 81650, 88128, 110090, 226479, 230202, 239375, 299376, 333155, 374226], 467775),
    'b8505': ([6, 567, 1235, 1270, 1460, 1701, 3078, 5105, 5349, 5590, 8030, 8290], 8505),
    'a3192508': ([21303, 96552, 176915, 199505, 282125, 299376, 306200, 336610, 343630, 390745, 426954, 441051], 467775),
}


def halves(order, d):
    """for the divisor d: two arrays (4096 x k, int8) of the sums of the forms of the first and of the last twelve"""
    if d == 1:
        F = np.ones((24, 1), dtype=np.int8)
    else:
        fac = factor(d)
        rows = [form_dict(b % d, fac) for b in order]
        cols = {}
        for vec in rows:
            for key in vec:
                if key not in cols:
                    cols[key] = len(cols)
        F = np.zeros((24, len(cols)), dtype=np.int8)
        for i, vec in enumerate(rows):
            for key, c in vec.items():
                assert c in (1, -1)
                F[i, cols[key]] = c
    out = []
    for part in (F[:12], F[12:]):
        V = np.zeros((1, F.shape[1]), dtype=np.int8)
        for i in range(12):                  # bit i of the index set = sign -1 on element i of the half
            V = np.concatenate([V + part[i], V - part[i]])
        out.append(V)
    return out[0], out[1]


def main():
    name = sys.argv[1]
    pairs, n = NAMED[name]
    B = [b for b in pairs for _ in range(2)]
    t0 = time.time()
    j0 = split_level(B, n)
    cl = {}
    for b in B:
        cl.setdefault(b % 3 ** j0, []).append(b)
    X, Y, Z = sorted(cl.values(), key=len, reverse=True)
    assert [len(X), len(Y), len(Z)] == [10, 8, 6]
    order = X + Y + Z
    g = np.arange(1 << 24, dtype=np.int32)
    xi, yi, zi = (g & 1023).astype(np.int16), ((g >> 10) & 255).astype(np.int16), (g >> 18).astype(np.int16)
    del g
    sX, sY, sZ = sums(10).astype(np.int8)[xi], sums(8).astype(np.int8)[yi], sums(6).astype(np.int8)[zi]
    F0 = (sX + sY + sZ) == 0
    bad = np.zeros(1 << 24, dtype=bool)
    N = np.zeros(1 << 24, dtype=bool)
    II = np.zeros(1 << 24, dtype=bool)
    III = np.zeros(1 << 24, dtype=bool)
    below = np.zeros(1 << 24, dtype=bool)
    first = {}
    maxk = 0
    for d in divisors(n):
        V1, V2 = halves(order, d)
        k = V1.shape[1]
        maxk = max(maxk, k)
        both = np.ascontiguousarray(np.concatenate([V1, -V2]))
        keys = both.view(np.dtype((np.void, k))).reshape(-1)
        _, inv = np.unique(keys, return_inverse=True)
        inv = inv.reshape(-1)
        Mm = (inv[4096:][:, None] == inv[:4096][None, :]).reshape(-1)
        if d == 1:
            assert (Mm == F0).all()
        first[d] = int((Mm & ~bad).sum())
        bad |= Mm
        v = v3(d)
        if v == 0:
            N |= Mm
        if v < j0:
            below |= Mm
        elif v == j0:
            II |= Mm
        else:
            III |= Mm
    Np = N & ~F0
    alleq = (sX == sY) & (sY == sZ)
    E = alleq & (sX != 0)
    Sp = II & ~F0 & ~alleq
    IIIo = III & ~F0 & ~Np
    assert not (below & ~N).any() and not (bad & ~F0 & ~(E | Sp | IIIo | Np)).any() and not (E & ~II).any()
    out = {'bad': int(bad.sum()), 'F0': int(F0.sum()), 'Np': int(Np.sum()), 'E': int(E.sum()), 'Sp': int(Sp.sum()),
           'S_X': int((Sp & (sY == sZ)).sum()), 'III': int((III & ~F0).sum()), 'IIIo': int(IIIo.sum()), 'union': int((bad & ~F0).sum()),
           'Sp&Np': int((Sp & Np).sum()), 'Sp&IIIo': int((Sp & IIIo).sum()), 'E&Np': int((E & Np).sum()), 'E&IIIo': int((E & IIIo).sum())}
    print('%s: Z_%d, the twelve pairs %s (each element twice); split level %d; %d divisors; the largest number of columns %d' % (name, n, pairs, j0, len(first), maxk))
    print('   ' + ', '.join('%s %d' % kv for kv in out.items()))
    print('   first bad at the divisor: ' + ', '.join('%d: %d' % (d, c) for d, c in first.items() if c) + '; %d s; the cover asserted' % (time.time() - t0))


main()
