# cb_e23.py SEED SECONDS [FAMILIES] -- Lemma E23 and Lemma C23 (b) of O23 for EVERY b:
# B of twenty-three elements, heavy at 5, on a modulus prime to 3; D = B less b for all 23 b, counted exactly.
import sys, os, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from cb_lib import *

SEED = int(sys.argv[1]); SECONDS = float(sys.argv[2])
FAMS = sys.argv[3].split(',') if len(sys.argv) > 3 else None
rng = random.Random(SEED)
big = defaultdict(int)
bigwho = {}
kinds = defaultdict(int)


def note(key, val, who=None):
    if val > big[key]:
        big[key] = val
        bigwho[key] = who


def heavy5(B, n):
    """(i5, T5 indices, S5 indices) if B is one full group (19,1^4) at a level of 5, else None."""
    k5 = factorint(n).get(5, 0)
    for i in range(1, k5 + 1):
        gs = level_groups(B, 5, i)
        if len(gs) == 1 and sorted(len(c) for c in gs[0]) == [1, 1, 1, 1, 19]:
            T = [c for c in gs[0] if len(c) == 19][0]
            S = [c[0] for c in gs[0] if len(c) == 1]
            return i, T, S
        if len(gs) > 1 or len(gs[0]) > 1:
            return None
    return None


def first_live7(B, n):
    k7 = factorint(n).get(7, 0)
    for a in range(1, k7 + 1):
        if is_live(B, 7, a):
            return a
    return None


