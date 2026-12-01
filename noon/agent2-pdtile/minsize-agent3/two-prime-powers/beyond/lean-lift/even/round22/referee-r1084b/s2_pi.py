# Second look.  Pi(X, Y), Pi^-(X, Y), W(Y), N'(X) from the text's definitions, by rf_lib (the referee's own counter),
# and the named counts of Remark C.
import sys, time
import numpy as np
import rf_lib as L

def split_level(A, n):
    j, parts = L.split3(A, n)
    return j

def pi_counts(n, X, Y, by=None, bx=None, divs=None):
    """|Pi|, |Pi^-| and the boolean matrices (rows: signings of Y, columns: signings of X)"""
    divs = divs or L.divisors(n)
    if bx is None:
        bx = {d: L.bad_at(X, d) for d in divs}
    if by is None:
        by = {d: L.bad_at(Y, d) for d in divs}
    sx = L.sums_on(len(X), range(len(X))).astype(np.int32)
    sy = L.sums_on(len(Y), range(len(Y))).astype(np.int32)
    nz = (sy[:, None] + sx[None, :]) != 0
    shape = (1 << len(Y), 1 << len(X))
    Pi = np.zeros(shape, dtype=bool)
    Pim = np.zeros(shape, dtype=bool)
    es = [e for e in divs if e % 3]
    anydiv = {}
    for e in es:
        acc = np.zeros(shape, dtype=bool)
        for e2 in es:
            if e % e2 == 0 and by[e2].any() and bx[e2].any():
                acc |= by[e2][:, None] & bx[e2][None, :]
        anydiv[e] = acc
    for d in divs:
        v = L.v3(d)
        if v == 0 or not by[d].any() or not bx[d].any():
            continue
        e = d // 3 ** v
        both = by[d][:, None] & bx[d][None, :]
        Pi |= both & ~(by[e][:, None] & bx[e][None, :])
        Pim |= both & ~anydiv[e]
    Pi &= nz
    Pim &= nz
    return int(Pi.sum()), int(Pim.sum()), Pi, Pim

def w_set(n, Y):
    jY = split_level(Y, n)
    sy = L.sums_on(len(Y), range(len(Y)))
    acc = np.zeros(1 << len(Y), dtype=bool)
    if jY is None:
        return acc
    for d in L.divisors(n):
        v = L.v3(d)
        if v >= jY:
            e = d // 3 ** v
            acc |= L.bad_at(Y, d) & ~L.bad_at(Y, e)
    return acc & (sy == 0)

if __name__ == '__main__':
    t = time.time()
    # Remark C (1)
    Y = [2640, 2640, 2640, 7371, 5005, 1, 3290, 11726]
    print('Remark C (1): Z_15015, Y =', Y, ': 3-split', [len(c) for c in L.split3(Y, 15015)[1]], ', |W(Y)| =', int(w_set(15015, Y).sum()), '[text: 24]', flush=True)
    Y = [0, 40041, 2640, 22386, 8295, 1716, 5005, 5005]
    print('Remark C (1): Z_45045, Y =', Y, ': 3-split', [len(c) for c in L.split3(Y, 45045)[1]], ', |W(Y)| =', int(w_set(45045, Y).sum()), '[text: 16]', flush=True)
    # Remark C (2)
    n = 2297295
    X = [0, 0, 1072071, 1072071, 2144142, 2144142, 663663, 663663, 2246244, 2246244]
    Y = [1007370, 1007370, 1007370, 302940, 1446445, 459460, 1458380, 1043120]
    p, pm, Pi, Pim = pi_counts(n, X, Y)
    sy = L.sums_on(8, range(8))
    print(f'Remark C (2): Z_{n}: |Pi| = {p} [text: 2992] = {int(Pi[sy != 0].sum())} (type A) + {int(Pi[sy == 0].sum())} (type B) [text: 2032 + 960]; '
          f'|Pi^-| = {pm} [text: 2944]; |N\'(X)| = {int(L.nprime(X, n).sum())}, |W(Y)| = {int(w_set(n, Y).sum())}, j_Y = {split_level(Y, n)}, j_X = {split_level(X, n)}; {time.time() - t:.0f} s', flush=True)
    # Remark C (3)
    n = 8505
    B = [0, 0, 4158, 4158, 8316, 8316, 3654, 3654, 5607, 5607, 7291, 7291, 7291, 5104, 4621, 4, 8026, 5839, 2, 2, 2, 2]
    P = L.pieces22(B, n)
    X = [B[i] for i in P['X']]
    Y = [B[i] for i in P['Y']]
    p, pm, Pi, Pim = pi_counts(n, X, Y)
    print(f'Remark C (3): Z_{n}: split {P["sizes"]}, bad {int(P["bad"].sum())} [text: 823944], |III°| = {int(P["IIIo"].sum())} [text: 17712], '
          f'E {int(P["E"].sum())}, S\' {int(P["Sp"].sum())}, N\' {int(P["Np"].sum())}; |Pi| = {p}, |Pi^-| = {pm} [text: 2952, 2952]; |N\'(X)| = {int(L.nprime(X, n).sum())}, '
          f'|W(Y)| = {int(w_set(n, Y).sum())}, j_Y = {split_level(Y, n)}, j_X = {split_level(X, n)}', flush=True)
    # Remark C (4): the author's pair with 2956 and its lift with a class of four equal elements
    n = 2835
    X = [0, 0, 504, 504, 756, 756, 1512, 1512, 1953, 1953]
    Y = [7, 652, 1057, 1702, 2107, 2107, 2107, 2437]
    p, pm, Pi, Pim = pi_counts(n, X, Y)
    print(f'Remark C (4): Z_{n}: |Pi| = {p} [text: 2956], |Pi^-| = {pm} [text: 2944]', flush=True)
    B = [(3 * x) % 8505 for x in X] + [(3 * y + 1) % 8505 for y in Y] + [2] * 4
    P = L.pieces22(B, 8505)
    print(f'Remark C (4): its lift x -> 3x, y -> 3y + 1, four elements 2, on Z_8505: split {P["sizes"]}, |III°| = {int(P["IIIo"].sum())} [text: 17664 by the first referee], bad {int(P["bad"].sum())}', flush=True)
    if len(sys.argv) > 1 and sys.argv[1] == 'big':
        n = 2297295
        X = [0, 0, 1072071, 1072071, 2144142, 2144142, 663663, 663663, 2246244, 2246244]
        Y = [1007370, 1007370, 1007370, 302940, 1446445, 459460, 1458380, 1043120]
        n3 = 3 * n
        B = [(3 * x) % n3 for x in X] + [(3 * y + 1) % n3 for y in Y] + [2] * 4
        t = time.time()
        P = L.pieces22(B, n3)
        print(f'Remark C (4): the lift of the pair of (2) on Z_{n3}: split {P["sizes"]}, |III°| = {int(P["IIIo"].sum())} [text: 17664 by the first referee], bad {int(P["bad"].sum())}; {time.time() - t:.0f} s', flush=True)
