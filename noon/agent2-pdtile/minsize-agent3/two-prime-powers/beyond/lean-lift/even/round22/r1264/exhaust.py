r"""R1264: Lemma A22 on COMPLETE families of pairs (X, Y) on a power of 3 (no other prime, so N'(X) is empty):
  z27pairs : X = every multiset of six pairs of equal elements on Z_27, Y = every multiset of three pairs on Z_27;
  z27y     : X as before, Y = every multiset of six elements on Z_27;
  z9all    : X = every multiset of twelve elements on Z_9, Y = every multiset of six elements on Z_9;
each up to translation (the number of pairs (eta, kappa) depends on X and on Y through their sets of bad signings by
divisor, which do not change under a translation of X or of Y).  For every pair (X, Y) the number of the pairs (eta, kappa)
of the proof's set (bad at one common d with 3 | d, total sum not 0; here 'both bad at e' means both of sum 0, which the
total sum excludes) is formed from the histograms of the signings of X and of Y by (set of divisors at which bad, sum),
and ASSERTED to be at most the number of its case of Lemma A22 (t_pairs22.bound: (C1), (C2a), (C2b) with the sub-cases),
and at most 3072 (N'(X) is empty on these moduli).  The facts on the classes are asserted as in t_pairs22.check.
usage: exhaust.py MODE [K PART]   (the X with index = PART modulo K)"""
import sys, time, itertools
import numpy as np
import t_pairs22 as tp
_orig = tp.facts; _memo = {}
def facts_memo(C, n, bs=None):
    if bs is not None: return _orig(C, n, bs)
    k = (tuple(C), n)
    if k not in _memo:
        if len(_memo) > 30000: _memo.clear()
        _memo[k] = _orig(C, n)
    return _memo[k]
tp.facts = facts_memo
def classes_up_to_translation(n, k):
    """the multisets of k elements of Z_n up to translation: sorted tuples, one for each class"""
    out = []
    for rest in itertools.combinations_with_replacement(range(n), k - 1):
        M = (0,) + rest
        best = M
        for m in set(M):
            if m == 0: continue
            T = tuple(sorted((x - m) % n for x in M))
            if T < best: best = T; break
        if best == M: out.append(M)
    return out
