s = open('anneal_rf.py').read()
old = s[s.index("def count(res):"):s.index("def start(kind):")]
new = '''# The search's own count uses two random integer projections of the criterion's vectors (a hash: a false "bad" needs a
# collision of both); the best multiset is recounted exactly over all signings by rf_lib at the end.
nrng = np.random.default_rng(seed + 1000)
HT = {}
for d in DIV:
    ps_d = L.primes_of(d)
    rv = nrng.integers(-2 ** 40, 2 ** 40, size=(d, 2), dtype=np.int64)
    H = np.zeros((n, 2), dtype=np.int64)
    for x in range(n):
        vec = {x % d: 1}
        for p in ps_d:
            sft = d // p
            nw = {}
            for r_, c_ in vec.items():
                nw[r_] = nw.get(r_, 0) + c_
                r2 = (r_ + sft) % d
                nw[r2] = nw.get(r2, 0) - c_
            vec = nw
        for r_, c_ in vec.items():
            if c_:
                H[x] += c_ * rv[r_]
    HT[d] = H
T5l, T6l = T5.astype(np.int64), T6.astype(np.int64)

def count(res):
    B = [elem(c, r) for c, r in zip(CLS, res)]
    bad = np.zeros((729, 243), dtype=bool)
    for d in DIV:
        H = HT[d][B]
        a = T5l @ H[:5]
        b = -(T6l @ H[5:])
        bad |= (b[:, None, 0] == a[None, :, 0]) & (b[:, None, 1] == a[None, :, 1])
    return int(WT[bad].sum())

'''
s = s.replace(old, new)
s = s.replace("stall < 2500", "stall < 6000")
open('anneal_rf.py', 'w').write(s)
