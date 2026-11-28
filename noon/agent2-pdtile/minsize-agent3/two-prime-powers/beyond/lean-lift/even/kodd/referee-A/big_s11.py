# Referee A: built decorations of shape (S11), too large for a list of signings in rtest.py: the terms of Proposition S,
# by grouped states (wlib).  D on Z_L, D° = D mod L', D* = D_0 u {b_1} mod L''.
import sys, math
from fractions import Fraction as Fr
from wlib import *
def crt(x3, m3, y, m):
    for t in range(m3):
        z = y + m * t
        if z % m3 == x3 % m3: return z
def run(name, L, D, full=True):
    r = len(D); a3 = vp(L, 3); L1 = L // 3**a3
    b1 = [b for b in D if b % 3 == 1]; b2 = [b for b in D if b % 3 == 2]; assert len(b1) == 1 and len(b2) == 1
    b1 = b1[0]; b2 = b2[0]; L2 = math.gcd(L1, (b1 - b2) % L)
    Do = [b % L1 for b in D]; Ds = [b % L2 for b in D if b != b2]
    assert len(Ds) == r - 1
    print(f"--- {name}: L = {L}, r = {r}, L' = {L1}, L'' = {L2}, b_1 = {b1}, b_2 = {b2}")
    print("    D =", sorted(D))
    ao = analyse(L1, Do); as_ = analyse(L2, Ds)
    Koo = Fr(ao["other"], 2**r); Kss = Fr(as_["same"], 2**(r - 1))
    print(f"    K_other(D°) = {Koo} = {float(Koo):.8f};  K_same(D*) = {Kss} = {float(Kss):.8f};  sum K_other(D°) + K_same(D*)/2 = {float(Koo + Kss/2):.8f}")
    if full:
        a = analyse(L, D); Ko = Fr(a["other"], 2**r)
        print(f"    K_other(D) = {Ko} = {float(Ko):.8f}   (Lemma T: <= the sum: {Ko <= Koo + Kss/2}; equal: {Ko == Koo + Kss/2}; below 0.661843: {Ko < Fr('0.661843')})")
        for d in divisors(L):
            if d % 9 == 0 and a["exists"][d]: print("    FAILURE: a value at d =", d)
    ok = True; total = Fr(1, 2)
    for p in primes_of(L1):
        Op = Fr(ao["pp_other"][p], 2**r)
        Bs = [(p**i, Fr(as_["new_same"][p**i], 2**(r - 1))) for i in range(1, vp(L2, p) + 1)]
        As = [(p**i, Fr(ao["new_other"][p**i], 2**r)) for i in range(1, vp(L1, p) + 1)]
        part = Op + sum(b for _, b in Bs) / 2; total += part
        ll = live_levels(L1, Do, p)
        print(f"    prime {p}: live levels of B° {ll}, of B* {live_levels(L2, Ds, p)}; O_p = {Op} = {float(Op):.3e}; A = {[(e, str(x)) for e, x in As]}; B = {[(e, str(x)) for e, x in Bs]}")
        print(f"             O_p + (1/2) sum B = {float(part):.6e}   against f_p = {float(f(p)):.6e}, f_p + h_p = {float(f(p)+h(p)):.6e}   holds: {part <= f(p)+h(p)}; above f_p: {part > f(p)}")
        ok &= part <= f(p) + h(p)
        for (e, x), (e2, y) in zip(As, Bs):
            if x * y != 0: print("    FAILURE (alpha) at", e); ok = False
        for e, y in Bs:
            if y > 0:
                k = cells(L2, Ds, e); j = ll.index(vp(e, p)) + 1
                bd = Fr(1, 2**(k - 1)) * Fr(1, 4**(p - 2))
                print(f"             B at {e}: rank {j}, k = {k} cells; Lemma E° bound {bd}: holds {y <= bd}"); ok &= y <= bd
    for e in divisors(L1):
        pr = primes_of(e)
        if len(pr) < 2: continue
        A = Fr(ao["new_other"][e], 2**r); B = Fr(as_["new_same"][e], 2**(r - 1)) if L2 % e == 0 else Fr(0)
        t = A + B / 2; total += t
        if t > 0:
            k = cells(L1, Do, e); w = Fr(1, 2**(k - 1)) * math.prod(f(p) for p in pr)
            if len(pr) == 2: w = Fr(1, 2**(max(k, 2) - 1)) * f(pr[0]) * f(pr[1])
            print(f"    composite e = {e}: A = {A}, B = {B}, A + B/2 = {t}, bound {w} (k = {k}, pattern {pattern(L1, Do, e)}): holds {t <= w}, equal {t == w}; A*B = 0: {A*B == 0}")
            ok &= t <= w and A * B == 0
    print(f"    accounting with the true terms: 1/2 + parts = {float(total):.8f} >= K_other(D°) + K_same(D*)/2: {total >= Koo + Kss/2};  all pieces hold: {ok}", flush=True)
