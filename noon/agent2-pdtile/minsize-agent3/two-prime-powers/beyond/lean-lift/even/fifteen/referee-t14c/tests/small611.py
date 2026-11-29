# The test copy: Lemma S6 (six elements) and Lemma 11s (eleven elements) against exact counts from the definition
# (ex14's remainders modulo Phi_d; many multisets at once).
# usage: small611.py six SCALE OUT   |   small611.py eleven SCALE OUT      (SCALE multiplies the time caps)
import sys, time, random, itertools
import numpy as np
import ex14


def batch_bad(Bs, n):
    K, m = Bs.shape
    S = ex14.signs(m)
    out = {}
    for d in ex14.divisors(n):
        R = ex14.remtable(d)
        M = R[Bs % d]                       # K x m x phi
        phi = M.shape[2]
        M2 = np.ascontiguousarray(M.transpose(1, 0, 2).reshape(m, K * phi))
        res = S @ M2
        out[d] = ~(res.reshape(-1, K, phi).any(axis=2))      # H x K
    return out


def factor(n):
    f = {}
    p = 3
    while n > 1:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 2
    return f


def crt(res):
    x, M = 0, 1
    for r, q in res:
        t = ((r - x) * pow(M, -1, q)) % q
        x += M * t
        M *= q
    return x % M


def largest_prime(d):
    f = factor(d)
    return max(f) if f else 1


def gen_pool(n, m, rng):
    p = rng.choice([2, 3, 3, 4, 5, 6, 8])
    pool = [rng.randrange(n) for _ in range(p)]
    return [rng.choice(pool) for _ in range(m)]


def gen_built(n, m, rng, shapes):
    f = factor(n)
    parts = [[] for _ in range(m)]
    for q, k in f.items():
        Q = q ** k
        mode = rng.random()
        sh = shapes.get(q)
        if sh and mode < 0.6:
            s = list(rng.choice(sh))
            vals = rng.sample(range(q), len(s)) if len(s) <= q else [rng.randrange(q) for _ in s]
            low = []
            for v, cnt in zip(vals, s):
                low += [v] * cnt
            low = (low + [rng.randrange(q) for _ in range(m)])[:m]
            if k > 1:
                # the shape at a random level: lower digits common, higher digits from a small pool
                lvl = rng.randrange(k)
                common = rng.randrange(q ** lvl)
                hp = [rng.randrange(q ** (k - lvl - 1)) for _ in range(rng.choice([1, 1, 2, 3]))]
                low = [common + q ** lvl * (l + q * rng.choice(hp)) for l in low]
            rng.shuffle(low)
        elif mode < 0.9:
            pool = [rng.randrange(Q) for _ in range(rng.choice([1, 2, 3, 4]))]
            low = [rng.choice(pool) for _ in range(m)]
        else:
            low = [rng.randrange(Q) for _ in range(m)]
        for i in range(m):
            parts[i].append((low[i], Q))
    B = [crt(p) for p in parts]
    if rng.random() < 0.3:
        idx = list(range(m))
        rng.shuffle(idx)
        for t in range(0, m - 1, 2):
            if rng.random() < 0.7:
                B[idx[t + 1]] = B[idx[t]]
    return B


SH6 = {3: [(2, 2, 2), (3, 3), (4, 1, 1), (4, 2), (6,), (5, 1), (3, 2, 1)], 5: [(2, 1, 1, 1, 1), (6,), (3, 3), (4, 2), (2, 2, 2)],
       7: [(6,), (3, 3), (2, 2, 2)]}
