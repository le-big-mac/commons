# Second look.  Multisets of twenty-two elements with first split (17,5) or (15,7), FROM THE DEFINITION (all 4194304
# signings, every divisor), against T22's Remark NN (statement 18), Remark L157' (statement 19) and the case lists of
# Lemmas L175, L157.  Asserted for every multiset:
#  (Q)   III(B) = the pairs of bad signings of the two classes with a common d, v_3(d) > j_0
#  (NN1) a signing of III \ F_0 whose parts are bad at a common e > 1 prime to 3 lies in N'(B); Bad \ F_0 in N' u III°
#  (NN2) the parts of a signing of III° have no common d with j_0 < v_3(d) < min(j_C, j_K)
#  (NN3) |III°| <= the number of its case without "N with N" <= 92064 / 87680
#  (L)   |III \ F_0| <= the number of its case of Lemma L175 / of Lemma L157 with Remark L157'
#  (row) bad outside F_0 <= 100270 / 95886;  |N'| <= 8206;  II in N(B)
# usage: t_nn.py SECONDS SEED STEPS
import sys, time, random, numpy as np, refcnt as R, refgen as G
secs, seed, steps = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); rnd = random.Random(seed)
SEVEN = {(7,): (0, 0), (6, 1): (0, 0), (5, 2): (4, 16), (4, 3): (0, 12), (5, 1, 1): (20, 0), (4, 2, 1): (0, 0), (3, 3, 1): (18, 0), (3, 2, 2): (2, 8)}   # Lemma S7: (|II|, |III|)
def cases175(SC, SK):
    """(number of the case of L175, number without 'N with N', name)"""
    jC, jK, sC, sK = SC.j, SK.j, SC.sp, SK.sp
    if sK == (3, 1, 1):
        if jK < jC: return 8 * 4448, 6 * 4448, '(3,1,1) first'
        if jK == jC: return (2 * 4448 + 3 * 12870 + 6 * 136, 3 * 12870 + 6 * 136, '(3,1,1) equal, C (15,1,1)') if sC == (15, 1, 1) else (2 * 4448 + 6 * 15344, 6 * 15344, '(3,1,1) equal')
        return 2 * 17394 + 6 * 9308, 2 * 17394 + 6 * 9308, '(3,1,1) later'
    if sK == (3, 2):
        if jK >= jC: return 2 * 17394 + 4 * 9308, 2 * 17394 + 4 * 9308, '(3,2) not first'
        return 2 * 4448 + 4 * 17394, 4 * 17394, '(3,2) first'
    return 2 * 17394, 2 * 17394, 'another 3-split of the five'
def cases157(SC, SK):
    jC, jK, sC, sK = SC.j, SK.j, SC.sp, SK.sp; ii, iii = SEVEN[sK]
    if jK < jC:
        rest = {(5, 2): 8, (4, 3): 8, (3, 2, 2): 10}.get(sK, 28 - iii)          # Remark L157'
        return iii * 4654 + rest * 1202, ii * 1202 + iii * 4654, '%s first' % (sK,)
    if jK > jC: return 8 * 4654 + (ii + iii) * 2520, 8 * 4654 + (ii + iii) * 2520, '%s later' % (sK,)
    if sC == (13, 1, 1):
        eq = {(5, 1, 1): 10 * 3432 + 20 * 34, (3, 3, 1): 9 * 3432 + 18 * 34}.get(sK, ii * 3466)
        return 8 * 1202 + eq, eq, '%s equal, C (13,1,1)' % (sK,)
    return 8 * 1202 + ii * 4384 + iii * 2520, ii * 4384 + iii * 2520, '%s equal' % (sK,)
