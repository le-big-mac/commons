"""Role R888.  Lemma III888 against exact counts: three multisets of eight elements on one odd modulus; the triples of bad
signings that are bad at one common divisor and not all three of sum 0, counted exactly (exactn.Signings.bad_at for each
class and each divisor; a triple is counted by the sets of divisors of its three parts), with the clauses of R866's Lemma L8
that the proof uses asserted on every class met (|O| <= 8; one level for each signing of O, at least the split level; at most
24 signings of sum 0 bad at some d with v_3(d) >= the least level), and triples <= F <= 57248 asserted.
Random triples and walks that raise the count; with a fourth argument 'templ' every start is three classes drawn from
templates of the 3-splits (4,2,2) (four times as often), (6,2), (3,3,2), (5,3), (6,1,1), (4,3,1), each at a split level
of its own.   usage: srch3.py seconds seed n1,n2,... [templ]"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
SUM8 = np.array([8 - 2 * bin(x).count('1') for x in range(256)])
S8 = exactn.Signings(8)
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
CACHE = {}
def cls(X, n, DIV):
    key = (n, tuple(sorted(X)))
    if key in CACHE: return CACHE[key]
    Xs = list(key[1]); sig = np.zeros(256, dtype=np.int64)        # bit q of sig[eta]: bad at DIV[q]
    for q, d in enumerate(DIV):
        idx = S8.bad_at(Xs, d); sig[idx] |= (1 << q)
    O = np.flatnonzero((sig != 0) & (SUM8 != 0)); assert len(O) <= 8, ('more than 8 in O', Xs)
    j = None; t = 1
    while n % 3 ** t == 0:
        if len({x % 3 ** t for x in Xs}) > 1: j = t; break
        t += 1
    lev = {}
    for eta in O:
        L = {v3(d) for q, d in enumerate(DIV) if (int(sig[eta]) >> q) & 1}; assert len(L) == 1, ('two levels', Xs, int(eta), L)
        a = L.pop(); assert j is not None and a >= j, ('level below the split level', Xs); lev[a] = lev.get(a, 0) + 1
    m = min(lev) if lev else 10 ** 6
    if lev:
        mask = 0
        for q, d in enumerate(DIV):
            if v3(d) >= m: mask |= (1 << q)
        zc = int((((sig & mask) != 0) & (SUM8 == 0)).sum()); assert zc <= 24, ('more than 24', Xs, zc)
    groups = {}
    for eta in range(256):
        if sig[eta]: 
            k = (int(sig[eta]), SUM8[eta] == 0); groups[k] = groups.get(k, 0) + 1
    if len(CACHE) > 200000: CACHE.clear()
    CACHE[key] = (list(groups.items()), lev, m)
    return CACHE[key]
def triples(Xs, n, DIV):
    c = [cls(X, n, DIV) for X in Xs]; tot = 0
    for (s1, z1), w1 in c[0][0]:
        for (s2, z2), w2 in c[1][0]:
            s12 = s1 & s2
            if not s12: continue
            for (s3, z3), w3 in c[2][0]:
                if (s12 & s3) and not (z1 and z2 and z3): tot += w1 * w2 * w3
    F = 0
    for v in range(0, v3(n) + 1):
        zeta = [70 if v < c[t][2] else 24 for t in range(3)]
        F += (c[0][1].get(v, 0) + zeta[0]) * (c[1][1].get(v, 0) + zeta[1]) * (c[2][1].get(v, 0) + zeta[2]) - zeta[0] * zeta[1] * zeta[2]
    assert tot <= F <= 57248, (Xs, tot, F)
    return tot
if __name__ == '__main__':
    secs = float(sys.argv[1]); seed = int(sys.argv[2]); ns = [int(x) for x in sys.argv[3].split(',')]
    TEMPL = len(sys.argv) > 4 and sys.argv[4] == 'templ'
    rng = random.Random(seed); t0 = time.time(); overall = (-1, None, None); counts = 0; walks = 0
    for q, n in enumerate(ns):
        DIV = exactn.divisors(n); tend = t0 + secs * (q + 1) / len(ns); bestn = (-1, None); hist = {}
        while time.time() < tend:
            style = rng.random()
            if TEMPL:                # each class from a template of a 3-split, at a split level of its own, higher digits from a small pool
                Xs = []; V = v3(n)
                for t in range(3):
                    a = rng.randrange(1, V + 1); base = rng.randrange(3 ** (a - 1)); pat = rng.choice(([0, 0, 0, 0, 1, 1, 2, 2],) * 4 + ([0, 0, 0, 0, 0, 0, 1, 1], [0, 0, 0, 1, 1, 1, 2, 2], [0, 0, 0, 0, 0, 1, 1, 1], [0, 0, 0, 0, 0, 0, 1, 2], [0, 0, 0, 0, 1, 1, 1, 2]))
                    pool = [rng.randrange(n // 3 ** a) for i in range(rng.choice((1, 1, 2, 3)))]; hi = {c: rng.choice(pool) for c in range(3)}
                    X = [(base + 3 ** (a - 1) * c + 3 ** a * (hi[c] if rng.random() < 0.85 else rng.choice(pool))) % n for c in pat]; Xs.append(X)
            elif style < 0.4: Xs = [[rng.randrange(n) for i in range(8)] for t in range(3)]
            elif style < 0.7:      # few residues, repeated (pairs and fours)
                Xs = []
                for t in range(3):
                    pool = [rng.randrange(n) for i in range(rng.choice((2, 3, 4)))]; Xs.append([rng.choice(pool) for i in range(8)])
            else:                   # classes that split late: all congruent modulo a power of 3
                Xs = []
                for t in range(3):
                    a = rng.randrange(0, v3(n)); base = rng.randrange(n); Xs.append([(base + 3 ** a * rng.randrange(n)) % n for i in range(8)])
            cur = triples(Xs, n, DIV); counts += 1; stall = 0; walks += 1
            while stall < 300 and time.time() < tend:
                t = rng.randrange(3); i = rng.randrange(8); old = Xs[t][i]
                r = rng.random()
                if r < 0.4: new = rng.randrange(n)
                elif r < 0.7: new = Xs[t][rng.randrange(8)]
                else: new = (old + 3 ** rng.randrange(0, v3(n) + 1) * rng.randrange(1, 9)) % n
                if new == old: stall += 1; continue
                Xs[t][i] = new; val = triples(Xs, n, DIV); counts += 1
                if val > cur: cur = val; stall = 0
                elif val == cur: stall += 1
                else: Xs[t][i] = old; stall += 1
            hist[cur] = hist.get(cur, 0) + 1
            if cur > bestn[0]: bestn = (cur, [sorted(x) for x in Xs])
        top = sorted(hist.items(), reverse=True)[:6]
        print(f'Z_{n}: largest number of triples met {bestn[0]} at {bestn[1]}; the ends of the walks, largest values (value, walks): {top}', flush=True)
        if bestn[0] > overall[0]: overall = (bestn[0], n, bestn[1])
    print(f'srch3{" (starts from templates)" if TEMPL else ""}: seed {seed}, {counts} exact counts of triples in {walks} walks, {round(time.time() - t0)} s; every class met passed the clauses of Lemma L8 that the proof uses (asserted); triples <= F <= 57248 asserted at every count; largest number met {overall[0]} on Z_{overall[1]}')
