# Referee h24b: the case (a) of Statement 6 (no pure signing at any level of 5; bound 14572 = 13006 + 1202 + 330 + 26 + 8):
# a built multiset in which the pieces of the crude sum occur together.
# T = fifteen elements, Q = four, S = five.  At 7: (15,4,1^5) (T, Q, the five of S).  At 5: Q in the classes 1, 2, 3, 4, the others in 0
# (so (20,1,1,1,1): no pure signing).  At q = 11, 13, 17, 19: one full group with a class of 14, 12, 8, 6 = Q and 10, 8, 4, 2 elements of T,
# every other element a single element.
import sys, time
import mycount as mc
import mylib2 as ml

def crt(res, mods):
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n

T = list(range(15)); Q = list(range(15, 19)); S = list(range(19, 24))
r5 = [0] * 24
for j, e in enumerate(Q):
    r5[e] = j + 1
r7 = [0] * 24
for e in Q:
    r7[e] = 1
for j, e in enumerate(S):
    r7[e] = j + 2
def level(q, nT, top):
    # class of Q and the first nT elements of T in the residue 0; the others single; the element `top` gets the residue q - 1
    r = [None] * 24
    for e in Q + T[:nT]:
        r[e] = 0
    rest = [e for e in range(24) if r[e] is None]
    assert len(rest) == q - 1 and top in rest
    r[top] = q - 1
    k = 1
    for e in rest:
        if e != top:
            r[e] = k
            k += 1
    return r
r11 = level(11, 10, T[10])
r13 = level(13, 8, T[8])
r17 = level(17, 4, T[4])
r19 = level(19, 2, T[2])
for mods, comps, expect in (((5, 7), [r5, r7], 12870), ((5, 7, 11), [r5, r7, r11], 12870 + 924), ((5, 7, 11, 13), [r5, r7, r11, r13], 12870 + 924 + 252),
                            ((5, 7, 11, 13, 17), [r5, r7, r11, r13, r17], 12870 + 924 + 252 + 20),
                            ((5, 7, 11, 13, 17, 19), [r5, r7, r11, r13, r17, r19], 12870 + 924 + 252 + 20 + 6)):
    n = 1
    for m in mods:
        n *= m
    B = [crt(t, mods) for t in zip(*comps)]
    t0 = time.time()
    o = ml.analyse(B, n)
    print("Z_%d | case %s | |A| = %d | |N'| = %d | my expectation by hand %d | bound of Statement 6 (a) 14572 | %.0f s | B = %s" % (
        n, o["case"], o["A"], o["N"], expect, time.time() - t0, sorted(B)), flush=True)
print("done: no assertion failed")
