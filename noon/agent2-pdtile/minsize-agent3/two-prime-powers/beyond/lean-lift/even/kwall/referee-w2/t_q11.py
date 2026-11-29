# q = 11 on Z_33 (one cell): planted decorations of 22 to 24 elements, all signings in chunks; and the table of W2's statement 9.
import numpy as np, sys
from ev import *
from math import comb, sqrt

def direct_chunked(D, d, low=16):
    r = len(D); m = d // 3
    lo = min(low, r); hi = r - lo
    S = signs(lo)
    divs = [d] + [d // p for p in primes_of(d)]
    R = {e: redmat(e)[:, [b % e for b in D]] for e in divs}
    A = layer_matrix(D, m)
    cnt = [0, 0]
    for h in range(1 << hi):
        hs = np.array([1.0 if (h >> i) & 1 else -1.0 for i in range(hi)])
        red = {e: S @ R[e][:, :lo].T + (R[e][:, lo:] @ hs)[None, :] for e in divs}
        ex = np.all(red[d][:, 1:] == 0, axis=1)
        if not ex.any():
            continue
        v = -red[d][:, 0]
        new = ex.copy()
        for e in divs[1:]:
            ex2 = np.all(red[e][:, 1:] == 0, axis=1) if red[e].shape[1] > 1 else np.ones(len(S), bool)
            new &= ~(ex2 & (-red[e][:, 0] == v))
        E = new & (np.mod(v - r, 2) == 0)
        if E.any():
            an = np.any((S @ A[:lo] + (hs @ A[lo:])[None, :]) != 0, axis=1)
            cnt[0] += int((E & ~an).sum()); cnt[1] += int((E & an).sum())
    return Fr(cnt[0], 2 ** r), Fr(cnt[1], 2 ** r)

# control of the chunked routine against direct()
for D, d in (([1, 1, 4, 4, 5, 5, 7, 7, 13, 13], 15), ([1, 2, 3, 4, 6, 7, 8, 9, 10, 10, 11, 12, 13, 14], 15), ([5, 6, 10, 15, 21, 35, 36, 45, 51, 55, 66], 75)):
    a = direct(D, d); b = direct_chunked(D, d, low=6)
    assert (Fr(a[1], 2 ** len(D)), Fr(a[2], 2 ** len(D))) == b
print('chunked routine agrees with direct on three decorations')
m, d, q = 11, 33, 11
H = Hhat(q)
P1 = [crt3(1, y, m) for y in range(1, 11) for _ in range(2)] + [crt3(2, 0, m)] * 2
P2 = [crt3(2, y, m) for y in range(1, 11) for _ in range(2)] + [crt3(1, 0, m)] * 2
P3 = P1 + [crt3(1, 3, m)] * 2
P4 = [crt3(1 if y % 2 else 2, y, m) for y in range(0, 11) for _ in range(2)] + [crt3(0, y, m) for y in (1, 3)]
for name, D in (('pairs of class 1 at the ten nonzero classes mod 11, a pair of class 2 at 0', P1), ('the same with the classes exchanged', P2),
                ('the first with a four at one class', P3), ('pairs of alternating classes at all eleven, two elements of class 0', P4)):
    n = [sum(1 for b in D if b % 3 == t) for t in range(3)]
    p0, p1 = direct_chunked(D, d)
    lam = Fr(1, 4 ** (q - 1))
    print(name, ': r =', len(D), 'layers', (n[1], n[2]), ' P(E0) =', p0, ' P(E1) =', p1, ' P(E1)/Hhat_11 =', p1 / H, float(p1 / H),
          ' bounds hold:', p1 <= H and p0 <= lam and p0 + p1 <= lam + H)
    sys.stdout.flush()

# the table of statement 9 (the formula of the brief's wall_need.py, with U = U_1* for n_1 + n_2 <= 8 and U_2 otherwise)
def Pn(n, w): return Fr(comb(n, (n + w) // 2), 2 ** n) if (n + w) % 2 == 0 and abs(w) <= n else Fr(0)
U1 = Fr(183225, 10 ** 7); U2 = Fr(218474, 10 ** 7)
S1 = Fr(4, 3) * (Fr(1, 8) + U1); S = 1 + S1
Wp = {6: Fr(1, 32), 8: Fr(1, 32), 10: Fr(19, 256), 12: Fr(165, 2048), 14: Fr(367, 4096), 16: Fr(119, 1024), 18: Fr(961, 8192), 20: Fr(3869, 32768), 22: Fr(3877, 32768), 24: Fr(7763, 65536), 26: Fr(248587, 2097152)}
res = {'passes': [], 'fails': []}
for n1, n2 in [(2, 6), (4, 6), (6, 6), (2, 8), (4, 8), (6, 8), (8, 8), (2, 10), (4, 10), (6, 10), (8, 10), (10, 10), (12, 12), (2, 14), (14, 14), (16, 16), (2, 20), (20, 20), (26, 26)]:
    U = U1 if n1 + n2 <= 8 else U2
    t1 = sum(Pn(n1, w) * Pn(n2, w) for w in range(-min(n1, n2), min(n1, n2) + 1) if w != 0)
    cc = Pn(n1, 0) * Pn(n2, 0)
    room = S1 - t1 - U - cc * S1
    a1 = 0 if n1 <= 4 else 1; a2 = 0 if n2 <= 4 else 1
    Bq = float(a1 * Pn(n2, 0) + a2 * Pn(n1, 0)); Rr = float(room) / float(S)
    x = Rr / Bq if a1 * a2 == 0 else (-Bq + sqrt(Bq * Bq + 4 * Rr)) / 2
    w = float(max(Wp.get(n1, 0), Wp.get(n2, 0)))
    res['passes' if w <= x else 'fails'].append(((n1, n2), round(x, 5)))
print('statement 9:', res)
