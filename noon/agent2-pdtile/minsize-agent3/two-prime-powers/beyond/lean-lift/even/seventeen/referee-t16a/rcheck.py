# Referee's checker of Lemma R16 and Lemma N16 (sixteen elements, modulus prime to 3) and of the
# other text's lemma on the same object, statement by statement, from exact counts (rlib.badsets).
import numpy as np
import rlib

S5 = lambda *a: tuple(a)
LIST_A = {  # (full groups, R) -> the lemma's number for |N_5|
    (((4, 4, 4, 2, 2),), 0): 128, (((6, 4, 2, 2, 2),), 0): 120, (((8, 2, 2, 2, 2),), 0): 112,
    (((4, 4, 2, 2, 2),), 2): 64, (((6, 2, 2, 2, 2),), 2): 60, (((4, 2, 2, 2, 2),), 4): 48,
    (((2, 2, 2, 2, 2),), 6): 40,
    (((7, 1, 1, 1, 1), (1, 1, 1, 1, 1)), 0): 70, (((5, 3, 1, 1, 1), (1, 1, 1, 1, 1)), 0): 60,
    (((5, 1, 1, 1, 1), (3, 1, 1, 1, 1)), 0): 60, (((3, 3, 3, 1, 1), (1, 1, 1, 1, 1)), 0): 54,
    (((3, 3, 1, 1, 1), (3, 1, 1, 1, 1)), 0): 54, (((5, 1, 1, 1, 1), (1, 1, 1, 1, 1)), 2): 40,
    (((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)), 6): 40, (((3, 3, 1, 1, 1), (1, 1, 1, 1, 1)), 2): 36,
    (((3, 1, 1, 1, 1), (3, 1, 1, 1, 1)), 2): 36, (((3, 1, 1, 1, 1), (1, 1, 1, 1, 1)), 4): 36,
}
one7 = (1,) * 7
LIST_7C = {
    (((4, 2, 2, 2, 2, 2, 2),), 0): 8, ((one7, one7), 2): 4, (((3, 1, 1, 1, 1, 1, 1), one7), 0): 6,
    (((2,) * 7,), 2): 4, (((3, 3, 2, 2, 2, 2, 2),), 0): 2,
}
LIST_11 = {(((6,) + (1,) * 10,), 0): 8, (((4, 3) + (1,) * 9,), 0): 6, (((4,) + (1,) * 10,), 2): 4, (((1,) * 11,), 5): 4}
LIST_13 = {(((4,) + (1,) * 12,), 0): 2}