ROW = {(17, 5): (cases175, 92064, 100270, 100960), (15, 7): (cases157, 87680, 95886, 97296)}
nc = 0; t0 = time.time(); best = {}; bycase = {}
def analyse(n, B):
    global nc
    M = G.getmod(n); j0, sp0 = R.split3(B, M.k3)
    if sp0 not in ROW: return None
    casef, capnn, caprow, caplem = ROW[sp0]
    cl = R.classes3(B, j0); C, K = cl[0], cl[1]; a = len(C); BB = C + K
    mB = R.masks(M, BB); sg = R.sums(22); nc += 1
    SC, SK = R.Stat(M, C), R.Stat(M, K)
    assert SC.j > j0 and SK.j > j0
    common = (SK.mk[:, None] & SC.mk[None, :]).reshape(-1)
    bgt = M.bits(lambda v: v > j0); beq = M.bits(lambda v: v == j0); bN = M.bits(lambda v: v == 0); bN1 = bN & ~1
    low = M.bits(lambda v: j0 < v < min(SC.j, SK.j))
    out = (mB != 0) & (sg != 0); NB = (mB & bN) != 0; Np = NB & (sg != 0)
    III = (mB & bgt) != 0
    assert np.array_equal(III, (common & bgt) != 0), ('(Q)', n, BB)
    assert not np.any(((mB & beq) != 0) & ~NB), ('II in N', n, BB)
    IIIo = III & (sg != 0); nnp = (common & bN1) != 0
    assert not np.any(IIIo & nnp & ~NB), ('NN1', n, BB)
    I0 = IIIo & ~nnp
    assert not np.any(out & ~(Np | I0)), ('NN1 cover', n, BB)
    assert not np.any(I0 & ((common & low) != 0)), ('NN2', n, BB)
    clem, cnn, name = casef(SC, SK); name = '%s %s' % (sp0, name)
    r = dict(sp=sp0, out=int(out.sum()), Np=int(Np.sum()), III=int(IIIo.sum()), I0=int(I0.sum()), inN=int((IIIo & NB).sum()), case=name, clem=clem, cnn=cnn, levels=(j0, SC.j, SC.sp, SK.j, SK.sp))
    assert r['I0'] <= cnn <= capnn, ('NN3', n, BB, r)
    assert r['III'] <= clem <= caplem, ('L175/L157 with L157 prime', n, BB, r)
    assert r['out'] <= caprow and r['Np'] <= 8206, ('ROW', n, BB, r)
    assert r['out'] + 705432 <= 836930
    for key in ('out', 'III', 'I0'):
        if r[key] > best.get((sp0, key), (-1,))[0]: best[(sp0, key)] = (r[key], n, BB, r)
    if r['III'] > bycase.get(name, (-1,))[0]: bycase[name] = (r['III'], r['I0'], clem, cnn, n, BB)
    return r
STARTS = [(945, [1, 190, 136, 1, 271, 406, 631, 541, 379, 316, 568, 676, 757, 1, 811, 1, 1] + [378, 567, 756, 630, 504]),
          (945, [136, 1, 271, 406, 190, 379, 631, 568, 541, 757, 676, 1, 316, 1, 811] + [189, 891, 837, 405, 540, 738, 180])]
def lift3(n, B, m):      # the same multiset on Z_(3n), with residues multiplied by m at 3 (m = 1: the next digit of 3 is 0)
    return 3 * n, [((x * m) % (3 * n)) for x in B]
C17 = [1, 190, 136, 1, 271, 406, 631, 541, 379, 316, 568, 676, 757, 1, 811, 1, 1]; K5 = [378, 567, 756, 630, 504]; C15 = [136, 1, 271, 406, 190, 379, 631, 568, 541, 757, 676, 1, 316, 1, 811]; K7 = [189, 891, 837, 405, 540, 738, 180]
for Cc, Kk in ((C17, K5), (C15, K7)):      # unequal levels on Z_2835: the small class one level later, or the large class one level later
    STARTS.append((2835, Cc + [(3 * k) % 2835 for k in Kk])); STARTS.append((2835, [(3 * (c - 1) + 1) % 2835 for c in Cc] + Kk))
for n, B in list(STARTS)[:2]:
    STARTS.append((3 * n, [x for x in B]))            # same integers on Z_2835: one more level of 3, unused
for n, B in STARTS:
    r = analyse(n, sorted(B)); print("start Z_%d: %s" % (n, r), flush=True)
si = 0
while time.time() - t0 < secs:
    n, B = STARTS[si % len(STARTS)]; si += 1; B = sorted(B)
    u = rnd.random()
    if u < 0.3:                                   # the large class of the start, a random small class (a multiple of 3)
        j0 = 1; cl = R.classes3(B, j0); B = sorted(cl[0] + [(3 * x) % n for x in G.gen_class(rnd, len(cl[1]), n // 3, pairs=False)])
    elif u < 0.5:                                 # both classes random
        a, c = rnd.choice([(17, 5), (15, 7)]); B = sorted([(3 * x + 1) % n for x in G.gen_class(rnd, a, n // 3, pairs=False)] + [(3 * x) % n for x in G.gen_class(rnd, c, n // 3, pairs=False)])
    if analyse(n, B) is None: continue
    r = analyse(n, B); target = 'out' if si % 2 else 'I0'; cur = r[target]; sp = r['sp']
    for _ in range(steps):
        if time.time() - t0 > secs: break
        B2 = G.move(rnd, B, n); r2 = analyse(n, B2)
        if r2 is not None and r2['sp'] == sp and r2[target] >= cur: B, cur = B2, r2[target]
print("%d multisets of twenty-two elements with first split (17,5) or (15,7), counted from the definition in %.0f seconds; no assertion failed" % (nc, time.time() - t0))
for k in sorted(best): print("  %s largest %s: %d at Z_%d %s  %s" % (k[0], k[1], best[k][0], best[k][1], best[k][2], best[k][3]))
print("  by case: largest |III \\ F_0| (of them in III°) / number of the case (number without N with N):")
for name in sorted(bycase, key=lambda k: -bycase[k][0]):
    v, i0, clem, cnn, n, BB = bycase[name]; print("     %-44s %6d (%6d) / %6d (%6d)   Z_%d %s" % (name, v, i0, clem, cnn, n, BB))
