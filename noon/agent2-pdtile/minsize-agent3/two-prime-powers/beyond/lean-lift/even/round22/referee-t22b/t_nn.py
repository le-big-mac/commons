# Second look, Remark NN (statement 18) ON TWENTY-TWO ELEMENTS FROM THE DEFINITION.  For B = C + K with first split
# (17,5) or (15,7): III°(B) = the signings of III(B) \ F_0 whose two parts are bad at no common e > 1 prime to 3 (formed
# from the exact bad sets of the two classes, as a set of signings of B); Bad, F_0, N(B) from the definition (all 4194304
# signings, every divisor).  Asserted: Bad \ F_0 lies in N'(B) u III°(B); III° lies in III \ F_0; every common d of the
# parts of a signing of III° with v_3(d) > j_0 has v_3(d) >= min(j_C, j_K); |III°| <= the number of its case in the
# proof of Remark NN <= 92064 or 87680; bad outside F_0 <= |N'| + |III°| <= 100270 or 95886.
# usage: t_nn.py SEED SECONDS
import sys, random, time
import numpy as np
from refcount import *
from rowlib import *
SEED = int(sys.argv[1]); SECONDS = float(sys.argv[2]); random.seed(SEED); T0 = time.time()

def nn_case(cc, ck):
    jC, jK = lev(cc.j), lev(ck.j); r = cc.r; main = cc.sizes == (r - 2, 1, 1)
    if ck.r == 5:
        if ck.sizes == (3, 1, 1):
            if jK < jC: return 6 * 4448
            if jK == jC: return 3 * 12870 + 6 * 136 if main else 6 * 15344
            return 2 * 17394 + 6 * 9308
        if ck.sizes == (3, 2): return 2 * 17394 + 4 * 9308 if jK >= jC else 4 * 17394
        return 2 * 17394
    ii, iii = S7II[ck.sizes], S7III[ck.sizes]
    if jK < jC: return ii * 1202 + iii * 4654
    if jK > jC: return 8 * 4654 + (ii + iii) * 2520
    if main and ck.sizes == (5, 1, 1): return 10 * 3432 + 20 * 34
    if main and ck.sizes == (3, 3, 1): return 9 * 3432 + 18 * 34
    return ii * 4384 + iii * 2520

def check(C, K, n, name=""):
    B = C + K; c = len(C)
    j0, sizes, parts = split(B, n)
    assert sizes == (len(C), len(K)) and sorted(parts[0]) == list(range(c))
    cc, ck = Cls(C, n), Cls(K, n)
    jm = min(lev(cc.j), lev(ck.j))
    g_hi = np.zeros((1 << len(K), 1 << c), dtype=bool); g_low = g_hi.copy(); g_e = g_hi.copy(); g_any = g_hi.copy()
    for d in divisors(n):
        v = v3(d)
        if v > j0:
            o = ck.sets[d][:, None] & cc.sets[d][None, :]
            g_any |= o
            if v >= jm: g_hi |= o
            else: g_low |= o
        elif v == 0 and d > 1:
            g_e |= ck.sets[d][:, None] & cc.sets[d][None, :]
    notF0 = (ck.sums[:, None] + cc.sums[None, :]) != 0
    IIIo = (g_any & ~g_e & notF0).ravel()          # index = i_C + (i_K << c): the order of the signings of B = C + K
    lowbad = bool((g_low & ~g_e & notF0).any())    # a signing of III° with a common d below both split levels: must not occur
    p = pieces(B, n)
    F0, N, III, bad = p["F0"], p["N"], p["III"], p["bad"]
    nIIIo = int(IIIo.sum()); Np = int((N & ~F0).sum()); bad_out = int((bad & ~F0).sum())
    cap = nn_case(cc, ck); top = 92064 if len(K) == 5 else 87680; row = 100270 if len(K) == 5 else 95886
    ok = (not (bad & ~F0 & ~N & ~IIIo).any() and not (IIIo & ~(III & ~F0)).any() and not lowbad and nIIIo <= cap <= top
          and bad_out <= Np + nIIIo <= row and Np <= 8206)
    return ok, dict(IIIo=nIIIo, III_out=int((III & ~F0).sum()), III_notN=int((III & ~F0 & ~N).sum()), Np=Np, bad_out=bad_out, cap=cap, sizes=(cc.sizes, cc.j, ck.sizes, ck.j))

named = [("referee (17,5)", 945, [1, 190, 136, 1, 271, 406, 631, 541, 379, 316, 568, 676, 757, 1, 811, 1, 1], [378, 567, 756, 630, 504]),
         ("referee (15,7)", 945, [136, 1, 271, 406, 190, 379, 631, 568, 541, 757, 676, 1, 316, 1, 811], [189, 891, 837, 405, 540, 738, 180]),
         ("author L175", 315, [45, 63, 72, 81, 84, 90, 126, 135, 153, 162, 207, 225, 234, 252, 294, 306, 306], [52, 157, 262, 262, 262]),
         ("author L157", 315, [0, 9, 39, 90, 117, 126, 171, 198, 216, 225, 249, 270, 288, 297, 306], [52, 157, 262, 262, 262, 262, 262])]