which = sys.argv[1]
if which == "rank2":
    # (1) A_5 > 0 for D° and a value of D* at 25 (rank 2 of the prime 5): L = 75.
    #  class 1 mod 5: b_1, b_2, x at the residue 1 mod 25; classes 2, 3, 4 mod 5: the five residues each; zero cell: 5, 10, 15, 20.
    L = 75; D = [crt(1, 3, 1, 25), crt(2, 3, 1, 25), crt(0, 3, 1, 25)]
    for c in (2, 3, 4): D += [crt(0, 3, c + 5 * t, 25) for t in range(5)]
    D += [crt(0, 3, 5 * t, 25) for t in range(1, 5)]
    run("rank 2 of 5 for D*, with a value of D° at 5 (22 elements)", L, D)
    # (1b) the same with b_1, b_2 == 0 mod 25 (so Lemma X allows both to have values at 5 and at 25): all four classes full
    D = [crt(1, 3, 0, 25), crt(2, 3, 0, 25)]
    for c in (1, 2, 3, 4): D += [crt(0, 3, c + 5 * t, 25) for t in range(5)]
    run("b_1 = b_2 = 0 mod 25, the twenty residues prime to 5 (22 elements)", L, D)
    # (1c) b_1, b_2 == 0 mod 25, singles of 5 at both levels: 1..4 and 5,10,15,20
    D = [crt(1, 3, 0, 25), crt(2, 3, 0, 25)] + [crt(0, 3, t, 25) for t in range(1, 5)] + [crt(0, 3, 5 * t, 25) for t in range(1, 5)]
    run("b_1 = b_2 = 0 mod 25, singles at both levels of 5", L, D)
    # (1d) pairs at level 1 of 5 for D* (same parity for D*) and b_2 completing: b_1 == b_2 == 1 mod 25
    D = [crt(1, 3, 1, 25), crt(2, 3, 1, 25)] + [crt(0, 3, 1, 25)] + [crt(0, 3, c, 25) for c in (2, 3, 4) for _ in range(2)]
    run("class 1 mod 5 holds b_1, b_2, x; classes 2, 3, 4 hold pairs", L, D)
    # (1e) D* = chain of pairs of 5 (K_same(D*) large), D° = that with one more element
    D = [crt(1, 3, 1, 25), crt(2, 3, 1, 25)] + [crt(0, 3, c, 25) for c in (2, 3, 4) for _ in range(2)] + [crt(0, 3, 1, 25)] * 1 + [crt(0, 3, 5 * c, 25) for c in (1, 2, 3, 4) for _ in range(2)]
    run("pairs at both levels of 5 for D*; b_1, b_2 in the class 1", L, D)
if which == "family":
    # Proposition B's family and neighbours on Z_1155 (22 elements) and with 5, 7 only, 5,7,11 without 3-part changes
    L = 105; D = [35, 70] + [21 * t for t in range(1, 5)] + [15 * t for t in range(1, 7)]
    run("the twelve elements on Z_105", L, D)
    L = 1155; D = [385, 770] + [231 * t for t in range(1, 5)] + [165 * t for t in range(1, 7)] + [105 * t for t in range(1, 11)]
    run("the 22 elements on Z_1155 (Proposition B, second row)", L, D, full=False)
    # singles of 5 and 7 with b_1 == b_2 not 0: shifted
    L = 105; D = [crt(1, 3, 1, 35), crt(2, 3, 1, 35)] + [21 * t for t in range(1, 5)] + [15 * t for t in range(1, 7)]
    run("singles of 5 and 7, b_1 = b_2 = 1 mod 35", L, D)
    L = 525; D = [175, 350] + [105 * t for t in range(1, 5)] + [21 * t for t in range(1, 5)] + [75 * t for t in range(1, 7)]
    run("singles of 5 at two levels (105 t and 21 t) and of 7 on Z_525", L, D)
    L = 525; D = [175, 350] + [21 * t for t in range(1, 5)] + [75 * t for t in range(1, 7)]
    run("singles of 5 at level 2 only and of 7 on Z_525", L, D)
