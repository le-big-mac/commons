# ra10.py -- referee z20ba: Statement 4 (Lemma A10) of Z20b against exact counts (own counter zcore.py).
# (H10) with i = 1: B on Z_n (n prime to 3 here), D = the class 0 modulo 5 (at most ten elements), the classes 1, 2, 3 of at
# most four elements, the class 4 not met by U.  U has an even number of elements.
# For EVERY signing eta of U with sum != 0 and EVERY divisor 5^k*m of n (k >= 1, 5 not | m) at which it is bad:
#   ASSERT  (bad at m and m > 1)  or  (ii) at this k and this m, clause by clause.
# For EVERY signing of N'(U): ASSERT kind E (bad at some e > 1 prime to 5) or (ii) for some (k, m) at which it is bad;
#   and: if (ii) holds, the sum is +-10 or +-2; if U holds at most nine elements of D, every signing of N'(U) is of the kind E.
# usage: ra10.py seed count tmax [control]
import sys, time, random
import numpy as np
from zcore import *

def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        M = n // q
        x += r * M * pow(M, -1, q)
    return x % n

def bad_at(m, elems, signs):
    if not elems: return True
    V = vecs(m, elems)
    return not np.any(np.array(signs, dtype=np.int64) @ V)

def classes_mod(elems, idx, q):
    cl = {}
    for t in idx: cl.setdefault(elems[t] % q, []).append(t)
    return cl

def structure(U, Didx, k):
    """(a), (b), (c) or None for the ten elements Didx at level k; returns (name, data)"""
    if len(Didx) != 10: return None
    lo = classes_mod(U, Didx, 5**(k-1)); hi = classes_mod(U, Didx, 5**k)
    sz = sorted((len(v) for v in hi.values()), reverse=True)
    if len(lo) == 2 and sorted(len(v) for v in lo.values()) == [5, 5] and len(hi) == 10: return ('a', None)
    if len(lo) == 1 and sz == [2, 2, 2, 2, 2]: return ('b', None)
    if len(lo) == 1 and sz == [6, 1, 1, 1, 1]:
        six = [v for v in hi.values() if len(v) == 6][0]
        singles = [v[0] for v in hi.values() if len(v) == 1]
        return ('c', (six, singles))
    return None

def live(U, k):
    lo = {}
    for b in U: lo.setdefault(b % 5**(k-1), set()).add(b % 5**k)
    return any(len(v) == 5 for v in lo.values())

def check_ii(n, U, Didx, sg, k, m, ilev=1):
    """clause (ii) of Statement 4 for the signing sg (list of +-1) at this k and this m; returns (True, name) or (False, why)"""
    if k <= ilev: return False, 'k <= i'
    if not live(U, k): return False, 'level k not live'
    st = structure(U, Didx, k)
    if st is None: return False, 'no structure (or fewer than ten of D)'
    sigma = sum(sg)
    if st[0] in 'ab':
        v = sg[Didx[0]]
        if any(sg[t] != v for t in Didx): return False, 'signs on D'
        if sigma != 10 * v: return False, 'sum'
    else:
        six, singles = st[1]
        v = sg[singles[0]]
        if any(sg[t] != v for t in singles) or any(sg[t] != -v for t in six): return False, 'signs on D (c)'
        if sigma != -2 * v: return False, 'sum (c)'
        if m % 7: return False, '7 does not divide m'
        okj = False
        j = 1
        while m % 7**j == 0:
            good = True
            for s0 in singles:
                seven = six + [s0]
                if len(set(U[t] % 7**j for t in seven)) != 7 or len(set(U[t] % 7**(j-1) for t in seven)) != 1: good = False
            if good: okj = True
            j += 1
        if not okj: return False, 'no level of 7 with seven classes'
    rest = [t for t in range(len(U)) if t not in Didx]
    for V in classes_mod(U, rest, 5**k).values():
        if len(V) not in (2, 4): return False, 'a class V of size other than 2, 4'
        if sum(sg[t] for t in V) != 0: return False, 'a class V with sum != 0'
        if not bad_at(m, [U[t] for t in V], [sg[t] for t in V]): return False, 'a class V not bad at m'
    return True, st[0]

MODS = [([25, 7], 3), ([125, 7], 3), ([25, 49], 2), ([25, 7, 11], 3), ([25, 7, 13], 3), ([125, 7, 11], 2), ([25, 7, 11, 13], 1), ([125, 49], 1), ([25, 49, 11], 1), ([125, 7, 13], 1)]