nf = 0
for name, n, C, K in named:
    ok, r = check(C, K, n); nf += not ok
    print("%s on Z_%d: |III \\ F_0| = %d; |III°| = %d (the number of its case without \"N with N\": %d); III \\ F_0 outside N(B): %d; N' = %d; bad outside F_0 = %d; %s" % (
        name, n, r["III_out"], r["IIIo"], r["cap"], r["III_notN"], r["Np"], r["bad_out"], "holds" if ok else "FAILURE"), flush=True)
# random built multisets (the generator of t_def.py, with structure at 5 and 7 so that "N with N" occurs)
def crt(n, r3, rm):
    a = v3(n); m = n // 3 ** a
    return next(x for x in range(r3 % 3 ** a, n, 3 ** a) if x % m == rm % m)
def tree3(r, a, force):
    out = [0] * r
    def rec(idx, level, forced):
        if level > a or len(idx) == 1: return
        if forced is not None: L, sizes = forced
        else:
            if random.random() < 0.35: return rec(idx, level + 1, None)
            L = level; k = random.choice((2, 3, 3)) if len(idx) >= 3 else 2
            cuts = sorted(random.sample(range(1, len(idx)), k - 1)); sizes = [y - x for x, y in zip([0] + cuts, cuts + [len(idx)])]
        if L > a: return
        random.shuffle(idx); digs = random.sample(range(3), len(sizes)); pos = 0
        for sz, dg in zip(sizes, digs):
            part = idx[pos:pos + sz]; pos += sz
            for t in part: out[t] += dg * 3 ** (L - 1)
            rec(part, L + 1, None)
    rec(list(range(r)), 2, force)
    return out
def residues(r, m):
    k = random.random()
    if k < 0.3: return [0] * r
    if k < 0.7:
        # one large class and single elements at 5 and at 7 (the structures that give signings in N)
        out = []
        for t in range(r):
            r5 = t if t < 5 and random.random() < 0.8 else 0
            r7 = (t - 4) if 5 <= t < 11 and random.random() < 0.8 else (random.choice((0, 0, 1)) if random.random() < 0.2 else 0)
            out.append(next(y for y in range(m) if y % 5 == r5 % 5 and y % 7 == r7 % 7) if m % 35 == 0 else (r5 if m % 5 == 0 else r7) % m)
        random.shuffle(out); return out
    pal = random.sample(range(m), min(m, 3)); return [random.choice(pal) for _ in range(r)]
MAINK = {5: [(3, 1, 1), (3, 1, 1), (3, 2), (2, 2, 1), (4, 1)], 7: [(5, 1, 1), (5, 1, 1), (3, 3, 1), (5, 2), (4, 3), (3, 2, 2)]}
cnt = 0; pos = 0; posNN = 0; mx = {5: (-1,), 7: (-1,)}
while time.time() - T0 < SECONDS:
    BIG = random.choice((17, 15)); SMALL = 22 - BIG
    n = random.choice((945, 945, 315, 405, 567, 135, 189)); a = v3(n); m = n // 3 ** a
    lc, lk = random.choice((2, 3, 3)), random.choice((2, 3, 3))
    if max(lc, lk) > a: continue
    sC = [BIG - 2, 1, 1] if random.random() < 0.6 else None
    C = [crt(n, x, y) for x, y in zip(tree3(BIG, a, (lc, sC) if sC else None), residues(BIG, m))]
    fk = random.choice(MAINK[SMALL])
    K = [crt(n, 1 + x, y) for x, y in zip(tree3(SMALL, a, (lk, list(fk))), residues(SMALL, m))]
    if split(C + K, n)[1] != (BIG, SMALL): continue
    ok, r = check(C, K, n); cnt += 1; nf += not ok
    if not ok: print("FAILURE", n, C, K, r)
    pos += r["IIIo"] > 0; posNN += r["III_out"] > r["IIIo"]
    if r["IIIo"] > mx[SMALL][0]: mx[SMALL] = (r["IIIo"], r["cap"], n)
print("seed", SEED, ":", cnt, "random built multisets of twenty-two elements counted from the definition in", round(time.time() - T0), "seconds;", pos, "with III° not empty;", posNN, "with signings of III \\ F_0 outside III° (pairs \"N with N\"); failures in all:", nf)
print("largest |III°| met (count, the number of its case, modulus): (17,5):", mx[5], "; (15,7):", mx[7])
