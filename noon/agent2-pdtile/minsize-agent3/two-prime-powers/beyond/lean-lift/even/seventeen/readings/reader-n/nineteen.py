# Reader's second look: the picture's nineteen marks on Z_4849845 (read from the picture's file oddbest.json, row m = 19):
# the bad set from the definition (gramcount's exact test at every divisor), the least overlap of the bad set with its
# twists by parity patterns (my own Walsh transform in int64, with direct counting at the least patterns and at random
# ones), and one lift by a least pattern counted from the definition on Z_9699690.
# usage: nineteen.py
import json, time
import numpy as np
from gramcount import gram, divisors, signings

def badmask(B, n, chunk=1 << 17):
    m = len(B)
    ds = divisors(n)
    Gs = [gram(B, d).astype(np.float64) for d in ds]
    bad = np.zeros(1 << m, dtype=bool)
    least = np.zeros(1 << m, dtype=np.int64)
    for lo in range(0, 1 << m, chunk):
        S = signings(m, lo, lo + chunk)
        for d, G in zip(ds, Gs):
            z = ~np.any(S @ G, axis=1)
            sl = least[lo:lo + chunk]
            sl[(sl == 0) & z] = d
            bad[lo:lo + chunk] |= z
    return bad, least, len(ds)

def walsh(a):
    a = a.astype(np.int64).copy(); h = 1; n = len(a)
    while h < n:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :] + a[:, 1, :]; y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(n); h *= 2
    return a

rows = json.load(open('/home/agent3/signspicture/v5/oddbest.json'))
rows = rows if isinstance(rows, list) else rows.get('rows', list(rows.values()))
row = [r for r in rows if isinstance(r, dict) and r.get('m') == 19][0]
B = [int(x) for x in row['single_elements']]; L = int(row['modulus']); m = len(B); N = 1 << m
t0 = time.time()
bad, least, nd = badmask(B, L)
cnt = int(bad.sum())
u, c = np.unique(least[bad], return_counts=True)
print(f"the picture's nineteen on Z_{L}: {B}")
print(f"   bad signings from the definition, {nd} divisors: {cnt} of {N} (the file says {row['bad']}); by least divisor: {dict(zip(u.tolist(), c.tolist()))}; {time.time() - t0:.0f} s", flush=True)
w = walsh(bad); ov = walsh(w * w); assert not np.any(ov % N); ov //= N
assert int(ov[0]) == cnt and int(ov[N - 1]) == cnt
o2 = ov.copy(); o2[0] = o2[N - 1] = 1 << 50
mn = int(o2.min()); where = np.nonzero(o2 == mn)[0]
idx = np.nonzero(bad)[0]; tab = bad.astype(np.uint8)
rng = np.random.default_rng(19)
probe = np.concatenate([where, rng.integers(1, N - 1, size=60)])
direct = np.array([int(tab[idx ^ int(p)].sum()) for p in probe])
print(f"   least overlap of the bad set with a twist by a parity pattern (not constant): {mn}, for {len(where)} patterns; "
      f"direct counting at these and at 60 random patterns agrees with the transform: {bool(np.array_equal(direct, ov[probe]))}; "
      f"patterns with overlap below 60: {int((o2 < 60).sum())}; twice the count less the least overlap: {2 * cnt - mn}", flush=True)
pi = int(where[0])
B2 = [b if b % 2 == ((pi >> j) & 1) else b + L for j, b in enumerate(B)]
bad2, least2, nd2 = badmask(B2, 2 * L)
c2 = int(bad2.sum())
print(f"   lift by the least pattern {''.join('-' if (pi >> j) & 1 else '+' for j in range(m))} (- = odd): {sorted(B2)} on Z_{2 * L}: "
      f"{c2} from the definition, {nd2} divisors ({'EQUAL to' if c2 == 2 * cnt - mn else 'DIFFERENT from'} twice the odd count less the overlap); {time.time() - t0:.0f} s", flush=True)