def gen(rng, control=False):
    mods = rng.choices([m for m, w in MODS], weights=[w for m, w in MODS])[0]
    q5 = mods[0]; lev = 2 if q5 == 25 else 3
    # D: ten residues modulo q5, all = 0 modulo 5
    style = rng.choice(['a', 'b', 'b', 'c', 'c', 'c', 'near', 'near', 'rand', 'third', 'nine'])
    if style == 'a' and lev < 3: style = 'b'
    def digits(sizes):  # second digit (residue modulo 25 is 5*digit) by a list of sizes
        ds = list(range(5)); rng.shuffle(ds); out = []
        for s, d in zip(sizes, ds): out += [d] * s
        return out
    special = None
    if style == 'a':
        d2 = digits([5, 5]); d3 = list(range(5)) + list(range(5))
        if rng.random() < 0.3: d3[rng.randrange(10)] = rng.randrange(5)     # near miss
    elif style == 'b':
        d2 = digits([2, 2, 2, 2, 2]); d3 = [rng.choice([0, 0, 0, 1]) for _ in range(10)]
        if rng.random() < 0.25: d2[rng.randrange(10)] = rng.randrange(5)
        if lev == 3 and rng.random() < 0.3:      # (2,2,2,2,2) one level higher, inside one class modulo 25
            d3 = d2; d2 = [0] * 10
    elif style == 'c':
        d2 = digits([6, 1, 1, 1, 1]); d3 = [rng.choice([0, 0, 0, 1]) for _ in range(10)]
        special = 'c'
        if lev == 3 and rng.random() < 0.3:
            d3 = d2; d2 = [0] * 10
    elif style == 'third':
        d2 = digits([6, 1, 1, 1, 1]); special = 'c'
        d3 = rng.choice([[0, 1, 2, 3, 4, 0], [0, 0, 1, 2, 3, 4], [0, 1, 2, 3, 4, 4], [0, 0, 0, 1, 1, 1]]) + [rng.randrange(5) for _ in range(4)]
    elif style == 'near':
        d2 = digits(rng.choice([[4, 2, 2, 1, 1], [3, 3, 2, 1, 1], [5, 2, 1, 1, 1], [4, 3, 1, 1, 1], [5, 5], [3, 3, 3, 1], [4, 4, 2], [7, 1, 1, 1], [6, 2, 1, 1], [6, 4], [8, 2], [10], [2, 2, 2, 2, 1, 1][:5] + [0], [3, 2, 2, 2, 1]]))
        while len(d2) < 10: d2.append(rng.randrange(5))
        d3 = [rng.randrange(5) if rng.random() < 0.5 else 0 for _ in range(10)]
    elif style == 'nine':
        d2 = digits(rng.choice([[5, 1, 1, 1, 1], [3, 3, 1, 1, 1], [3, 1, 1, 1, 1], [1, 1, 1, 1, 1], [5, 1, 1, 1, 1, ], [2, 2, 2, 2, 1]]))
        d3 = [rng.choice([0, 0, 1]) for _ in range(len(d2))]
    else:
        d2 = [rng.randrange(5) for _ in range(10)]; d3 = [rng.randrange(5) for _ in range(10)]
    nD = len(d2)
    if control:
        d2 = d2 + [rng.randrange(5), rng.randrange(5)]; d3 = d3 + [0, 0]; nD = len(d2)     # twelve elements in D: (H10) broken
    r5 = [5 * a + (25 * b if lev == 3 else 0) for a, b in zip(d2, d3)]
    # the other classes of B modulo 5: 1, 2, 3
    sizes_other = rng.choice([[2], [4], [2, 2], [4, 2], [2, 2, 2], [4, 2], [2], [], [3, 1], [3, 3], [1, 1], [4, 1, 1], [3]])
    cls = [1, 2, 3]; rng.shuffle(cls)
    other = []   # (class modulo 5, group id)
    for s, c in zip(sizes_other, cls):
        for _ in range(s): other.append(c)
    r5o = []
    for c in other:
        hi = rng.choice([0, 0, 0, 1]) if rng.random() < 0.8 else rng.randrange(5)
        hi3 = rng.choice([0, 0, 0, 2]) if lev == 3 else 0
        r5o.append(c + 5 * hi + 25 * hi3)
    R5 = r5 + r5o
    ilev = 2 if (not control and rng.random() < 0.3 and mods in ([25, 7], [125, 7], [25, 7, 11], [25, 7, 13], [25, 49])) else 1
    if ilev == 2:
        R5 = [5 * x for x in R5]; mods = [5 * mods[0]] + mods[1:]
    N = len(R5)
    res = [R5]
    # the other primes
    for q in mods[1:]:
        p = 7 if q in (7, 49) else q
        mode = rng.choice(['flat', 'flat', 'pal2', 'pal3', 'byclass', 'rand']) if p != 7 else rng.choice(['flat', 'pal2', 'pal2', 'pal3', 'byclass', 'seven', 'full7', 'full7'])
        if special == 'c' and p == 7 and rng.random() < 0.75: mode = 'seven'
        if special == 'c' and p in (11, 13) and rng.random() < 0.25: mode = 'six'
        if mode == 'flat': r = [rng.randrange(q)] * N
        elif mode in ('pal2', 'pal3'):
            pal = [rng.randrange(q) for _ in range(int(mode[-1]))]; r = [rng.choice(pal) for _ in range(N)]
        elif mode == 'byclass':
            key = {}; r = []
            for x in R5:
                kx = x % 5 if rng.random() < 0.9 else rng.randrange(100)
                if kx not in key: key[kx] = rng.randrange(q)
                r.append(key[kx])
        elif mode in ('seven', 'six'):
            # the six of (6,1,1,1,1) in six classes modulo p, everything else in the seventh (or another) class
            topdig = d3 if (lev == 3 and len(set(d2)) == 1) else d2
            cnt = {}
            for a in topdig[:10]: cnt[a] = cnt.get(a, 0) + 1
            big = max(cnt, key=cnt.get)
            free = list(range(p)); rng.shuffle(free)
            r0 = free[0]; six = free[1:7]; r = []; kk = 0
            for t in range(N):
                if t < len(topdig) and topdig[t] == big and kk < 6: r.append(six[kk]); kk += 1
                else: r.append(r0)
            if rng.random() < 0.2: r[rng.randrange(N)] = rng.randrange(p)
            if q == 49: r = [x + 7 * rng.choice([0, 0, 1]) for x in r]
        elif mode == 'full7':
            sz = rng.choice([[2] * 7, [4, 2, 2, 2, 2, 2, 2], [2] * 7, [4, 4, 2, 2, 2, 2, 2], [6, 2, 2, 2, 2, 2, 2]])
            r = []
            for c7, s7 in enumerate(sz): r += [c7] * s7
            r = r[:N]
            while len(r) < N: r.append(rng.randrange(7))
            rng.shuffle(r)
            if q == 49: r = [x + 7 * rng.choice([0, 0, 1]) for x in r]
        else: r = [rng.randrange(q) for _ in range(N)]
        res.append(r)
    n = 1
    for q in mods: n *= q
    B = [crt([res[z][t] for z in range(len(mods))], mods) for t in range(N)]
    # U: D whole (or 5 to 9 of it), and what of the others keeps the number even, 10 to 16
    Dall = list(range(nD)); Oall = list(range(nD, N))
    u = rng.random()
    if u < 0.75 or control: Dsel = Dall
    else: Dsel = sorted(rng.sample(Dall, rng.randrange(5, min(9, nD) + 1)))
    Osel = Oall[:]
    if control and rng.random() < 0.5:
        # U meets the fifth class too: add elements of class 4
        extra = [crt([4 + 5 * rng.randrange(5) + (25 * rng.randrange(5) if lev == 3 else 0)] + [rng.choice(res[z]) for z in range(1, len(mods))], mods) for _ in range(2)]
        B = B + extra; Osel = Osel + [len(B) - 2, len(B) - 1]
    while (len(Dsel) + len(Osel)) % 2 or len(Dsel) + len(Osel) > 16:
        if Osel: Osel.pop(rng.randrange(len(Osel)))
        else: Dsel.pop(rng.randrange(len(Dsel)))
    idx = Dsel + Osel
    if len(idx) < 8: return None
    U = [B[t] for t in idx]
    Didx = [z for z, t in enumerate(idx) if B[t] % 5**ilev == 0]
    assert len(set(b % 5**(ilev-1) for b in U)) == 1 and len(set(b % 5**ilev for b in U)) <= 4 or control
    return n, U, Didx, style, nD, ilev

