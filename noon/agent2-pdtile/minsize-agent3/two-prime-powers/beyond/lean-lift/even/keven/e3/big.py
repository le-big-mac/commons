"""The evaluator in chunks (for 15 and 16 pairs): the sums of the first nfix groups are fixed in turn, the rest is
enumerated as in kev.analyse.  Two members: 'G3' the G-structure of depth 3 over {5} (15 pairs, Z_3375) against the
recursion of Theorem G; 'H2' the hybrid with two G-levels over {5}, then one layer of the chain of 3 and one layer of
the chain of 5 (16 pairs, Z_3375) against the recursion of Theorem H at these finite depths."""
import sys, itertools
from fractions import Fraction as Fr
from math import comb
import numpy as np
from kev import constraints, states, divisors, crt


def k_same_big(L, slots, nfix):
    bs = [b % L for b, m in slots]
    ms = [m for b, m in slots]
    assert all(m % 2 == 0 for m in ms)          # all values then have the parity of r
    r = sum(ms)
    ds = divisors(L)
    cons = [constraints(d, [b % d for b in bs]) for d in ds]
    Trest, Wrest = states(ms[nfix:])
    N = Trest.shape[0]
    T = np.empty((N, len(ms)), dtype=np.int16)
    T[:, nfix:] = Trest
    total = 0
    SENT = np.int32(10 ** 6)
    pre = [list(range(-m, m + 1, 2)) for m in ms[:nfix]]
    for vals0 in itertools.product(*pre):
        w0 = 1
        for v, m in zip(vals0, ms[:nfix]):
            w0 *= comb(m, (v + m) // 2)
        for i, v in enumerate(vals0):
            T[:, i] = v
        vals = np.full((N, len(ds)), SENT, dtype=np.int32)
        for k, (r0, cs) in enumerate(cons):
            idx = np.arange(N)
            for c in cs:
                if idx.size == 0:
                    break
                cv = np.array(c, dtype=np.int32)
                nz = np.nonzero(cv)[0]
                val = T[idx][:, nz].astype(np.int32) @ cv[nz]
                idx = idx[val == 0]
            if idx.size:
                vals[idx, k] = -(T[idx].astype(np.int32) @ np.array(r0, dtype=np.int32))
        cnt = np.zeros(N, dtype=np.int64)
        for k in range(len(ds)):
            new = vals[:, k] != SENT
            for k2 in range(k):
                new &= vals[:, k2] != vals[:, k]
            cnt += new
        total += w0 * int((Wrest * cnt).sum())
    return Fr(total, 2 ** r)


def build(n, kp, mp, q=5):
    """n G-levels over {q}; below: kp layers of the chain of 3 and mp layers of the chain of q."""
    m3, mq = 3 ** (n + kp), q ** (n + mp)
    sl = []
    for j in range(1, n + kp + 1):
        for t in (1, 2):
            sl.append((crt({m3: t * 3 ** (j - 1), mq: (q ** (j - 1)) if j <= n else 0})[1], 2))
    for j in range(1, n + mp + 1):
        for c in range(1, q):
            if j <= n and c == 1:
                continue
            sl.append((crt({m3: 0, mq: c * q ** (j - 1)})[1], 2))
    return m3 * mq, sl


pi5, s5 = Fr(1, 8), Fr(1, 64)


def step(K, H):
    """one G-level over {5}: K, H are dicts for the prime sets () and (5,)."""
    return ({(): Fr(3, 4) + K[()] / 4 + H[()] / 8,
             (5,): Fr(3, 4) + Fr(5, 8) * s5 + pi5 * (K[(5,)] / 4 + H[(5,)] / 8) + (1 - pi5) * (K[()] / 4 + H[()] / 8)},
            {(): Fr(5, 8) + Fr(3, 8) * H[()],
             (5,): Fr(5, 8) + s5 / 2 + Fr(3, 8) * (pi5 * H[(5,)] + (1 - pi5) * H[()])})


which = sys.argv[1]
if which == 'G3':
    L, sl = build(3, 0, 0)
    K, H = {(): Fr(1), (5,): Fr(1)}, {(): Fr(1), (5,): Fr(1)}
    for _ in range(3):
        K, H = step(K, H)
    pred = K[(5,)]
else:
    L, sl = build(2, 1, 1)
    # base: one layer of the chain of 3 (adds 1/8) side by side with one layer of the chain of 5 (adds 1/128)
    K, H = {(): Fr(9, 8), (5,): Fr(9, 8) * Fr(129, 128)}, {(): Fr(1), (5,): Fr(129, 128)}
    for _ in range(2):
        K, H = step(K, H)
    pred = K[(5,)]
print(f"{which}: Z_{L}, {len(sl)} pairs at {sorted(b for b, m in sl)}", flush=True)
print(f"   predicted by the recursion: {pred} = {float(pred):.12f}", flush=True)
ks = k_same_big(L, sl, len(sl) - 12)
print(f"   evaluator (all 3^{len(sl)} states of the pair sums): {ks} = {float(ks):.12f}   {'EQUAL' if ks == pred else 'DIFFERENT'}", flush=True)
