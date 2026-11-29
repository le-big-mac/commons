"""Referee's test of Lemma S on fifteen elements: usage climb15.py SEED SECONDS MODE
MODE 'big': moduli with 5, 7, 11, 13 and 9 or 27;  'small': moduli with 9, 27 or 81 and two or three of the primes.
For each of the 26 first splits other than (13,1,1) in turn: a structured random multiset with that split built in,
then a climb (one residue of one element changed at a time, the split kept) towards a larger |Bad|, |II|, |III| or |II|+|III|.
EVERY multiset evaluated is held against the three columns and the total of its row (my rows26.py), against 4654,
and against Lemma T's first case; on the starts and on every improvement also the STEPS of the proof (see steps())."""
import sys, time, json, random
import numpy as np
from refcount import Eng, divisors, vp, split3, analyse
from rows26 import ROWS, nu, nup, b as BB
seed, secs, mode = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rnd = random.Random(seed); M = 15; eng = Eng(M, seed); sub = {}
def subeng(r):
    if r not in sub: sub[r] = Eng(r, seed + r)
    return sub[r]
class Mod:
    def __init__(self, comps):
        self.comps = comps; self.n = 1
        for p, a in comps: self.n *= p ** a
        self.coef = []
        for p, a in comps:
            q = p ** a; Mq = self.n // q; self.coef.append(Mq * pow(Mq, -1, q))
    def val(self, res): return sum(r * c for r, c in zip(res, self.coef)) % self.n
BIG = [[(3, 2), (5, 1), (7, 1), (11, 1), (13, 1)], [(3, 2), (5, 1), (7, 1), (11, 1), (13, 1)], [(3, 3), (5, 1), (7, 1), (11, 1), (13, 1)], [(3, 2), (5, 2), (7, 1), (11, 1), (13, 1)], [(3, 2), (5, 1), (7, 1), (11, 1)]]
SMALL = [[(3, 2), (5, 1), (7, 1)], [(3, 2), (5, 2), (7, 1)], [(3, 3), (5, 1), (7, 1)], [(3, 2), (5, 1), (7, 1), (11, 1)], [(3, 3), (5, 2)], [(3, 4), (5, 1)], [(3, 2), (5, 1), (7, 2)], [(3, 2), (5, 1), (7, 1), (13, 1)], [(3, 3), (5, 1)], [(3, 2), (5, 2)]]
def layout(p, order):
    """residues modulo p for the 15 elements, in the given order of elements"""
    u = rnd.random()
    if u < 0.4 and M >= p: sizes = [M - p + 1] + [1] * (p - 1)
    elif u < 0.5: sizes = [M]
    else:
        k = rnd.randint(2, min(p, 8)); sizes = [1] * k
        for _ in range(M - k):
            sizes[0 if rnd.random() < 0.5 else rnd.randrange(k)] += 1
    digs = rnd.sample(range(p), len(sizes)); out = {}; pos = 0
    for sz, dg in zip(sizes, digs):
        for i in order[pos:pos + sz]: out[i] = dg
        pos += sz
    return out
def start(split, comps):
    A = comps[0][1]; j0 = 1 if (A < 3 or rnd.random() < 0.8) else 2
    if len(split) == 1: j0 = A                              # (15): never splits, all residues modulo 3^A equal
    order = list(range(M)); rnd.shuffle(order); cls = []; pos = 0
    for c in split: cls.append(order[pos:pos + c]); pos += c
    res = [[0] * len(comps) for _ in range(M)]; digs = rnd.sample(range(3), len(split)); pre = rnd.randrange(3 ** (j0 - 1))
    for t, C in enumerate(cls):
        base = pre + 3 ** (j0 - 1) * digs[t]; top = 3 ** (A - j0); u = rnd.random()
        common = rnd.randrange(top)
        for i in C: res[i][0] = base + 3 ** j0 * common
        if top > 1:
            if u < 0.45 and len(C) >= 3:                      # heavy split of the class at the next level
                a, c2 = rnd.sample(C, 2); others = [x for x in range(3) if x != common % 3]
                res[a][0] = base + 3 ** j0 * (common - common % 3 + others[0]); res[c2][0] = base + 3 ** j0 * (common - common % 3 + others[1])
            elif u < 0.7:
                for i in C: res[i][0] = base + 3 ** j0 * rnd.randrange(top)
            elif u < 0.85:
                for i in C: res[i][0] = base + 3 ** j0 * (common - common % 3 + rnd.randrange(3))
    for ci in range(1, len(comps)):
        p, a = comps[ci]; u = rnd.random()
        if u < 0.5: od = list(range(M)); rnd.shuffle(od)
        else:
            od = [i for C in cls for i in C]
            if rnd.random() < 0.5: od.reverse()
            k = rnd.randrange(M) if rnd.random() < 0.5 else 0; od = od[k:] + od[:k]
        lay = layout(p, od)
        for i in range(M):
            r = lay[i]
            for lev in range(1, a):
                r += p ** lev * (0 if rnd.random() < 0.7 else rnd.randrange(p))
            res[i][ci] = r
    return res, j0