def run(seed, count, tmax, control):
    rng = random.Random(seed)
    t0 = time.time()
    st = dict(U=0, sizes={}, np=0, kindE=0, ii={'a': 0, 'b': 0, 'c': 0}, pairs=0, klow=0, kat=0, lev2=0, pairs_i=0, pairs_ii=0, both=0, fail=0, failU=0, neither=0, nine=0, nineN=0, with11=0, np11=0)
    why = {}
    while st['U'] < count and time.time() - t0 < tmax:
        g = gen(rng, control)
        if g is None: continue
        n, U, Didx, style, nD, ilev = g
        m_ = len(U)
        divs, mask = badmask(n, U)
        sig = subsum(m_, range(m_))
        st['U'] += 1; st['sizes'][m_] = st['sizes'].get(m_, 0) + 1
        has11 = (n % 11 == 0 or n % 13 == 0); st['with11'] += has11
        fewD = len(Didx) <= 9; st['nine'] += fewD; st['lev2'] += (ilev == 2)
        one = bits(divs, lambda x: x > 1)
        idx = np.flatnonzero((sig != 0) & ((mask & one) != 0))
        failed_here = False
        for s in idx:
            s = int(s); mk = int(mask[s])
            if s >= (1 << (m_ - 1)): continue          # a signing and its negative: one of the two
            sg = [-1 if (s >> t) & 1 else 1 for t in range(m_)]
            st['np'] += 1; st['np11'] += has11; st['nineN'] += fewD
            badd = [d for k, d in enumerate(divs) if (mk >> k) & 1]
            kindE = any(d > 1 and d % 5 for d in badd)
            st['kindE'] += kindE
            anyii = None
            for d in badd:
                if d % 5: continue
                k = 0; m = d
                while m % 5 == 0: m //= 5; k += 1
                st['pairs'] += 1
                ok_i = (m > 1 and m in badd)
                ok_ii, what = check_ii(n, U, Didx, sg, k, m, ilev)
                st['klow'] += (k < ilev); st['kat'] += (k >= ilev and ok_i)
                st['pairs_i'] += ok_i; st['pairs_ii'] += ok_ii; st['both'] += (ok_i and ok_ii)
                if ok_ii:
                    anyii = what
                    if abs(sum(sg)) not in (10, 2): st['fail'] += 1; failed_here = True; why['(ii) with another sum'] = why.get('(ii) with another sum', 0) + 1
                if not (ok_i or ok_ii):
                    st['fail'] += 1; failed_here = True; why[what] = why.get(what, 0) + 1
                    if not control and st['fail'] <= 5: print('FAILURE', n, U, Didx, sg, 'divisor', d, what, flush=True)
            if anyii: st['ii'][anyii] += 1
            if not kindE and not anyii:
                st['neither'] += 1; failed_here = True
                if not control and st['neither'] <= 5: print('NEITHER', n, U, Didx, sg, badd, flush=True)
            if fewD and not kindE:
                st['fail'] += 1; failed_here = True; why['nine of D and not of the kind E'] = why.get('nine of D and not of the kind E', 0) + 1
        st['failU'] += failed_here
    print(f"seed {seed}{' CONTROL ((H10) broken)' if control else ''}: {st['U']} sub-multisets U (by size: {sorted(st['sizes'].items())}); on a modulus with 11 or 13: {st['with11']}; "
          f"with at most nine elements of D: {st['nine']}; signings of N'(U) (one of each pair eta, -eta): {st['np']} (on a modulus with 11 or 13: {st['np11']}; with at most nine of D: {st['nineN']}); "
          f"of the kind E: {st['kindE']}; with (ii) at some (k, m), by structure: {st['ii']}; pairs (signing, divisor 5^k m at which it is bad): {st['pairs']}, with (i): {st['pairs_i']} (of these with k >= i: {st['kat']}), with k < i: {st['klow']}, sub-multisets with i = 2: {st['lev2']}, with (ii): {st['pairs_ii']}, with both: {st['both']}; "
          f"signings neither of the kind E nor with (ii): {st['neither']}; failures: {st['fail']} in {st['failU']} sub-multisets {why if why else ''}; {time.time()-t0:.0f}s", flush=True)

if __name__ == '__main__':
    run(int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), len(sys.argv) > 4)
