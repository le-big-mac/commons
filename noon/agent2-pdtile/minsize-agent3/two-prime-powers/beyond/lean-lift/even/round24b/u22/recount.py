"""U22: a second count of the named multisets, by another road than cnt22.bad_sets (no meeting of two halves, no prime):
for every divisor d of the modulus the integer vectors of Z[zeta_d] of the elements (the tensor form, built here again),
ONE random integer functional over all 2^21 signings with first sign +, and the whole vector for the signings that pass.
Then, for every signing outside sum 0 that is bad at some d > 1: its set of divisors, the minimal ones, and the counts
|N'|, |Exc|, the number bad at a divisor prime to 5, and the kinds of pairs.  COMPARED (asserted equal) with what
exc22.check returns for the same multiset: |N'|, |Exc|, |A(A)|.
usage: recount.py"""
import sys, time
import numpy as np
from collections import Counter
sys.argv = ['recount', '1', '0', 'none']
import exc22            # prints its (empty) summary; its builders and its check are used below
M = 22
def ppfac(n):
    out = []; p = 3
    while n > 1:
        if n % p == 0:
            q = 1
            while n % p == 0: n //= p; q *= p
            out.append((p, q))
        p += 2
    return out
def basis_rows(p, q):
    """row j: the coordinates of zeta_q^j in the basis 1, zeta, ..., zeta^(phi(q)-1)"""
    s = q // p; phi = q - s; R = np.zeros((q, phi), dtype=np.int64)
    for j in range(q):
        if j < phi: R[j, j] = 1
        else:
            for k in range(1, p): R[j] -= R[j - k * s]
    return R
def vecs(B, d):
    V = np.ones((len(B), 1), dtype=np.int64)
    for p, q in ppfac(d):
        R = basis_rows(p, q)[np.array(B) % q]
        V = (V[:, :, None] * R[:, None, :]).reshape(len(B), -1)
    return V
idx = np.arange(1 << (M - 1), dtype=np.int64)
SG = np.ones((len(idx), M), dtype=np.int8); SG[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(M - 1)[None, :]) & 1)
SUM = SG.sum(axis=1, dtype=np.int64)
rng = np.random.default_rng(7)
def bad_at(B, d):
    V = vecs(B, d); w = V @ rng.integers(1, 1 << 20, size=V.shape[1], dtype=np.int64)
    h = np.zeros(len(idx), dtype=np.int64)
    for e in range(M): h += SG[:, e].astype(np.int64) * int(w[e])
    cand = np.nonzero(h == 0)[0]; ok = np.zeros(len(idx), dtype=bool)
    for s in range(0, len(cand), 4096):
        c = cand[s:s + 4096]; ok[c] = ~np.any(SG[c].astype(np.int64) @ V != 0, axis=1)
    return ok
want = ['kind 17 beside five equal sums, list (6, 6, 4, 4, 2), Z_595', 'kinds 13 and 17, (6,4,4,4,4), Z_7735', 'kind 13, (6,4,4,4,4), Z_455',
        "N22's structures, list (6, 6, 4, 4, 2), Z_385", 'minimal divisors 7 and 95 (kind 19), Z_665', 'minimal divisors 11 and 85 (twenty-two equal signs), Z_935',
        "U20's twenty elements with |Exc| = 12, and its element 3430 twice more, Z_5005", 'minimal divisors 175 and 143 under (10,4,4,2,2), Z_25025',
        'kind 17 beside five equal sums, list (12, 4, 2, 2, 2), Z_595',
        'referee u22b: (14,2,2,2,2) with |Exc| = 8, Z_25025', 'referee u22a: a least divisor of three primes, sum 6, Z_385', "N22's referee: (10,4,4,2,2) with 7522, Z_1925"]   # the last three: after the reports
t0 = time.time(); done = 0
for tag, A, n in exc22.named():
    if tag not in want: continue
    divs = [d for d in range(2, n + 1) if n % d == 0]
    bad = {d: bad_at(A, d) for d in divs}
    anyb = np.zeros(len(idx), dtype=bool)
    for d in divs: anyb |= bad[d]
    sel = np.nonzero(anyb & (SUM != 0))[0]
    nexc = 0; na = 0; kinds = Counter()
    for s in sel:
        D = [d for d in divs if bad[d][s]]
        mins = [d for d in D if not any(e != d and d % e == 0 for e in D)]
        if any(d % 5 for d in D): na += 1
        if len(mins) >= 2: nexc += 1; kinds[(tuple(mins), abs(int(SUM[s])))] += 2
    r = exc22.check(A, n)
    assert (2 * len(sel), 2 * nexc, 2 * na) == (r['Nprime'], r['Exc'], r['a']), (tag, 2 * len(sel), 2 * nexc, 2 * na, r)
    print('%s: second count |N\'| = %d, |Exc| = %d, bad at a divisor prime to 5: %d: EQUAL to the first count; pairs of minimal divisors with |sum|: %s' % (
        tag, 2 * len(sel), 2 * nexc, 2 * na, '; '.join('%s, %d: %d signings' % (list(k[0]), k[1], v) for k, v in sorted(kinds.items()))), flush=True)
    done += 1
assert done == len(want)
print('recount: %d named multisets, every one equal in the two counts (asserted); %.0f s' % (done, time.time() - t0))
