r"""Referee's test of the row (10,2,2) of Theorem A14, piece by piece, from the definitions (rlib.pieces: exact).
Multisets of fourteen elements with first split (10,2,2) (classes C, P, P' modulo 3^(j0)), built in several ways.
Asserted on every multiset (numbers of signings of 16384):
  a  a signing bad at 3^j e with 0 < j < j0 is bad at a divisor prime to 3 (Lemma T, first case)
  b  |N'(B)| <= 34
  c  T-part: every signing of II outside F0 with sigma(C) = sigma(P) has three equal sums +-2 (lies in T)
  d  S = II outside F0, T, N'(B):  |S| <= 8;  eps -> eta = (eps|C, -eps|P) is injective on S, and so is eps -> eta';
     eta lies in N'(A) (A = C u P, counted from the definition) and |N'(A)| <= 8, |N'(A')| <= 8
  e  II outside F0 and N'(B) <= 428;  II outside F0 <= 436
  f  every signing of III outside F0 has opposite signs on P and on P';  III outside F0 <= 160
  g  IIIx = III outside F0 and N'(B) <= 152; its restrictions to C lie in (II(C) u III(C)) \ F0(C) (from the definition
     for the ten-element multiset C), and that set has at most 38 signings
  h  Bad \ F0 <= 614, and Bad \ F0 = T-part u S u IIIx u N'(B)
usage: piec.py SEED SECONDS n1,n2,... [kinds]"""
import sys, time, random
from collections import Counter
import numpy as np
import rlib

SEED = int(sys.argv[1]); SECS = float(sys.argv[2]); MODS = [int(x) for x in sys.argv[3].split(',')]
KINDS = sys.argv[4].split(',') if len(sys.argv) > 4 else ['pairs', 'pp', 'rand', 'cross', 'near', 'seven']
rng = random.Random(SEED)

def factor(n):
    f = []; p = 3
    while n > 1:
        if n % p == 0:
            q = 1
            while n % p == 0: n //= p; q *= p
            f.append((p, q))
        p += 2
    return f

E2 = ([97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870], 945)

