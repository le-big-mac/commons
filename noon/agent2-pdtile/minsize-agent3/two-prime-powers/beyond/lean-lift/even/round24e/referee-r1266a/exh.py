# Referee's exhaustive run on a modulus 3^K (K = 3 or 4): on such a modulus "bad at 3^v" depends on the tree of classes
# only, so ALL multisets are covered by the tree shapes.
#  (i) every clause of Lemma L12 on every tree shape of twelve elements (the function check of chk_l12.py);
#  (ii) the exact largest |TT| (the set of Lemma F12 / Lemma III1266) over ALL triples of tree shapes (X of twelve, Y, Z of six),
#       by the 3-split of X: each multiset enters through its profile (for each set of levels v >= 1 at which a signing is
#       bad: how many signings, and how many of them of sum 0); on 3^K every e is 1, so
#       |TT| = sum over the triples of sets of levels with a common level of (t_X t_Y t_Z - z_X z_Y z_Z).
#       The best triple of each 3-split is counted again from the definition.
# usage: exh.py K
import sys, collections, itertools
import numpy as np
src = open('chk_l12.py').read().rstrip()
assert src.endswith('main()')
exec(compile(src[:-len('main()')], 'chk_l12.py', 'exec'))
_orig_An = An
_last = {}
def An(A, n, K=None):
    key = (tuple(A), n)
    if _last.get('key') == key:
        return _last['val']
    val = _orig_An(A, n, K)
    if len(A) == 12:
        _last['key'] = key; _last['val'] = val
    return val

K = int(sys.argv[1]); n = 3 ** K; P = 1 << K

def profile(a):
    code = np.zeros(1 << a.m, dtype=np.int64)
    for v in range(1, K + 1):
        code |= a.lev[v].astype(np.int64) << (v - 1)
    t = np.bincount(code, minlength=P)
    z = np.bincount(code[a.sums == 0], minlength=P)
    return t, z

def brute(X, Y, Z):
    aX, aY, aZ = _orig_An(X, n), _orig_An(Y, n), _orig_An(Z, n)
    acc = np.zeros((1 << 12, 64, 64), dtype=bool)
    for v in range(1, K + 1):
        acc |= aX.lev[v][:, None, None] & aY.lev[v][None, :, None] & aZ.lev[v][None, None, :]
    acc &= ~((aX.sums == 0)[:, None, None] & (aY.sums == 0)[None, :, None] & (aZ.sums == 0)[None, None, :])
    return int(acc.sum())

sh6 = shapes(6, K)
prof6 = {}
for s in sh6:
    t, z = profile(_orig_An(list(s), n))
    prof6.setdefault((tuple(int(x) for x in t), tuple(int(x) for x in z)), list(s))
keys6 = sorted(prof6)
TY = np.array([k[0] for k in keys6], dtype=np.int64); ZY = np.array([k[1] for k in keys6], dtype=np.int64)
ok = np.zeros((P, P, P), dtype=np.int64)
for x in range(P):
    for y in range(P):
        for z in range(P):
            if x & y & z:
                ok[x, y, z] = 1
A = np.einsum('xyz,ay,bz->xab', ok, TY, TY)
A0 = np.einsum('xyz,ay,bz->xab', ok, ZY, ZY)
sh12 = shapes(12, K)
profX = {}
for s in sh12:
    X = list(s)
    a = An(X, n)
    t, z = profile(a)
    key = (a.split, tuple(int(x) for x in t), tuple(int(x) for x in z))
    if key not in profX:
        profX[key] = X
    check(X, n)
print("modulus 3^%d = %d: tree shapes of twelve elements: %d (profiles: %d); of six elements: %d (profiles: %d)" % (K, n, len(sh12), len(profX), len(sh6), len(keys6)))
print("(i) Lemma L12 on every tree shape of twelve: clause failures: %d" % len(fails))
for f in fails[:10]:
    print("   FAIL", f)
best = {}
for (split, t, z), X in profX.items():
    TT = np.tensordot(np.array(t, dtype=np.int64), A, axes=(0, 0)) - np.tensordot(np.array(z, dtype=np.int64), A0, axes=(0, 0))
    m = int(TT.max())
    if m > best.get(split, (-1,))[0]:
        i, j = np.unravel_index(int(TT.argmax()), TT.shape)
        best[split] = (m, X, prof6[keys6[i]], prof6[keys6[j]])
print("(ii) the largest |TT| over ALL triples of tree shapes, by the 3-split of X (and the same triple counted from the definition):")
bad = 0
for s in [(12,)] + list(TAB.keys()):
    if s in best:
        m, X, Y, Z = best[s]
        b = brute(X, Y, Z)
        flag = ""
        if b != m: flag += "  RECOUNT DIFFERS"; bad += 1
        if m > 64096 or (s != (4, 4, 4) and m > 63776): flag += "  ABOVE THE LEMMA"; bad += 1
        print("   %-10s %6d (recount %6d)%s   X=%s Y=%s Z=%s" % (s, m, b, flag, X, Y, Z))
print("   failures (a recount that differs, or a value above Lemma III1266): %d" % bad)
print("   multisets of twelve by 3-split: %s" % dict(seen))
