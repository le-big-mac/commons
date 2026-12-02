# Second look: Lemma V22 with its (e), on multisets of twenty-two elements (all 4194304 signings, every divisor), my counter.
# A lies in one class modulo 5^(i-1) and has the sizes (5,5,4,4,4), (6,5,4,4,3) or (6,6,4,3,3) modulo 5^i.
# ASSERTED: every signing of N'(A) outside A(A), and every signing of Exc(A), is of one of the two kinds of the lemma;
# their numbers are at most 610, 60, 72; |N'(A)| <= 1124, 574, 586; |Exc(A)| <= 610, 60, 72; |N'| + |Exc| <= 1734, 634, 658.
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round24d/referee-r20ab')
import numpy as np
from cnt24 import bad_mask, divisors, crt, vp

LISTS = {(5, 5, 4, 4, 4): (610, 1124), (6, 5, 4, 4, 3): (60, 574), (6, 6, 4, 3, 3): (72, 586)}

def level5(A, n):
    for i in range(1, vp(n, 5) + 1):
        if len(set(a % 5 ** i for a in A)) > 1:
            return i
    return None

def check(A, n, label):
    m = len(A); assert m == 22
    i = level5(A, n)
    q = 5 ** i
    cls = {}
    for t, a in enumerate(A): cls.setdefault(a % q, []).append(t)
    sizes = tuple(sorted((len(v) for v in cls.values()), reverse=True))
    assert sizes in LISTS, (label, sizes)
    N = 1 << m
    idx = np.arange(N, dtype=np.int64)
    es = [d for d in divisors(n) if d > 1 and d % 3 != 0]
    F0 = bad_mask(A, 1)
    Np = np.zeros(N, dtype=bool); AA = np.zeros(N, dtype=bool); g = np.zeros(N, dtype=np.int64); bm = {}
    for e in es:
        b = bad_mask(A, e); bm[e] = b
        Np |= b
        if e % 5 != 0: AA |= b
        g[b] = np.gcd(g[b], e)
    Np &= ~F0; AA &= ~F0
    atg = np.zeros(N, dtype=bool)
    for e in es: atg |= (g == e) & bm[e]
    Exc = Np & ~atg
    todo = np.nonzero((Np & ~AA) | Exc)[0]
    # class sums of the signings to be looked at
    sums = {}
    for r, ts in cls.items():
        c = np.zeros(len(todo), dtype=np.int64)
        for t in ts: c += (todo >> t) & 1
        sums[r] = 2 * c - len(ts)
    odd = [r for r in cls if len(cls[r]) % 2 == 1]; even = [r for r in cls if len(cls[r]) % 2 == 0]
    kind_i = np.zeros(len(todo), dtype=bool)
    for t in (1, -1):
        k = np.ones(len(todo), dtype=bool)
        for r in odd: k &= (sums[r] == 3 * t)
        for r in even: k &= (sums[r] == -4 * t)
        kind_i |= k
        if sizes == (5, 5, 4, 4, 4):
            k = np.ones(len(todo), dtype=bool)
            for r in odd: k &= (sums[r] == 5 * t)
            for r in even: k &= (sums[r] == -2 * t)
            kind_i |= k
    kind_k = np.zeros(len(todo), dtype=bool)
    if sizes == (5, 5, 4, 4, 4):
        for t in (1, -1):
            k = np.ones(len(todo), dtype=bool)
            for r in odd: k &= (sums[r] == 5 * t)
            for r in even: k &= (sums[r] == 0)
            kind_k |= k
    ok = kind_i | kind_k
    nout = int((Np & ~AA).sum()); nexc = int(Exc.sum()); nnp = int(Np.sum())
    fl = []
    if not ok.all(): fl.append('a signing of N\' outside A(A) or of Exc(A) is of neither kind')
    if nout > LISTS[sizes][0]: fl.append('outside A(A) too many')
    if nexc > LISTS[sizes][0]: fl.append('(e): Exc too many')
    if nnp > LISTS[sizes][1]: fl.append('N\' too many')
    if nnp + nexc > LISTS[sizes][1] + LISTS[sizes][0]: fl.append('(e): N\' + Exc')
    exc_in_AA = int((Exc & AA).sum())
    ei = int(kind_i[np.isin(todo, np.nonzero(Exc)[0])].sum()) if nexc else 0
    ek = int(kind_k[np.isin(todo, np.nonzero(Exc)[0])].sum()) if nexc else 0
    return dict(label=label, n=n, sizes=sizes, Np=nnp, AA=int(AA.sum()), outside=nout, Exc=nexc, Exc_in_AA=exc_in_AA, Exc_kind_i=ei, Exc_kind_k=ek, FAIL=fl)