def test_B(B, n, fam):
    f = factorint(n)
    assert n % 3 and len(B) == 23
    B = [b % n for b in B]
    h5 = heavy5(B, n)
    assert h5 is not None, ("generator: not heavy at 5", B, n)
    i5, T5, S5 = h5
    divs = divisors(n)
    l = first_live7(B, n)
    c153 = False
    T7 = None
    if l is not None:
        gs = level_groups(B, 7, l)
        if len(gs) == 1 and sorted(len(c) for c in gs[0]) == [1, 1, 1, 1, 1, 3, 15]:
            c153 = True
            T7 = [c for c in gs[0] if len(c) == 15][0]
    kinds['multisets B'] += 1
    kinds['fam ' + fam] += 1
    kinds['modulus %d' % n] += 1
    if c153:
        kinds['B with (15,3,1^5) at the first live level of 7'] += 1
    st7 = tuple(sizes_of(level_groups(B, 7, l))) if l else None
    for bi in range(23):
        D = B[:bi] + B[bi + 1:]
        orig = list(range(bi)) + list(range(bi + 1, 23))      # index in D -> index in B
        pos = {o: j for j, o in enumerate(orig)}
        C = Count(D, n)
        F0 = C.bad(1)
        live = {p: [a for a in range(1, k + 1) if is_live(D, p, a)] for p, k in f.items()}
        Nq = {}
        N = C.zeros.copy()
        for d in divs:
            if d == 1:
                continue
            N |= C.bad(d)
            fd = factorint(d)
            if all(a in live[p] for p, a in fd.items()):
                q = max(fd)
                Nq[q] = Nq.get(q, C.zeros) | C.bad(d)
        Np = N & ~F0
        kinds['sets D'] += 1
        if any(a > i5 for a in live.get(5, [])):
            kinds['sets D with a live level of 5 above i_5'] += 1
        if i5 in live.get(5, []):
            kinds['sets D with level i_5 live (b in T_5)'] += 1
        if len(live.get(7, [])) >= 2:
            kinds['sets D with two or more live levels of 7'] += 1
        # (a)
        assert not Nq.get(5, C.zeros).any(), ("E23 (a): N_5(D) not empty", B, n, bi)
        U = C.zeros.copy()
        for q in (7, 11, 13, 17, 19):
            U |= Nq.get(q, C.zeros)
        assert not (Np & ~U).any(), ("E23 (a): N' outside the N_q", B, n, bi)
        # (b)
        N7 = Nq.get(7, C.zeros)
        k7 = f.get(7, 0)
        Pure7 = C.zeros.copy()
        for a in range(1, k7 + 1):
            Pure7 |= C.bad(7 ** a)
        if bi in S5:
            K = C.zeros
            kinds['sets D with b in S_5'] += 1
        else:
            b0 = S5[0]
            same = ~C.zeros
            for s in S5[1:]:
                same = same & C.form(((pos[b0], 1), (pos[s], -1)))
            items = tuple((pos[o], 1) for o in T5 if o != bi) + ((pos[b0], -1),)
            assert len(items) == 19
            anyk = C.zeros.copy()
            for a in range(1, k7 + 1):
                anyk |= C.bad_items(items, 7 ** a)
            K = same & anyk
        assert not (N7 & ~(Pure7 | K)).any(), ("E23 (b): N_7(D) not inside Pure7 with K", B, n, bi)
        nK = cnt(K)
        assert nK <= 3466, ("E23 (b): |K|", nK, B, n, bi)
        note('|K(D)|', nK, (n, B, bi))
        # (c)
        assert len(live.get(7, [])) <= 3
        for a in live.get(7, []):
            v = cnt(C.bad(7 ** a) & ~F0)
            assert v <= 512, ("E23 (c): 512", v, B, n, bi)
            note('one pure level of 7 of D outside sum 0', v, (n, B, bi))
        n7o = cnt(N7 & ~F0)
        assert n7o <= 5002, ("E23 (c): 5002", n7o, B, n, bi)
        note('|N_7(D) outside sum 0|', n7o, (n, B, bi, st7))
        note('|N_7(D)|', cnt(N7), (n, B, bi, st7))
        if N7.any():
            kinds['sets D with N_7(D) not empty'] += 1
            if (N7 & ~Pure7).any():
                kinds['sets D with a signing of N_7(D) outside Pure7 (in K)'] += 1
            if (N7 & Pure7 & ~F0).any():
                kinds['sets D with a signing of N_7(D) in Pure7 outside sum 0'] += 1
        # (d)
        for q, bd in ((11, 330), (13, 92), (17, 8), (19, 2)):
            if q in f:
                v = cnt(Nq.get(q, C.zeros) & ~F0) if q == 11 else cnt(Nq.get(q, C.zeros))
                assert v <= bd, ("E23 (d)", q, v, B, n, bi)
                note('N_%d(D)' % q, v, (n, B, bi))
        npr = cnt(Np)
        assert npr <= 5434, ("E23: 5434", npr, B, n, bi)
        note("|N'(D)|", npr, (n, B, bi, st7))
        # C23 (b)
        if c153:
            v = cnt(N7)
            assert v <= 2772, ("C23 (b): 2772", v, B, n, bi)
            cond = (bi in T7) and (bi in T5) and all(s in T7 for s in S5)
            if not cond:
                assert v == 0, ("C23 (b): N_7(D) not empty outside the condition", B, n, bi)
            else:
                kinds['(15,3,1^5): sets D under the condition b in T_7 and T_5, S_5 in T_7'] += 1
                if v:
                    kinds['(15,3,1^5): of them with N_7(D) not empty'] += 1
            assert npr <= 3204, ("C23 (b): 3204", npr, B, n, bi)
            note("(15,3,1^5): |N_7(D)|", v, (n, B, bi))
            note("(15,3,1^5): |N'(D)|", npr, (n, B, bi))


# ---------------- generators ----------------
def parts_exact(total, k, mn):
    def rec(t, k, mx):
        if k == 0:
            if t == 0:
                yield ()
            return
        for x in range(min(mx, t - mn * (k - 1)), mn - 1, -1):
            if x * k < t:
                break
            for r in rec(t - x, k - 1, x):
                yield (x,) + r
    return list(rec(total, k, total))