SH11 = {3: [(3, 3, 3, 1, 1)[:3] + (2,), (5, 3, 3), (9, 1, 1), (4, 4, 3), (11,), (7, 2, 2), (6, 3, 2), (8, 3), (9, 2), (5, 5, 1)],
        5: [(7, 1, 1, 1, 1), (3, 2, 2, 2, 2), (6, 2, 1, 1, 1), (5, 3, 1, 1, 1), (4, 4, 1, 1, 1), (11,), (3, 3, 3, 1, 1),
            (1, 1, 1, 1, 1, 6)[:5] + (), (5, 2, 2, 1, 1), (4, 3, 2, 1, 1)],
        7: [(5, 1, 1, 1, 1, 1, 1), (3, 3, 1, 1, 1, 1, 1), (4, 2, 1, 1, 1, 1, 1), (11,), (2, 2, 2, 2, 1, 1, 1)],
        11: [(1,) * 11, (11,)]}


def six_check(Bs, n, kind, st):
    K = Bs.shape[0]
    bad = batch_bad(Bs, n)
    s = ex14.signs(6).sum(axis=1)
    F0 = (s == 0)[:, None]
    anyb = np.zeros_like(bad[1])
    for d in bad:
        anyb |= bad[d]
    outm = anyb & ~F0
    oc = 2 * outm.sum(axis=0)
    st['multisets', kind] = st.get(('multisets', kind), 0) + K
    st['largest outside F0'] = max(st.get('largest outside F0', 0), int(oc.max()))
    for k in np.nonzero(oc > 2)[0]:
        st['fail'].append(('(a) more than 2 outside F_0', n, Bs[k].tolist(), int(oc[k])))
    for k in np.nonzero(oc > 0)[0]:
        B = Bs[k].tolist()
        j1, split = ex14.split_of(B, n)
        st['with', split] = st.get(('with', split), 0) + 1
        if j1 is None:
            st['fail'].append(('(a) bad outside F_0 with 3-split (6)', n, B))
            continue
        low = np.zeros(anyb.shape[0], dtype=bool)
        hi = np.zeros(anyb.shape[0], dtype=bool)
        for d in bad:
            if ex14.v3(d) < j1:
                low |= bad[d][:, k]
            else:
                hi |= bad[d][:, k]
        if (low & ~F0[:, 0]).any():
            st['fail'].append(('(a) bad outside F_0 at a d not divisible by 3^(j_1)', n, B))
        if split not in ((4, 1, 1), (2, 2, 2), (3, 3)):
            st['fail'].append(('(b) 3-split', n, B, split))
        c0 = 2 * int((hi & F0[:, 0]).sum())
        st['max0', split] = max(st.get(('max0', split), 0), c0)
        st['maxout', split] = max(st.get(('maxout', split), 0), int(oc[k]))
        if c0 > 8:
            st['fail'].append(('(b) more than 8 of sum 0 bad at a d with 3^(j_1) | d', n, B, c0))