def idx_of(sub):
    """index in the half array of the signing given by rows `sub` (signs, first column +1)"""
    bits = ((1 - sub[:, 1:]) // 2).astype(np.int64)
    return bits @ (1 << np.arange(sub.shape[1] - 1, dtype=np.int64))

def pool_comp(p, q, k):
    """k residues modulo q = p^b drawn from a small random pool (so that many are congruent, at several levels)"""
    s = rng.choice([1, 2, 2, 3, 3, 4, 5, 5, 7, q])
    pool = []
    for _ in range(s):
        if pool and rng.random() < 0.3: pool.append((rng.choice(pool) + (q // p) * rng.randrange(p)) % q)
        else: pool.append(rng.randrange(q))
    return [rng.choice(pool) for _ in range(k)]

def three_comp(q, kind):
    """3-part residues of the 14 elements (10 in C, 2 in P, 2 in P'), split (10,2,2) at a random possible level"""
    a = rlib.v3(q)
    j0 = 1 if a == 1 or rng.random() < 0.75 else rng.randrange(1, a + 1)
    base = rng.randrange(3 ** (j0 - 1))
    rest = q // 3 ** j0
    out = []
    # the deeper digits of C: random, or (6,2,2) below, or all equal
    mode = rng.choice(['rand', 'six', 'six', 'equal', 'tree'])
    cdig = []
    if rest == 1: cdig = [0] * 10
    elif mode == 'rand': cdig = [rng.randrange(rest) for _ in range(10)]
    elif mode == 'equal': cdig = [rng.randrange(rest)] * 10
    elif mode == 'six':
        perm = rng.sample(range(3), 3)
        tops = [perm[0]] * 6 + [perm[1]] * 2 + [perm[2]] * 2
        r2 = rest // 3
        if r2 == 1: low = [0] * 10
        else:
            sm = rng.choice(['222', 'rand', '411', '33'])
            if sm == '222': low6 = [0, 0, 1, 1, 2, 2]
            elif sm == '411': low6 = [0, 0, 0, 0, 1, 2]
            elif sm == '33': low6 = [0, 0, 0, 1, 1, 1]
            else: low6 = [rng.randrange(3) for _ in range(6)]
            r3 = r2 // 3
            low = [l + 3 * (rng.randrange(r3) if rng.random() < 0.3 else 0) for l in low6]
            pr = [rng.randrange(r2) for _ in range(2)]
            low += [pr[0], pr[0] if rng.random() < 0.8 else rng.randrange(r2), pr[1], pr[1] if rng.random() < 0.8 else rng.randrange(r2)]
        cdig = [t + 3 * l for t, l in zip(tops, low)]
    else:
        pool = [rng.randrange(rest) for _ in range(rng.choice([2, 3, 4]))]
        cdig = [rng.choice(pool) for _ in range(10)]
    for t in range(10): out.append((base + 3 ** (j0 - 1) * (0 + 3 * cdig[t])) % q)
    for cls in (1, 2):
        d1 = rng.randrange(rest); d2 = d1 if rng.random() < 0.7 else rng.randrange(rest)
        out.append((base + 3 ** (j0 - 1) * (cls + 3 * d1)) % q); out.append((base + 3 ** (j0 - 1) * (cls + 3 * d2)) % q)
    return out

def build(n, kind):
    f = factor(n); mods = [q for p, q in f]
    if kind == 'near':
        B0, n0 = E2
        if n % n0: return None
        B = [b + n0 * rng.randrange(n // n0) for b in B0] if n > n0 else list(B0)
        for _ in range(rng.choice([1, 1, 2, 3])):
            i = rng.randrange(14); p, q = rng.choice(f)
            if p == 3: B[i] = (B[i] + 3 * (n // q) * pow(n // q, -1, q) * rng.randrange(q // 3)) % n     # keep the class modulo 3
            else: B[i] = (B[i] + (n // q) * rng.randrange(q)) % n
        return B
    comps = []
    if kind == 'ext':
        # seven pairs laid as the conditions of Corollary D ask, the roles of the pairs at 5 and at 7 drawn at random:
        # at 3: K = three pairs in one class modulo 9, apart modulo 27; two pairs in the two other classes modulo 9 of
        # the class 0 modulo 3; P, P' in the classes 1, 2 modulo 3.  At 5: classes (4,4,2,2,2) by pairs.  At 7: seven classes
        # (4 times in 5), or random.
        if n % 945: return None
        for p, q in f:
            if p == 3:
                base7 = [0, 9, 18, 3 + 9 * rng.randrange(3), 6 + 9 * rng.randrange(3), 1 + 3 * rng.randrange(9), 2 + 3 * rng.randrange(9)]
                c = [(b + 27 * rng.randrange(q // 27)) % q for b in base7]
            elif p == 5:
                perm = rng.sample(range(7), 7); cls5 = rng.sample(range(5), 5); lab = [0, 0, 1, 1, 2, 3, 4]; c = [0] * 7
                for pos, pr in enumerate(perm): c[pr] = (cls5[lab[pos]] + 5 * rng.randrange(q // 5)) % q
            elif p == 7:
                perm = rng.sample(range(7), 7) if rng.random() < 0.8 else [rng.randrange(7) for _ in range(7)]
                c = [(perm[t] + 7 * rng.randrange(q // 7)) % q for t in range(7)]
            else:
                c = pool_comp(p, q, 7)
            comps.append([c[t // 2] for t in range(14)])
        return [rlib.crt([c[t] for c in comps], mods) for t in range(14)]
    if kind == 'seven':
        # A = C u P of twelve elements with the structure ((6,1^6); 0) of 7 and (3,1,1,1,1) of 5 on T u {b_0}
        # (case (i) of the proof of T12's Lemma N12); P two random elements of A; P' congruent to P modulo the 5- and 7-parts
        if n % 35: return None
        idx = list(range(12)); rng.shuffle(idx); Cidx = idx[:10]; Pidx = idx[10:]
        for p, q in f:
            if p == 3: comps.append(three_comp(q, kind)); continue
            if p == 7:
                t0 = rng.randrange(7); others = [x for x in range(7) if x != t0]
                a12 = [(t0 + 7 * rng.randrange(q // 7)) % q for _ in range(6)] + [(o + 7 * rng.randrange(q // 7)) % q for o in others]
            elif p == 5:
                cl = rng.sample(range(5), 5); a = cl[0]
                lift = lambda r: (r + 5 * rng.randrange(q // 5)) % q
                sing = lift(a)
                Tt = [cl[1]] * 3 + [cl[2], cl[3], cl[4]] if rng.random() < 0.5 else [a, a, cl[1], cl[2], cl[3], cl[4]]
                a12 = [lift(x) for x in Tt] + [sing] * 6
            else:
                a12 = pool_comp(p, q, 12)
            P = [a12[i] for i in Pidx]
            pat = 'same' if (p in (5, 7) and rng.random() < 0.8) else rng.choice(['same', 'swap', 'rand'])
            tail = P if pat == 'same' else (P[::-1] if pat == 'swap' else [rng.choice(a12), rng.choice(a12)])
            comps.append([a12[i] for i in Cidx] + P + tail)
        return [rlib.crt([c[t] for c in comps], mods) for t in range(14)]
    for p, q in f:
        if p == 3:
            c = three_comp(q, kind)
            if kind in ('pairs', 'pp'):          # make the pairs of equal 3-parts where the kind wants pairs
                for t in range(0, 10, 2):
                    if kind == 'pairs': c[t + 1] = c[t]
                c[11] = c[10]; c[13] = c[12]
        else:
            if kind == 'pairs':
                h = pool_comp(p, q, 7); c = [h[t // 2] for t in range(14)]
            elif kind == 'pp':
                h = pool_comp(p, q, 12); c = h[:10] + [h[10], h[10], h[11], h[11]]
            elif kind == 'cross':
                h = pool_comp(p, q, 12)
                a, b = h[10], h[11]
                pat = rng.choice(['same', 'swap', 'all', 'none', 'rand'])
                if pat == 'same': tail = [a, b, a, b]
                elif pat == 'swap': tail = [a, b, b, a]
                elif pat == 'all': tail = [a, a, a, a]
                elif pat == 'none': tail = [a, a, b, b]
                else: tail = [rng.choice(h) for _ in range(4)]
                c = h[:10] + tail
            else:
                c = pool_comp(p, q, 14)
        comps.append(c)
    return [rlib.crt([c[t] for c in comps], mods) for t in range(14)]

fails = []; nmult = 0; kinds = Counter(); t0 = time.time()
mx = Counter(); combos = Counter(); bymod = Counter(); notsplit = 0; rec = Counter(); n614 = 0; chain = [0, 0]; flip = [0, 0]
A14 = rlib.signs(14)
while time.time() - t0 < SECS:
    n = rng.choice(MODS); kind = rng.choice(KINDS)
    B = build(n, kind)
    if B is None: continue
    j0, cls = rlib.split3(B, n)
    if j0 is None or [len(c) for c in cls] != [10, 2, 2]: notsplit += 1; continue
    B = [B[i] for i in cls[0]] + [B[i] for i in cls[1]] + [B[i] for i in cls[2]]
    pc = rlib.pieces(B, n); F0 = pc['F0']; assert pc['j0'] == j0 and pc['cls'] == [list(range(10)), [10, 11], [12, 13]]
    nmult += 1; kinds[kind] += 1; bymod[n] += 1
    bad = []
    Np = pc['N'] & ~F0
    sc = A14[:, :10].sum(axis=1); sp = A14[:, 10:12].sum(axis=1); sq = A14[:, 12:].sum(axis=1)
    T = (sc == sp) & (sp == sq) & (np.abs(sc) == 2)
    if (pc['LOW'] & ~pc['N']).any(): bad.append('a')
    cN = 2 * int(Np.sum())
    if cN > 34: bad.append('b N\' %d' % cN)
    IIo = pc['II'] & ~F0
    if (IIo & (sc == sp) & ~T).any(): bad.append('c')
    S = IIo & ~T & ~Np
    cS = 2 * int(S.sum())
    if cS > 8: bad.append('d |S| %d' % cS)
    # how often the injectivity has work to do: two signings of II outside F0 and T with the same eta (they differ on P' only)
    SX = IIo & ~T
    if SX.any():
        rws = A14[SX]; kk = idx_of(rws[:, :12]); inN = Np[SX]; seen = {}
        for a_, b_ in zip(kk.tolist(), inN.tolist()): seen.setdefault(a_, []).append(b_)
        dup = [v for v in seen.values() if len(v) > 1]
        if dup:
            flip[0] += 1
            if any(not all(v) for v in dup): flip[1] += 1
            if any(not any(v) for v in dup): bad.append('d two signings with one eta, both outside N\'(B)')
    cNA = cNA2 = -1
    if cS or rng.random() < 0.25:
        rows = A14[S]
        k1 = idx_of(rows[:, :12]); k2 = idx_of(np.concatenate([rows[:, :10], rows[:, 12:]], axis=1))
        if len(set(k1.tolist())) < len(k1): bad.append('d eta not injective')
        if len(set(k2.tolist())) < len(k2): bad.append('d eta\' not injective')
        for nm, cols in (('A', list(range(12))), ('A\'', list(range(10)) + [12, 13])):
            pa = rlib.pieces([B[i] for i in cols], n); NA = pa['N'] & ~pa['F0']
            c = 2 * int(NA.sum())
            if nm == 'A': cNA = c
            else: cNA2 = c
            if c > 8: bad.append('d N\'(%s) %d' % (nm, c))
            # what the injectivity needs of the twelve elements: among the divisors prime to 3 at which a signing of
            # N'(A) is bad there is one that divides all the others
            for ix in np.nonzero(NA)[0]:
                D = [e for e, mm in pa['mk'].items() if e % 3 and mm[ix]]; chain[0] += 1
                if len(D) > 1: chain[1] += 1
                if not any(all(e % g == 0 for e in D) for g in D): bad.append('d no least divisor for a signing of N\'(%s): %s' % (nm, D))
            eta = rows[:, cols].copy(); eta[:, 10:] *= -1
            if not NA[idx_of(eta)].all(): bad.append('d eta not in N\'(%s)' % nm)
            if cS > c: bad.append('d |S| > N\'(%s)' % nm)
    cIIx = 2 * int((IIo & ~Np).sum()); cII = 2 * int(IIo.sum())
    if cIIx > 428: bad.append('e IIx %d' % cIIx)
    if cII > 436: bad.append('e II %d' % cII)
    IIIo = pc['III'] & ~F0
    if (IIIo & ((sp != 0) | (sq != 0))).any(): bad.append('f')
    cIII = 2 * int(IIIo.sum())
    if cIII > 160: bad.append('f III %d' % cIII)
    IIIx = IIIo & ~Np; cIIIx = 2 * int(IIIx.sum())
    if cIIIx > 152: bad.append('g IIIx %d' % cIIIx)
    c38 = -1
    if cIIIx or rng.random() < 0.3:
        pcC = rlib.pieces(B[:10], n); XC = (pcC['II'] | pcC['III']) & ~pcC['F0']; c38 = 2 * int(XC.sum())
        if c38 > 38: bad.append('g ten-element set %d > 38' % c38)
        if cIIIx and not XC[idx_of(A14[IIIx][:, :10])].all(): bad.append('g restriction not in II(C) u III(C)')
        if cIIIx > 4 * c38: bad.append('g IIIx > 4 x ten-element set')
    tot = 2 * int((pc['BAD'] & ~F0).sum())
    if tot > 614: bad.append('h total %d' % tot)
    if (pc['BAD'] & ~F0 & ~(IIo & T) & ~S & ~IIIx & ~Np).any(): bad.append('h cover')
    for k, v in (('N\'', cN), ('S', cS), ('IIx', cIIx), ('II', cII), ('III', cIII), ('IIIx', cIIIx), ('ten', c38), ('total', tot), ('N\'(A)', cNA), ('N\'(A\')', cNA2)):
        if v > mx[k]: mx[k] = v
    combos[(2 * int((IIo & T).sum()), cS, cIIIx, cN)] += 1
    if bad:
        fails.append((n, B, bad)); print('FAILURE Z_%d %s %s' % (n, B, bad), flush=True)
    if tot > 614: print('REFUTATION CANDIDATE: Z_%d %s has %d beyond sum 0' % (n, B, tot), flush=True)
    if tot == 614: n614 += 1
    if tot >= 612:
        # for the consequences that the text does not draw: the modulus, and where P, P' lie modulo 5^(i_1)
        i1 = None; i = 1
        while n % 5 ** i == 0:
            groups = {}
            for b in B: groups.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)
            if any(len(g) == 5 for g in groups.values()): i1 = i; break
            i += 1
        q = 5 ** i1 if i1 else 1; cl = Counter(b % q for b in B)
        inP = B[10] % q == B[11] % q and cl[B[10] % q] == 4; inP2 = B[12] % q == B[13] % q and cl[B[12] % q] == 4
        rec[(tot, 'n = %d, 945 | n: %s' % (n, n % 945 == 0), '7 | n: %s' % (n % 7 == 0), '27 | n: %s' % (n % 27 == 0), 'P in a class of four modulo 5^(i_1): %s' % inP,
             'P\' in one: %s' % inP2, 'P u P\' one class: %s' % (inP and inP2 and B[10] % q == B[12] % q), 'kind ' + kind)] += 1
for k, v in sorted(rec.items(), key=lambda kv: (-kv[0][0], kv[0][1:])): print('   total', k, ':', v)
print('seed %d moduli %s kinds %s: multisets with first split (10,2,2) analysed %d (built but of another split: %d), failures %d, seconds %d'
      % (SEED, MODS, KINDS, nmult, notsplit, len(fails), time.time() - t0))
print('   by kind:', dict(kinds)); print('   by modulus:', dict(sorted(bymod.items())))
print('   largest met:', dict(mx))
print('   multisets with two signings of II outside F0 and T that have one eta (differ on P\' only): %d; of these with such a pair of which exactly one lies in N\'(B): %d' % tuple(flip))
print('   signings of N\'(A), N\'(A\') (half of them, first sign +) examined for a least divisor: %d, of these bad at more than one divisor prime to 3: %d' % tuple(chain))
print('   multisets with S not empty: %d; with |S| = 8: %d; with IIIx = 152: %d; with N\' = 34: %d; with the four pieces adding up to 614: %d; with 614 bad signings beyond sum 0: %d'
      % (sum(v for k, v in combos.items() if k[1] > 0), sum(v for k, v in combos.items() if k[1] == 8), sum(v for k, v in combos.items() if k[2] == 152),
         sum(v for k, v in combos.items() if k[3] == 34), sum(v for k, v in combos.items() if sum(k) >= 614), n614))
top = sorted(combos.items(), key=lambda kv: -sum(kv[0]))[:8]
print('   the largest sums of the four pieces met (T-part, S, IIIx, N\'): multisets:', '; '.join('%s: %d' % kv for kv in top))
