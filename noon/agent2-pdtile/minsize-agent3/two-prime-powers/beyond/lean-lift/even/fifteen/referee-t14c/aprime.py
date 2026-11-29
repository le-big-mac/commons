# Second look, first copy: statement (a') of Remark 66, from the definition (tests/ex14.py, exact):
# K of six elements, j_1 its split level, O its bad signings outside F_0, v = v_3(d).
#   split (4,1,1) or (2,2,2): every signing of O is bad only at d with v = j_1;
#   split (3,3): only at d with v > j_1, and at most 2 signings of sum 0 are bad at some d with 3^(j_1) | d.
# Z_27: all multisets containing 0; other moduli: built and uniform, for the seconds given.
import sys, time, random, itertools
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t14c/tests')
from ex14 import remtable, signs, divisors, v3, split_of
S = signs(6)
ssum = S.sum(axis=1)
secs = float(sys.argv[1])
rng = random.Random(77)
fail = 0
cnt = {}
def one(K, n, kind):
    global fail
    j1, sp = split_of(K, n)
    Ka = np.array(K, dtype=np.int64)
    lev = set()
    z = np.zeros(len(S), dtype=bool)
    anyO = False
    for d in divisors(n):
        bad = ~(S @ remtable(d)[Ka % d]).any(axis=1)
        o = bad & (ssum != 0)
        if o.any():
            anyO = True
            lev.add(v3(d))
        if j1 is not None and v3(d) >= j1:
            z |= bad & (ssum == 0)
    if not anyO:
        return
    key = (kind, sp)
    cnt[key] = cnt.get(key, 0) + 1
    ok = True
    if sp in ((4, 1, 1), (2, 2, 2)):
        ok = lev == {j1}
    elif sp == (3, 3):
        ok = min(lev) > j1 and 2 * int(z.sum()) <= 2
    else:
        ok = False
    if not ok:
        fail += 1
        print('FAILURE', n, sorted(K), sp, j1, sorted(lev), 2 * int(z.sum()), flush=True)
n27 = 0
for rest in itertools.combinations_with_replacement(range(27), 5):
    one([0] + list(rest), 27, 'all on Z_27')
    n27 += 1
print('Z_27, all multisets of six elements containing 0:', n27, '; failures so far', fail, flush=True)
t0 = time.time()
nb = {}
while time.time() - t0 < secs:
    n = rng.choice([45, 81, 135, 243, 225, 63, 315, 405])
    t = rng.random()
    if t < 0.7:
        pool = [rng.randrange(n) for _ in range(rng.choice([2, 3, 3, 4]))]
        step = [n // p for p in (3, 5, 7, 9, 27) if n % p == 0]
        K = [(rng.choice(pool) + (rng.randrange(9) * rng.choice(step) if rng.random() < 0.5 else 0)) % n for _ in range(6)]
        kind = 'built'
    else:
        K = [rng.randrange(n) for _ in range(6)]
        kind = 'uniform'
    nb[kind] = nb.get(kind, 0) + 1
    one(K, n, kind)
print('other moduli [45, 81, 135, 243, 225, 63, 315, 405]: multisets by kind', sorted(nb.items()), '; failures', fail)
print('multisets with a bad signing outside F_0, by (kind, 3-split):', sorted(cnt.items()))