def neighbour(res, comps, j0):
    new = [r[:] for r in res]; i = rnd.randrange(M); u = rnd.random()
    if u < 0.12:                                             # exchange the residues prime to 3 of two elements
        j = rnd.randrange(M); new[i][1:], new[j][1:] = res[j][1:], res[i][1:]; return new
    ci = rnd.randrange(len(comps)); p, a = comps[ci]; q = p ** a
    if ci == 0:
        low = res[i][0] % 3 ** j0; top = 3 ** (a - j0)
        if top == 1: return neighbour(res, comps, j0)
        same = [j for j in range(M) if res[j][0] % 3 ** j0 == low and j != i]
        if same and rnd.random() < 0.5: new[i][0] = res[rnd.choice(same)][0]
        else: new[i][0] = low + 3 ** j0 * rnd.randrange(top)
        return new
    j = rnd.randrange(M); v = rnd.random()
    if v < 0.45: new[i][ci] = res[j][ci]
    elif v < 0.75: new[i][ci] = rnd.randrange(q)
    else: new[i][ci] = (res[j][ci] + rnd.randrange(1, p) * (q // p)) % q
    return new
def idx_of(signs):
    """index (first sign +) of sign vectors given as an array (k, r)"""
    s = signs * signs[:, :1]; bits = (s[:, 1:] < 0).astype(np.int64)
    return bits @ (1 << np.arange(s.shape[1] - 1)) if s.shape[1] > 1 else np.zeros(len(s), np.int64)
def steps(B, n, split, bv):
    """the steps of the proof of Lemma S, from the definition: for every signing of III the restriction to every class is a
    bad signing of that class; for every signing of II and every two nonempty classes T, T' the signing (eps|T, -eps|T')
    of T + T' is bad at some e prime to 3, and if a class is empty eps|T is bad at some e prime to 3."""
    j0, sp, parts = split3(B, n); assert sp == split
    if j0 is None: return 0, 0
    H = eng.H; II = np.zeros(H, bool); III = np.zeros(H, bool)
    for d, v in bv.items():
        j = vp(d, 3)
        if j == j0: II |= v
        elif j > j0: III |= v
    i3 = np.nonzero(III)[0]; i2 = np.nonzero(II)[0]; chk = 0
    if i3.size:
        for T in parts:
            if len(T) == 1: raise AssertionError(('III with a single class', B, n))
            e = subeng(len(T)); sb = np.zeros(e.H, bool)
            for v in e.allbad([B[i] for i in T], n).values(): sb |= v
            assert sb[idx_of(eng.E[i3][:, T])].all(), ('Lemma T, third case', B, n, T); chk += 1
    if i2.size:
        def Nset(idxs):
            e = subeng(len(idxs)); sb = np.zeros(e.H, bool); A = [B[i] for i in idxs]
            for d in divisors(n):
                if d % 3: sb |= e.badvec(A, d, n)
            return sb
        if len(parts) == 2:
            for T in parts:
                assert len(T) > 1, ('II with single + empty', B, n)
                assert Nset(T)[idx_of(eng.E[i2][:, T])].all(), ('slice 0', B, n, T); chk += 1
        else:
            for x in range(3):
                for y in range(x + 1, 3):
                    T, T2 = parts[x], parts[y]; S = eng.E[i2][:, T + T2].copy(); S[:, len(T):] *= -1
                    assert Nset(T + T2)[idx_of(S)].all(), ('Lemma G (i) for two classes', B, n, T, T2); chk += 1
    return int(i2.size), chk
SPLITS = list(ROWS); best = {s: dict(multisets=0, N=0, II=0, III=0, total=0, arg_total=None, arg_II=None, arg_III=None) for s in SPLITS}
count = 0; fails = []; stepchecks = 0; climbs = 0; t0 = time.time(); bymod = {}; over4654 = 0
def evaluate(res, mod, split):
    global count, over4654
    B = [mod.val(r) for r in res]; n = mod.n
    sp, N, II, III, tot, ok, bv = analyse(eng, B, n); assert sp == split, (sp, split)
    rN, rII, rIII, rtot, _ = ROWS[split]; count += 1; bymod[n] = bymod.get(n, 0) + 1
    e = best[split]; e['multisets'] += 1
    if tot > 4654: over4654 += 1
    if N > rN or II > rII or III > rIII or tot > rtot or tot > 4654 or not ok: fails.append((split, B, n, N, II, III, tot, ok))
    if N > e['N']: e['N'] = N
    if II > e['II']: e['II'] = II; e['arg_II'] = (B, n)
    if III > e['III']: e['III'] = III; e['arg_III'] = (B, n)
    if tot > e['total']: e['total'] = tot; e['arg_total'] = (B, n, N, II, III)
    return dict(tot=tot, II=II, III=III, both=II + III), B, n, bv
k = 0
while time.time() - t0 < secs:
    split = SPLITS[k % len(SPLITS)]; k += 1; comps = rnd.choice(BIG if mode == 'big' else SMALL); mod = Mod(comps)
    obj = rnd.choice(['tot', 'tot', 'II', 'III', 'both']); res, j0 = start(split, comps)
    cur, B, n, bv = evaluate(res, mod, split); stepchecks += steps(B, n, split, bv)[1]; climbs += 1
    budget = int(sys.argv[4]) if len(sys.argv) > 4 else (25 if mode == 'big' else 60); stale = 0
    for _ in range(budget):
        if time.time() - t0 > secs: break
        new = neighbour(res, comps, j0); val, B, n, bv = evaluate(new, mod, split)
        if val[obj] > cur[obj]:
            res, cur = new, val; stale = 0; stepchecks += steps(B, n, split, bv)[1]
        elif val[obj] == cur[obj] and rnd.random() < 0.5: res, cur = new, val
print(json.dumps(dict(seed=seed, mode=mode, seconds=round(time.time() - t0, 1), multisets=count, climbs=climbs, step_checks=stepchecks,
                      failures=len(fails), failure_list=[str(f) for f in fails[:20]], over_4654=over4654, by_modulus={str(a): c for a, c in sorted(bymod.items())},
                      rows={str(s): dict(v, allowed=ROWS[s][:4]) for s, v in best.items()}), default=str))
