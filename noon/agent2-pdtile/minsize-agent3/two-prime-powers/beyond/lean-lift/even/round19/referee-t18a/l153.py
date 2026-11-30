# Second look: Lemma L153 (the row (15,3)).  Exact counts from the definition, for moduli too large for rc.redmat:
# Z[zeta_d] as the tensor product of the Z[zeta_q], q the prime powers exactly dividing d (the map b -> tensor of X^(b mod q)
# reduced modulo Phi_q is evaluation at one primitive d-th root); a random functional first, then the whole integer vector.
import sys, time, random
import numpy as np
from rc import redmat, signs, divisors, factor, bad_at

rng = np.random.default_rng(1153)
def rows_big(B, d):
    M = np.ones((len(B), 1), dtype=np.float64)
    for p, a in sorted(factor(d).items()):
        q = p**a; R = redmat(q).astype(np.float64)
        M = np.stack([np.kron(M[k], R[b % q]) for k, b in enumerate(B)])
    return M
def bad_big(B, d):
    S, zero = signs(len(B))
    if d == 1: return zero
    M = rows_big(B, d)
    w = rng.integers(-1000, 1001, size=M.shape[1]).astype(np.float64)
    cand = np.nonzero(S @ (M @ w) == 0)[0]
    out = np.zeros(S.shape[0], dtype=bool)
    for lo in range(0, len(cand), 1000):
        c = cand[lo:lo+1000]
        ok = ~((S[c] @ M) != 0).any(axis=1)
        out[c[ok]] = True
    return out
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v

def count(name, B, n, j0):
    S, zero = signs(18); nz = ~zero
    t0 = time.time()
    N = np.zeros(S.shape[0], dtype=bool); II = N.copy(); III = N.copy(); lev = {}
    for d in divisors(n):
        bd = bad_big(B, d)
        v = v3(d)
        if v == 0: N |= bd
        elif v == j0: II |= bd
        elif v > j0:
            III |= bd
            if (bd & nz).any(): lev[v] = lev.get(v, 0) | 1
        else: assert not (bd & ~N & ~zero).any()      # Lemma T: 0 < v < j0 gives bad at the part prime to 3
    bad = (N | II | III) & nz
    r = dict(III=2*int((III & nz).sum()), bad=2*int(bad.sum()), Np=2*int((N & nz).sum()), II_not_N=2*int((II & nz & ~N).sum()))
    assert r['III'] <= 5592 and r['III'] <= 8316 and r['bad'] <= 6136 and r['Np'] <= 544, (name, r)
    assert len(lev) <= 1, (name, lev)                 # the signings of III outside sum 0 are bad at ONE value of v_3(d)
    assert r['II_not_N'] == 0, (name, r)              # (R1): two classes, II inside N
    print('%s: Z_%d: III outside sum 0: %d (L153: at most 8316 by (a), 5592 by (b)); bad outside sum 0: %d (row 8860; 6136); N-prime %d; values of v_3(d) for III: %s; %d s'
          % (name, n, r['III'], r['bad'], r['Np'], sorted(lev), round(time.time()-t0)))
    sys.stdout.flush()
    return r

if __name__ == '__main__':
    # self-test of the tensor counter against rc.bad_at on a modulus that rc can do
    pr = random.Random(3)
    for trial in range(3):
        B = [pr.randrange(315) for _ in range(12)]
        if trial == 0: B = [0, 0, 105, 105, 210, 210, 63, 126, 189, 252, 45, 90]
        for d in divisors(315):
            assert (bad_big(B, d) == bad_at(B, d)).all(), (B, d)
    print('tensor counter agrees with rc.bad_at on three twelve-element multisets, every divisor of 315 (asserted)')
    A4654 = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]   # T15: 4654, 3-split (13,1,1)
    A3992 = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 14245, 5005, 9800, 12375]    # T15's Remark S': 3992, 3-split (11,3,1)
    T = [1, 15016, 30031]
    which = sys.argv[1:]
    if 'a' in which:
        count('C = 3*(T15 multiset with 3992, 3-split (11,3,1)), T a coset of three: T and C split at one level', [3*c % 45045 for c in A3992] + T, 45045, 1)
        count('C = 3*(T15 multiset with 4654, 3-split (13,1,1)), same T', [3*c % 45045 for c in A4654] + T, 45045, 1)
    if 'b' in which:
        count('C = 9*(T15 multiset with 4654): T splits below C, so C enters with N(C)', [9*c % 135135 for c in A4654] + T, 135135, 1)
        count('C = 9*(T15 multiset with 3992): T splits below C', [9*c % 135135 for c in A3992] + T, 135135, 1)
    if 'c' in which:
        T3 = [1, 1 + 45045, 1 + 90090]
        count('C = 3*(T15 multiset with 3992) on Z_135135, T splits above C, so C enters with III(C)', [3*c % 135135 for c in A3992] + T3, 135135, 1)
        count('C = 3*(T15 multiset with 4654) on Z_135135, T splits above C', [3*c % 135135 for c in A4654] + T3, 135135, 1)
