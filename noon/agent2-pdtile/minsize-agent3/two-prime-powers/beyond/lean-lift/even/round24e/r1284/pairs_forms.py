"""R1284, after the referees' reports: the set Pi(X, Y) by a second criterion that can hold any modulus: badness at d
by the integer forms of exactn.forms_at (the counter of section 37's reader; the criterion of pieces1284.py), where
t_pairs.py uses r1284lib.py (a dense criterion, which cannot hold a modulus of six primes).  Pi is formed from its
definition over all 4096 x 256 pairs of signings and every divisor; it is split into type A (sum of kappa not 0),
B1 (type B with a common d with v_3(d) < j_X, or X without a split level) and B2 (the other pairs of type B).
ASSERTED: for the named pairs of named.out and named2.out, |Pi| by this criterion equals the number printed there (by
r1284lib); for a pair given with an expected number, |Pi| equals it.
usage: pairs_forms.py named FILE [FILE ...]   |   pairs_forms.py lead"""
import sys, re, time
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
import r1284lib as L


def table(B, ds):
    sg = L.signs(len(B)).astype(np.int64); out = {}
    for d in ds:
        F = np.array(exactn.forms_at(B, d), dtype=np.int64)
        out[d] = np.ones(len(sg), dtype=bool) if F.size == 0 else ~(sg @ F.T).any(axis=1)
    return out


def count(n, X, Y):
    ds = L.divisors(n); tx = table(X, ds); ty = table(Y, ds)
    sx = L.sums(len(X)); sy = L.sums(len(Y))
    assert (tx[1] == (sx == 0)).all() and (ty[1] == (sy == 0)).all()
    jX, cX = L.split(X, n); jY, cY = L.split(Y, n)
    jXv = 99 if jX is None else jX; jYv = 99 if jY is None else jY
    acc = np.zeros((len(sx), len(sy)), dtype=bool); low = np.zeros_like(acc)
    nX = np.zeros(len(sx), dtype=bool); wY = np.zeros(len(sy), dtype=bool)
    for d in ds:
        v = L.v3(d); e = d // 3 ** v
        if v == 0:
            nX |= tx[d]; continue
        new = np.outer(tx[d], ty[d]) & ~np.outer(tx[e], ty[e])
        acc |= new
        if v < jXv: low |= new
        if v >= jYv: wY |= ty[d] & ~ty[e] & (sy == 0)
    ok = (sx[:, None] + sy[None, :]) != 0
    acc &= ok; low &= ok
    typeA = (sy != 0)[None, :]
    A = int((acc & typeA).sum()); B1 = int((acc & ~typeA & low).sum()); B2 = int((acc & ~typeA & ~low).sum())
    return dict(Pi=A + B1 + B2, A=A, B1=B1, B2=B2, nN=int((nX & (sx != 0)).sum()), nW=int(wY.sum()), jX=jX, jY=jY,
                spX=tuple(len(c) for c in cX), spY=tuple(len(c) for c in cY), ndiv=len(ds))


def show(tag, n, X, Y, want, t0):
    r = count(n, X, Y)
    assert r['Pi'] == want, (tag, r['Pi'], want)
    print("%s Z_%d (%d divisors), X = %s, Y = %s: |Pi| = %d = %d (type A) + %d (B1) + %d (B2), as expected (%d); |N'(X)| = %d, |W(Y)| = %d, j_X = %s, j_Y = %s, 3-splits %s and %s  [%d s]" % (
        tag, n, r['ndiv'], X, Y, r['Pi'], r['A'], r['B1'], r['B2'], want, r['nN'], r['nW'], r['jX'], r['jY'], r['spX'], r['spY'], time.time() - t0), flush=True)


if __name__ == '__main__':
    t0 = time.time()
    if sys.argv[1] == 'named':
        k = 0
        for f in sys.argv[2:]:
            for line in open(f):
                m = re.match(r"(\(\w+\)).*?Z_(\d+), X = (\[[\d, ]+\]), Y = (\[[\d, ]+\]): \|Pi\| = (\d+);", line)
                if not m: continue
                show(m.group(1) + ' of ' + f, int(m.group(2)), eval(m.group(3)), eval(m.group(4)), int(m.group(5)), t0); k += 1
        print('%d named pairs: the two criteria give the same |Pi|' % k)
    else:
        # the pair of referee r1284a (its report, change 1): the construction of my part 7 on a modulus of six primes
        n = 3 ** 4 * 5 * 7 * 11 * 13 * 17; assert n == 6891885
        X = [0, 0, 204204, 204204, 918918, 918918, 4135131, 4135131, 4543539, 4543539, 5972967, 5972967]
        Y = [0, 0, 0, 6197555, 4191265, 2309230, 5904900, 898535]
        show("the referee's pair (its change 1)", n, X, Y, 11152, t0)