def rand_shape(nel, p):
    st = rng.random()
    if nel >= 2 * p and st < 0.3:
        return list(rng.choice(parts_exact(nel, p, 2)))
    if nel >= p and st < 0.6:
        s = [1] * p
        kk = rng.choice([1, 1, 2, 3])
        for _ in range(nel - p):
            s[rng.randrange(kk)] += 1
        return s
    if nel >= p and st < 0.7:
        return list(rng.choice(parts_exact(nel, p, 1)))
    if st < 0.85 or nel < 4:
        return [nel]
    k = rng.randrange(2, min(p - 1, nel // 2) + 1)
    return list(rng.choice(parts_exact(nel, k, 2)))


def split_more(res, idxs, p, lev, k):
    """digits above level lev for the set idxs (all in one class modulo p^lev)."""
    if lev >= k:
        return
    shape = rand_shape(len(idxs), p)
    ix = list(idxs)
    rng.shuffle(ix)
    digs = rng.sample(range(p), len(shape))
    pos = 0
    for dg, sz in zip(digs, shape):
        sub = ix[pos:pos + sz]
        pos += sz
        for j in sub:
            res[j] += dg * p ** lev
        split_more(res, sub, p, lev + 1, k)


NS7_23 = parts_exact(23, 7, 2)
SINGLE7 = [(15, 3, 1, 1, 1, 1, 1), (15, 3, 1, 1, 1, 1, 1), (15, 3, 1, 1, 1, 1, 1), (13, 5, 1, 1, 1, 1, 1), (17, 1, 1, 1, 1, 1, 1),
           (11, 7, 1, 1, 1, 1, 1), (9, 9, 1, 1, 1, 1, 1), (16, 2, 1, 1, 1, 1, 1), (14, 4, 1, 1, 1, 1, 1), (14, 3, 2, 1, 1, 1, 1),
           (13, 3, 3, 1, 1, 1, 1), (11, 5, 3, 1, 1, 1, 1), (12, 5, 2, 1, 1, 1, 1), (12, 6, 1, 1, 1, 1, 1), (10, 8, 1, 1, 1, 1, 1),
           (13, 4, 2, 1, 1, 1, 1), (9, 7, 3, 1, 1, 1, 1), (7, 7, 5, 1, 1, 1, 1), (11, 3, 3, 3, 1, 1, 1), (9, 5, 5, 1, 1, 1, 1)]


def gen(fam):
    idx = list(range(23))
    n = {'c153': rng.choice([35, 35, 385, 175, 245]), 'single7': rng.choice([35, 385, 175, 245, 5005]),
         'ns7': rng.choice([35, 175, 245]), 'lev7': rng.choice([245, 1225]), 'free': rng.choice([35, 175, 245, 385, 875])}[fam]
    f = factorint(n)
    k5, k7 = f[5], f[7]
    # 5: heavy at level i5
    i5 = rng.randrange(1, k5 + 1)
    r5 = {j: 0 for j in idx}
    base = sum(rng.randrange(5) * 5 ** t for t in range(i5 - 1))
    perm = idx[:]
    rng.shuffle(perm)
    S5 = perm[:4]
    T5 = perm[4:]
    digs = rng.sample(range(5), 5)
    for j in T5:
        r5[j] = base + digs[0] * 5 ** (i5 - 1)
    for t, j in enumerate(S5):
        r5[j] = base + digs[1 + t] * 5 ** (i5 - 1)
    split_more(r5, T5, 5, i5, k5)
    for j in S5:
        for t in range(i5, k5):
            r5[j] += rng.randrange(5) * 5 ** t
    # 7
    r7 = {j: 0 for j in idx}
    if fam in ('c153', 'single7'):
        sh = (15, 3, 1, 1, 1, 1, 1) if fam == 'c153' else rng.choice(SINGLE7)
    elif fam == 'ns7':
        sh = rng.choice(NS7_23)
    elif fam == 'lev7':
        sh = rng.choice(NS7_23 + [(23,)] * 40 + [(21, 2), (19, 4), (17, 6), (15, 8), (14, 9)] * 4)
    else:
        sh = rand_shape(23, 7)
    lev1 = 1
    if fam in ('c153', 'single7') and k7 == 2 and rng.random() < 0.5:
        lev1 = 2                                    # the structure at the second level, all in one class modulo 7
    order = idx[:]
    rng.shuffle(order)
    mode = rng.random()
    if mode < 0.6:                                   # S_5 inside the largest class of 7
        rest = [j for j in order if j not in S5]
        order = S5 + rest
    elif mode < 0.75:                                # three of S_5 in the largest class
        rest = [j for j in order if j not in S5[:3]]
        order = S5[:3] + rest
    digs = rng.sample(range(7), len(sh))
    pos = 0
    basev = rng.randrange(7) if lev1 == 2 else 0
    for dg, sz in zip(digs, sh):
        sub = order[pos:pos + sz]
        pos += sz
        for j in sub:
            r7[j] = basev + dg * 7 ** (lev1 - 1)
        split_more(r7, sub, 7, lev1, k7)
    d = {5 ** k5: r5, 7 ** k7: r7}
    for p, k in f.items():
        if p > 7:
            if p == 11:
                sh = rng.choice([[13] + [1] * 10, [12, 2] + [1] * 9, [3] + [2] * 10, None])
            elif p == 13:
                sh = rng.choice([[11] + [1] * 12, None])
            else:
                sh = None
            if sh is None:
                sh = rand_shape(23, p)
            ix = idx[:]
            rng.shuffle(ix)
            if rng.random() < 0.5:                  # T_5 less some elements first, so that the big class of p is in T_5
                ix = [j for j in ix if j in T5] + [j for j in ix if j in S5]
            rp = {}
            dg = rng.sample(range(p), len(sh))
            pos = 0
            for dgv, sz in zip(dg, sh):
                for j in ix[pos:pos + sz]:
                    rp[j] = dgv
                pos += sz
            d[p ** k] = rp
    B = [crt_build(n, {pk: d[pk][j] for pk in d}) for j in idx]
    return n, B


def run_named():
    """the brief's multiset and Proposition X's, reduced modulo 5005 = 5*7*11*13 (prime to 3), every b."""
    brief = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155,
             108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
    propx = [6933990, 16166150, 16418535, 19702155, 21609000, 34575015, 42687480, 48939345, 51765714, 60920860, 61056996, 67301325,
             72645573, 72722925, 76271580, 88174800, 93525432, 95708250, 97899360, 108263265, 109108545, 109783800, 109793970]
    for name, B in (('brief', brief), ('propx', propx)):
        for n in (5005, 85085, 1616615):
            big.pop("|N'(D)|", None)
            big.pop("|N_7(D) outside sum 0|", None)
            test_B([b % n for b in B], n, 'named ' + name)
            print("named multiset", name, "reduced modulo", n, ": every b done; largest |N'(D)| over the 23 b:", big["|N'(D)|"],
                  "; largest |N_7(D) outside sum 0|:", big["|N_7(D) outside sum 0|"], "; seconds", round(time.time() - t0), flush=True)


ALL = ['c153', 'single7', 'ns7', 'lev7', 'free']
fams = FAMS or ALL
t0 = time.time()
if fams == ['named']:
    run_named()
else:
    while time.time() - t0 < SECONDS:
        fam = rng.choice(fams)
        n, B = gen(fam)
        if heavy5(B, n) is None:
            kinds['generator: not heavy at 5, skipped'] += 1
            continue
        test_B(B, n, fam)
print("seed", SEED, "seconds", round(time.time() - t0), "families", fams)
print("numbers by kind:", dict(sorted(kinds.items())))
print("largest values met:")
for k in sorted(big):
    print("  ", k, ":", big[k], " at ", bigwho.get(k))
print("ASSERTED for every b of every multiset B (twenty-three elements, heavy at 5): N_5(D) empty; N'(D) inside the union of "
      "N_q(D), q in 7..19; N_7(D) inside Pure7(D) with K(D) (K by its definition, empty if b in S_5); |K(D)| <= 3466; at most "
      "three live levels of 7 for D, each pure level <= 512 outside sum 0; |N_7(D) outside sum 0| <= 5002; N_11(D) outside sum 0 "
      "<= 330, N_13 <= 92, N_17 <= 8, N_19 <= 2; |N'(D)| <= 5434; and when B is one full group (15,3,1^5) at its first live "
      "level of 7: |N_7(D)| <= 2772, N_7(D) empty unless b in T_7 and T_5 and S_5 inside T_7, |N'(D)| <= 3204")