def hist(bs, sums, smax, n):
    """histogram of the signings by (bitmask of the divisors d > 1 at which bad, sum): array [2^(number of d), smax + 1]"""
    ds = [d for d in sorted(bs) if d % 3 == 0]
    q = np.zeros(len(sums), dtype=np.int64)
    for i, d in enumerate(ds): q |= (bs[d].astype(np.int64) << i)
    H = np.zeros((1 << len(ds), smax + 1), dtype=np.int64)
    np.add.at(H, (q, (sums + smax) // 2), 1)
    return H
mode = sys.argv[1]; K = int(sys.argv[2]) if len(sys.argv) > 2 else 1; PART = int(sys.argv[3]) if len(sys.argv) > 3 else 0
t0 = time.time()
if mode == 'z27pairs':
    n = 27; XS = [tuple(x for x in M for _ in (0, 1)) for M in classes_up_to_translation(27, 6)]; YS = [tuple(x for x in M for _ in (0, 1)) for M in classes_up_to_translation(27, 3)]
elif mode == 'z27y':
    n = 27; XS = [tuple(x for x in M for _ in (0, 1)) for M in classes_up_to_translation(27, 6)]; YS = classes_up_to_translation(27, 6)
elif mode == 'z9all':
    n = 9; XS = classes_up_to_translation(9, 12); YS = classes_up_to_translation(9, 6)
elif mode == 'z3all':
    n = 3; XS = classes_up_to_translation(3, 12); YS = classes_up_to_translation(3, 6)      # added after the reports: one level of 3 (Remark E2 (1))
else: raise SystemExit('mode?')
nd = len([d for d in tp.lib20.divisors(n) if d % 3 == 0]); NP = 1 << nd
print('%s: Z_%d, %d classes X, %d classes Y (up to translation); part %d of %d; lists made in %.0f s' % (mode, n, len(XS), len(YS), PART, K, time.time() - t0), flush=True)
sY = tp.SG[6].sum(axis=1); sX = tp.SG[12].sum(axis=1)
# the classes Y: facts, signature, histogram (aligned to the sums of X: index (s + 12) / 2, and flipped: at the index of -s)
sigs = {}; sig_of = []; HY = np.zeros((len(YS), NP, 13), dtype=np.int64); TY = np.zeros((len(YS), NP), dtype=np.int64); fy_rep = []
for iy, Y in enumerate(YS):
    by = tp.bad_all(list(Y), n); fy = _orig(list(Y), n, by)
    assert fy['O'] <= 2 and len(fy['vO']) <= 1 and fy['Zge'] <= tp.ZGE[fy['sp']] and (fy['O'] == 0 or fy['Zge'] <= 8), Y
    h = hist(by, sY, 6, n)                       # [NP, 7], sums -6..6
    TY[iy] = h.sum(axis=1)
    for t in range(7): HY[iy, :, 6 - (t - 3)] = h[:, t]          # sum s = 2(t - 3) of kappa goes to the index of -s among the sums of X: (-s + 12)/2 = 6 - (t - 3)
    sg = (fy['O'] > 0, tuple(sorted(fy['vO'])), fy['j'], fy['Zge'], fy['sp'])
    if sg not in sigs: sigs[sg] = len(sigs); fy_rep.append(fy)
    sig_of.append(sigs[sg])
sig_of = np.array(sig_of); SEL = [np.nonzero(sig_of == sid)[0] for sid in range(len(sigs))]
print('classes Y done: %d signatures; %.0f s' % (len(sigs), time.time() - t0), flush=True)
G = np.array([[1 if (p & q) else 0 for q in range(NP)] for p in range(NP)], dtype=np.int64)
stats = {}; nx = 0; npairs = 0; top = 0; ndirect = 0
for ix, X in enumerate(XS):
    if ix % K != PART: continue
    X = list(X); bx = tp.bad_all(X, n); fx = _orig(X, n, bx)
    t2, t3 = tp.T12[fx['sp']]
    assert fx['O'] <= 154 and fx['IIout'] <= t2 and fx['IIIout'] <= t3 and fx['Np'] == 0, (X, fx['sp'], fx['IIout'], fx['IIIout'], fx['Np'])
    assert fx['j'] == 99 or fx['II'] <= 924
    RX = G @ hist(bx, sX, 12, n)                 # [p, s]: the signings of X bad at some divisor of the set p, by sum
    C = TY @ RX.sum(axis=1) - np.einsum('yps,ps->y', HY, RX)
    if nx % 400 == 0:                            # the count by histograms against the direct count of t_pairs22.pairs, for three classes Y
        for iy in (nx % len(YS), (7 * nx + 3) % len(YS), len(YS) - 1):
            c_direct, _ = tp.pairs(bx, tp.bad_all(list(YS[iy]), n), sX, sY)
            assert c_direct == int(C[iy]), (X, YS[iy], c_direct, int(C[iy]))
            ndirect += 1
    nums = []
    for sid, fy in enumerate(fy_rep):
        case, num = tp.bound(X, n, fx, fy); nums.append((case, num))
    for sid, (case, num) in enumerate(nums):
        sel = C[SEL[sid]]
        if len(sel) == 0: continue
        cm = int(sel.max())
        assert cm <= num <= 3072, (X, case, cm, num)
        assert (n != 3 or cm <= 2600) and (n != 9 or cm <= 3032), (X, case, cm)      # added after the reports: Remark E2 (1), (2)
        if cm > stats.get(case, (-1,))[0]: stats[case] = (cm, num, X)
        top = max(top, cm)
    nx += 1; npairs += len(YS)
    if nx % 5000 == 0: print('   %d classes X, %d pairs (X, Y), largest number of pairs so far %d; %.0f s' % (nx, npairs, top, time.time() - t0), flush=True)
print('%s part %d of %d: classes X checked %d, pairs (X, Y) checked (all assertions held) %d, the largest number of pairs (eta, kappa) %d; %d of these counts made again directly (t_pairs22.pairs): equal; %.0f s' % (mode, PART, K, nx, npairs, top, ndirect, time.time() - t0))
for k in sorted(stats): print('  case %-48s largest number of pairs met %4d (its number there %4d) X = %s' % (k, stats[k][0], stats[k][1], stats[k][2]))