def run_six(scale, out):
    rng = random.Random(606)
    t00 = time.time()
    for n in (27, 45):
        st = {'fail': []}
        t0 = time.time()
        it = itertools.combinations_with_replacement(range(n), 5)
        done = True
        while True:
            chunk = list(itertools.islice(it, 20000))
            if not chunk:
                break
            Bs = np.zeros((len(chunk), 6), dtype=np.int64)
            Bs[:, 1:] = np.array(chunk, dtype=np.int64)
            six_check(Bs, n, 'all containing 0', st)
            if time.time() - t0 > 150 * scale:
                done = False
                break
        report_six(n, st, out, t0, 'ALL multisets of six elements containing 0' if done else 'STOPPED EARLY (a part only)')
    for n in (81, 135, 63, 105, 225):
        st = {'fail': []}
        t0 = time.time()
        K = max(200, int(1.5e6 / n))
        while time.time() - t0 < 14 * scale:
            for kind in ('pool', 'built', 'uniform'):
                if kind == 'pool':
                    L = [gen_pool(n, 6, rng) for _ in range(K)]
                elif kind == 'built':
                    L = [gen_built(n, 6, rng, SH6) for _ in range(K)]
                else:
                    L = [[rng.randrange(n) for _ in range(6)] for _ in range(K // 4)]
                six_check(np.array(L, dtype=np.int64), n, kind, st)
        report_six(n, st, out, t0, 'built and random')
    out.write('six: seconds %d\n' % (time.time() - t00))


def report_six(n, st, out, t0, what):
    kinds = sorted((k[1], v) for k, v in st.items() if isinstance(k, tuple) and k[0] == 'multisets')
    withs = sorted((k[1], v) for k, v in st.items() if isinstance(k, tuple) and k[0] == 'with')
    max0 = sorted((k[1], v) for k, v in st.items() if isinstance(k, tuple) and k[0] == 'max0')
    maxo = sorted((k[1], v) for k, v in st.items() if isinstance(k, tuple) and k[0] == 'maxout')
    out.write('six elements on Z_%d (%s): multisets by kind %s; failures %d; seconds %d\n'
              % (n, what, kinds, len(st['fail']), time.time() - t0))
    out.write('   largest number of bad signings outside F_0: %d; multisets with one, by 3-split: %s\n'
              % (st.get('largest outside F0', 0), withs))
    out.write('   among them, largest number of sum-0 signings bad at a d with 3^(j_1) | d, by 3-split: %s; largest '
              'number outside F_0 by 3-split: %s\n' % (max0, maxo))
    for fl in st['fail'][:20]:
        out.write('   FAILURE %s\n' % (fl,))
    out.flush()


def live_levels(B, q, k):
    lv = []
    for i in range(1, k + 1):
        groups = {}
        for b in B:
            groups.setdefault(b % q ** (i - 1), set()).add(b % q ** i)
        if any(len(v) == q for v in groups.values()):
            lv.append(i)
    return lv


def eleven_check(Bs, n, kind, st):
    K = Bs.shape[0]
    bad = batch_bad(Bs, n)
    s = ex14.signs(11).sum(axis=1)
    is3 = (np.abs(s) == 3)[:, None]
    ok39 = ((np.abs(s) == 3) | (np.abs(s) == 9))[:, None]
    H = len(s)
    anyb = np.zeros((H, K), dtype=bool)
    pow3 = np.zeros((H, K), dtype=bool)
    f = factor(n)
    Lany = {q: np.zeros((H, K), dtype=bool) for q in f if q > 3}
    Llive = {q: np.zeros((H, K), dtype=bool) for q in f if q > 3}
    livecache = {}
    for d in bad:
        anyb |= bad[d]
        lp = largest_prime(d)
        if lp == 3:
            pow3 |= bad[d]
        elif lp > 3:
            Lany[lp] |= bad[d]
            i = 0
            dd = d
            while dd % lp == 0:
                dd //= lp
                i += 1
            if (lp, i) not in livecache:
                livecache[lp, i] = np.array([i in live_levels(B, lp, f[lp]) for B in Bs.tolist()])
            Llive[lp] |= bad[d] & livecache[lp, i][None, :]
    total = 2 * anyb.sum(axis=0)
    b = 2 * (anyb & is3).sum(axis=0)
    o = total - b
    st['multisets', kind] = st.get(('multisets', kind), 0) + K
    for name, arr, lim in (('other', o, 124), ('bad', total, 344), ('b+2o', b + 2 * o, 468)):
        st['max', name] = max(st.get(('max', name), 0), int(arr.max()))
        for k in np.nonzero(arr > lim)[0]:
            st['fail'].append((name + ' above %d' % lim, n, Bs[k].tolist(), int(arr[k])))
    v = (pow3 & ~ok39).any(axis=0)
    for k in np.nonzero(v)[0]:
        st['fail'].append(('bad at a power of 3 with a sum other than +-3, +-9', n, Bs[k].tolist()))
    cov = pow3.copy()
    for q, lim in ((5, 78), (7, 22), (11, 2)):
        if q in Lany:
            ca = 2 * Lany[q].sum(axis=0)
            cl = 2 * Llive[q].sum(axis=0)
            cov |= Llive[q]
            st['maxLany', q] = max(st.get(('maxLany', q), 0), int(ca.max()))
            st['maxLlive', q] = max(st.get(('maxLlive', q), 0), int(cl.max()))
            st['Lany above', q] = st.get(('Lany above', q), 0) + int((ca > lim).sum())
            for k in np.nonzero(cl > lim)[0]:
                st['fail'].append(('L_%d (live levels) above %d' % (q, lim), n, Bs[k].tolist(), int(cl[k])))
    nc = (anyb & ~cov).any(axis=0)
    st['cover not'] = st.get('cover not', 0) + int(nc.sum())
    # the 22: bad signings of sum +-9
    is9 = (np.abs(s) == 9)[:, None]
    st['max', 'sum9'] = max(st.get(('max', 'sum9'), 0), int(2 * (anyb & is9).sum(axis=0).max()))


def report_eleven(n, st, out, t0, what):
    kinds = sorted((k[1], v) for k, v in st.items() if isinstance(k, tuple) and k[0] == 'multisets')
    g = lambda *k: st.get(k if len(k) > 1 else k[0], 0)
    out.write('eleven elements on Z_%d (%s): multisets by kind %s; failures %d; seconds %d\n'
              % (n, what, kinds, len(st['fail']), time.time() - t0))
    out.write('   largest met: bad with a sum other than +-3: %d (allowed 124); bad: %d (allowed 344); b + 2o: %d (allowed 468); '
              'bad with sum +-9: %d\n' % (g('max', 'other'), g('max', 'bad'), g('max', 'b+2o'), g('max', 'sum9')))
    out.write('   L_5, L_7, L_11 over live levels, largest: %d, %d, %d (allowed 78, 22, 2); over all levels (largest prime of d), '
              'largest: %d, %d, %d (multisets above 78, 22, 2: %d, %d, %d); multisets with a bad signing outside X and the L over '
              'live levels: %d\n'
              % (g('maxLlive', 5), g('maxLlive', 7), g('maxLlive', 11), g('maxLany', 5), g('maxLany', 7), g('maxLany', 11),
                 g('Lany above', 5), g('Lany above', 7), g('Lany above', 11), g('cover not')))
    for fl in st['fail'][:20]:
        out.write('   FAILURE %s\n' % (fl,))
    out.flush()


def run_eleven(scale, out):
    rng = random.Random(1111)
    t00 = time.time()
    # Z_9: all multisets containing 0
    n = 9
    st = {'fail': []}
    t0 = time.time()
    it = itertools.combinations_with_replacement(range(n), 10)
    while True:
        chunk = list(itertools.islice(it, 3000))
        if not chunk:
            break
        Bs = np.zeros((len(chunk), 11), dtype=np.int64)
        Bs[:, 1:] = np.array(chunk, dtype=np.int64)
        eleven_check(Bs, n, 'all containing 0', st)
    report_eleven(n, st, out, t0, 'ALL multisets of eleven elements containing 0')
    for n, cap in ((15, 30), (45, 18), (135, 18), (105, 18), (315, 18), (55, 14), (165, 18), (385, 18), (99, 14), (495, 18)):
        st = {'fail': []}
        t0 = time.time()
        phi = len(ex14.cyclo(n)) - 1
        K = max(20, min(3000, int(2.0e7 / (1024 * phi))))
        while time.time() - t0 < cap * scale:
            for kind in ('pool', 'built', 'uniform'):
                if kind == 'pool':
                    L = [gen_pool(n, 11, rng) for _ in range(K)]
                elif kind == 'built':
                    L = [gen_built(n, 11, rng, SH11) for _ in range(K)]
                else:
                    L = [[0] + [rng.randrange(n) for _ in range(10)] for _ in range(max(5, K // 3))]
                eleven_check(np.array(L, dtype=np.int64), n, kind, st)
        report_eleven(n, st, out, t0, 'a part: built and random' if n != 15 else 'A PART ONLY, not all: built and random')
    out.write('eleven: seconds %d\n' % (time.time() - t00))


if __name__ == '__main__':
    mode, scale, outname = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    with open(outname, 'w') as out:
        if mode == 'six':
            run_six(scale, out)
        else:
            run_eleven(scale, out)