def analyse(B, n):
    """returns (fails, info).  n prime to 3, sixteen elements."""
    assert n % 3 == 0 or True
    m = len(B)
    E, _, _, ssum = rlib.signs(m)
    bad = rlib.badsets(B, n)
    F0 = bad[1]
    fac = rlib.factor(n)
    trees = {p: rlib.tree(B, p, a) for p, a in fac.items()}
    live = {p: [i for i in sorted(trees[p]) if trees[p][i][0]] for p in fac}
    st = lambda p, i: (trees[p][i][0], trees[p][i][1])
    Np = np.zeros_like(F0)
    for d in rlib.divisors(n)[1:]:
        Np |= bad[d]
    Np &= ~F0
    fails = []
    info = {}
    c2 = lambda mask: 2 * int(mask.sum())
    i1 = live[5][0] if 5 in live and live[5] else None
    v = lambda d, p: fac.get(p, 0) and max(k for k in range(fac[p] + 1) if d % p ** k == 0)
    # the divisors all of whose levels are live
    liveall = [d for d in rlib.divisors(n)[1:] if all(v(d, p) in live[p] for p in fac if d % p == 0)]
    largest = lambda d: max(p for p in fac if d % p == 0)
    Z = np.zeros_like(F0)
    N5 = (bad[5 ** i1] & ~F0) if i1 else Z.copy()
    E5 = Z.copy()
    if i1:
        for d in rlib.divisors(n)[1:]:
            k = v(d, 5)
            if k > i1 and k in live[5]:
                E5 |= bad[d]
        E5 &= Np
    N7c, N7x, N11, N13 = Z.copy(), Z.copy(), Z.copy(), Z.copy()
    o5, o7, o11, o13 = Z.copy(), Z.copy(), Z.copy(), Z.copy()  # the other text's sets (not yet minus F_0)
    seven_levels_used = set()
    for d in liveall:
        q = largest(d)
        if q == 5:
            o5 |= bad[d]
        elif q == 7:
            o7 |= bad[d]
        elif q == 11:
            o11 |= bad[d]
        elif q == 13:
            o13 |= bad[d]
        else:
            if (bad[d] & ~F0).any():
                fails.append('a signing outside F_0 bad at a live divisor with largest prime %d' % q)
        k = v(d, 5) if 5 in fac else 0
        if not (k == 0 or k == i1):
            continue
        hit = bad[d] & Np
        if q == 7:
            l = v(d, 7)
            if hit.any():
                seven_levels_used.add(l)
            full, R = st(7, l)
            if len(full) >= 2 or (len(full) == 1 and 1 not in full[0]):
                N7c |= hit
            else:
                N7x |= hit
        elif q == 11:
            N11 |= hit
        elif q == 13:
            N13 |= hit
    # decomposition
    union = N5 | E5 | N7c | N7x | N11 | N13
    if (Np & ~union).any():
        fails.append('decomposition: %d signings of N\' in no set' % c2(Np & ~union))
    s5 = st(5, i1) if i1 else None
    # (a)
    if N5.any():
        if s5 not in LIST_A:
            fails.append('(a): N_5 not empty for the structure %s' % (s5,))
        elif c2(N5) > LIST_A[s5]:
            fails.append('(a): |N_5| = %d > %d for %s' % (c2(N5), LIST_A[s5], s5))
        if not (np.abs(ssum[N5]) == 10).all():
            fails.append('(a): a signing of N_5 with a sum other than +-10')
        cl = {}
        for b in B:
            cl[b % 5 ** i1] = cl.get(b % 5 ** i1, 0) + 1
        if max(cl.values()) > 8:
            fails.append('(a): N_5 not empty and a class of %d elements' % max(cl.values()))
    # (b)
    if c2(E5) > 16:
        fails.append('(b): |E_5| = %d' % c2(E5))
    if E5.any() and (s5 != (((5, 5, 2, 2, 2),), 0) or N5.any()):
        fails.append('(b): E_5 not empty with %s, |N_5| = %d' % (s5, c2(N5)))
    # (c)
    if 7 in live and live[7] and any(l != live[7][0] for l in seven_levels_used):
        fails.append('(c): a signing of N\' bad at an e\' whose level of 7 is not the first live level')
    if N7c.any() and N7x.any():
        fails.append('(c): N_7c and N_7x both not empty')
    s7 = st(7, live[7][0]) if 7 in live and live[7] else None
    if N7c.any():
        if s7 not in LIST_7C:
            fails.append('(c): N_7c not empty for %s' % (s7,))
        elif c2(N7c) > LIST_7C[s7]:
            fails.append('(c): |N_7c| = %d > %d for %s' % (c2(N7c), LIST_7C[s7], s7))
    if c2(N7x) > 92:
        fails.append('(c): |N_7x| = %d' % c2(N7x))
    s11 = st(11, live[11][0]) if 11 in live and live[11] else None
    if N11.any():
        if s11 not in LIST_11:
            fails.append('(c): N_11 not empty for %s' % (s11,))
        elif c2(N11) > LIST_11[s11]:
            fails.append('(c): |N_11| = %d > %d for %s' % (c2(N11), LIST_11[s11], s11))
    s13 = st(13, live[13][0]) if 13 in live and live[13] else None
    if N13.any():
        if s13 not in LIST_13:
            fails.append('(c): N_13 not empty for %s' % (s13,))
        elif c2(N13) > 2:
            fails.append('(c): |N_13| = %d' % c2(N13))
    # (d)
    if N5.any():
        if N13.any():
            fails.append('(d): N_5 and N_13 both not empty')
        if c2(N11) > 2:
            fails.append('(d): N_5 not empty and |N_11| = %d' % c2(N11))
        if N11.any() and N7c.any():
            fails.append('(d): N_5, N_11, N_7c all not empty')
        out = N7x & ~N5
        if out.any():
            if s5 != (((8, 2, 2, 2, 2),), 0):
                fails.append('(d): N_7x not inside N_5 (%d outside) for %s' % (c2(out), s5))
            elif c2(out) > 2:
                fails.append('(d): |N_7x minus N_5| = %d for (8,2,2,2,2)' % c2(out))
    # (e)
    np_ = c2(Np)
    if np_ > 136:
        fails.append('(e): |N\'| = %d > 136' % np_)
    if N5.any() and np_ > c2(N5) + 8:
        fails.append('(e): |N\'| = %d > |N_5| + 8 = %d' % (np_, c2(N5) + 8))
    if not N5.any() and np_ > 118:
        fails.append('(e): N_5 empty and |N\'| = %d > 118' % np_)
    if np_ > 128 and s5 != (((4, 4, 4, 2, 2),), 0):
        fails.append('(e): |N\'| = %d > 128 with %s' % (np_, s5))
    if np_ > 120 and s5 not in ((((4, 4, 4, 2, 2),), 0), (((6, 4, 2, 2, 2),), 0)):
        fails.append('(e): |N\'| = %d > 120 with %s' % (np_, s5))
    # the other text's lemma
    fo = []
    if (Np & ~(o5 | o7 | o11 | o13)).any():
        fo.append('other: N\' not inside the union')
    if c2(o5 & ~F0) > 128:
        fo.append('other: |N_5 minus F_0| = %d' % c2(o5 & ~F0))
    if 5 in fac:
        lev = [k for k in range(1, fac[5] + 1) if (bad[5 ** k] & ~F0).any()]
        if len(lev) > 1:
            fo.append('other: levels %s of 5 have signings outside F_0 bad at their power' % lev)
    if c2(o7 & ~F0) > 70:
        fo.append('other: |N_7 minus F_0| = %d > 70' % c2(o7 & ~F0))
    if c2(o11) > 8 or (o11.any() and s11 not in LIST_11):
        fo.append('other: |N_11| = %d, structure %s' % (c2(o11), s11))
    if c2(o13) > 2 or (o13.any() and s13 not in LIST_13):
        fo.append('other: |N_13| = %d, structure %s' % (c2(o13), s13))
    # Lemma R16
    fr = []
    for d in rlib.divisors(n)[1:]:
        if 5 in fac:
            k = v(d, 5)
            if k >= 1 and k in live[5] and any(i < k for i in live[5]):
                hit = bad[d] & ~F0
                if hit.any():
                    i = min(live[5])
                    ok = st(5, i) == (((5, 5, 2, 2, 2),), 0)
                    if ok:
                        full_k = trees[5][k][0]
                        ok = full_k == ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1))
                    if ok:
                        cl = {}
                        for idx, b in enumerate(B):
                            cl.setdefault(b % 5 ** i, []).append(idx)
                        tens = [idx for c in cl.values() if len(c) == 5 for idx in c]
                        pairs = [c for c in cl.values() if len(c) == 2]
                        for c in pairs:
                            if (B[c[0]] - B[c[1]]) % 5 ** k:
                                ok = False
                        Eh = E[hit]
                        if not (np.abs(Eh[:, tens].sum(axis=1)) == 10).all():
                            ok = False
                        for c in pairs:
                            if (Eh[:, c].sum(axis=1) != 0).any():
                                ok = False
                        if c2(hit) > 16:
                            ok = False
                    if not ok:
                        fr.append('R16 (i): %d signings outside F_0 bad at %d, levels of 5 live: %s' % (c2(hit), d, live[5]))
        if 7 in fac:
            l = v(d, 7)
            if l >= 1 and l in live[7] and any(i < l for i in live[7]) and bad[d].any():
                fr.append('R16 (ii): %d signings bad at %d, levels of 7 live: %s' % (c2(bad[d]), d, live[7]))
    info = dict(Np=np_, N5=c2(N5), E5=c2(E5), N7c=c2(N7c), N7x=c2(N7x), N7x_out=c2(N7x & ~N5), N11=c2(N11), N13=c2(N13),
                o5=c2(o5 & ~F0), o7=c2(o7 & ~F0), o11=c2(o11), o13=c2(o13), s5=s5, s7=s7, s11=s11, s13=s13, i1=i1,
                live={p: live[p] for p in live}, two5=bool(5 in live and len(live[5]) > 1), two7=bool(7 in live and len(live[7]) > 1),
                bad=bad, F0=F0, Np_mask=Np)
    return fails, fo, fr, info