def kind17(rng, extra=None):
    # (5,5,4,4,4) at 5; the classes of five are (1^5) modulo 25, the classes of four (2,2) modulo 25;
    # S6 = one element of each subclass of two; modulo 17: S6 at 0, the sixteen others at 1..16; modulo 7: the sixteen at 0, S6 at 1..6
    c5 = list(range(5)); rng.shuffle(c5)
    els = []; s6 = []; s16 = []
    for c in c5[:2]:
        for t in range(5): s16.append(c + 5 * t)
    for c in c5[2:]:
        tt = rng.sample(range(5), 2)
        for t in tt:
            s6.append(c + 5 * t); s16.append(c + 5 * t)
    r17 = list(range(1, 17)); rng.shuffle(r17)
    r7 = list(range(1, 7)); rng.shuffle(r7)
    out = []
    mods = {25: None, 7: None, 17: None}
    for j, r25 in enumerate(s16):
        res = {25: r25, 7: 0, 17: r17[j]}
        if extra: res[extra] = rng.randrange(extra) if rng.random() < 0.5 else 0
        x, n = crt(res); out.append(x)
    for j, r25 in enumerate(s6):
        res = {25: r25, 7: r7[j], 17: 0}
        if extra: res[extra] = rng.randrange(extra) if rng.random() < 0.5 else 0
        x, n = crt(res); out.append(x)
    return out, n

def rand_struct(rng):
    # the three lists at level 1 or 2 of 5, residues at 7, 11, 13, 25 from small pools, so that the two kinds and A(A) occur
    sizes = rng.choice([(5, 5, 4, 4, 4), (6, 5, 4, 4, 3), (6, 6, 4, 3, 3)])
    primes = rng.choice([(7,), (7, 11), (7, 13), (11,), (7, 11, 13), (7, 17)])
    use25 = rng.random() < 0.6
    c5 = list(range(5)); rng.shuffle(c5)
    els = []
    pools = {p: rng.sample(range(p), min(p, rng.choice([2, 3, 7]))) for p in primes}
    for c, s in zip(c5, sizes):
        mode = rng.choice(['distinct', 'pairs', 'one'])
        for t in range(s):
            res = {}
            if use25:
                d = t % 5 if mode == 'distinct' else ((t // 2) % 5 if mode == 'pairs' else 0)
                res[25] = c + 5 * d
            else:
                res[5] = c
            for p in primes:
                res[p] = rng.choice(pools[p]) if rng.random() < 0.8 else rng.randrange(p)
            x, n = crt(res); els.append(x)
    return els, n

if __name__ == '__main__':
    seed = int(sys.argv[1]); tmax = float(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time(); cnt = 0; fails = 0; excne = 0; maxexc = 0; bylist = {}; maxout = {}
    k = 0
    while time.time() - t0 < tmax:
        k += 1
        if k <= 12:
            A, n = kind17(rng, extra=(None if k <= 6 else (11 if k <= 9 else 13))); lab = 'kind 17 built'
        else:
            A, n = rand_struct(rng); lab = 'structured random'
        r = check(A, n, lab)
        cnt += 1
        if r['FAIL']: fails += 1
        if r['Exc']: excne += 1
        maxexc = max(maxexc, r['Exc'])
        bylist[r['sizes']] = bylist.get(r['sizes'], 0) + 1
        maxout[r['sizes']] = max(maxout.get(r['sizes'], 0), r['outside'])
        if r['Exc'] or r['FAIL'] or k <= 12: print(r, flush=True)
    print('by list:', bylist, '; largest number outside A(A) by list:', maxout, flush=True)
    print(f'RESULT: {cnt} multisets of twenty-two elements, {fails} with a failed assertion; Exc(A) not empty on {excne}; largest |Exc(A)| {maxexc}', flush=True)
