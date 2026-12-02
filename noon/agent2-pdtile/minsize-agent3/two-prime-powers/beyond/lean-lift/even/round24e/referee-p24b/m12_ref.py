# Referee: classes of twelve of each of the nineteen 3-splits; Z_>= from the definition against Lemma M12 (b);
# Lemma M12 (a); and the facts that Lemma P1210 takes for a class of twelve.  ASSERTED: (a), (b), |O| <= T12's number,
# |N'| <= 8, |III| <= m.  RECORDED (not asserted): the largest |Z_>=| by 3-split, and where it differs from the
# referee's sharper guesses.
import sys, time
import numpy as np
from reflib import Cls, rand_class, split_of, O12, M12

seed = int(sys.argv[1]); budget = float(sys.argv[2])
mods = [(3, 1)] * 4 + [(4, 1)] * 4 + [(5, 1)] + [(2, 5)] * 3 + [(3, 5)] * 4 + [(4, 5)] + [(2, 7)] * 3 + [(3, 7)] * 2 + [(2, 35)] * 3 + [(3, 35)] + [(2, 25)]
rng = np.random.default_rng(seed)
splits = [s for s in O12 if len(s) > 1]
best = {s: (-1, None) for s in O12}
bestII = {s: (-1, None) for s in O12}
count = {s: 0 for s in O12}
nonzero_single = []
guess = {(10, 2): (504, 504), (8, 4): (420, 420), (6, 6): (400, 402), (8, 2, 2): (280, 280), (6, 4, 2): (240, 240),
         (4, 4, 4): (216, 216), (7, 3, 2): (0, 40), (10, 1, 1): (0, 0), (8, 3, 1): (0, 0), (6, 5, 1): (0, 0),
         (7, 5): (0, 66), (6, 3, 3): (0, 42), (5, 5, 2): (0, 44), (5, 4, 3): (0, 36), (9, 3): (0, 96),
         (12,): (0, 0), (11, 1): (0, 0), (9, 2, 1): (0, 0), (7, 4, 1): (0, 0)}
outside_guess = {}
t0 = time.time(); total = 0

def check(A, n):
    global total
    c = Cls(A, n)
    total += 1
    s = c.split
    count[s] += 1
    # (a): a bad signing outside N is bad only at d with v_3(d) >= j
    out = c.bad & ~c.N
    assert not ((c.mask[out] & c.bit_lt) != 0).any(), ("M12 (a)", n, A)
    z = c.n_(c.Zge)
    assert z <= M12[s], ("M12 (b)", n, A, s, z)
    assert c.n_(c.O) <= O12[s], ("T12 Theorem A", n, A, s, c.n_(c.O))
    assert c.n_(c.Np) <= 8, ("N12", n, A)
    assert c.n_(c.III) <= c.m, ("(P3)", n, A)
    ii = c.n_(c.II & ~c.F0)
    if ii > bestII[s][0]:
        bestII[s] = (ii, (n, [int(a) for a in c.A]))
    if z > best[s][0]:
        best[s] = (z, (n, [int(a) for a in c.A], c.j, c.n_(c.O)))
    if s in guess and not (guess[s][0] <= z <= guess[s][1]):
        outside_guess.setdefault(s, []).append((z, n, [int(a) for a in c.A]))
    return c, z

while time.time() - t0 < budget:
    s = splits[int(rng.integers(0, len(splits)))]
    K, m = mods[int(rng.integers(0, len(mods)))]
    if rng.random() < 0.03:
        # a class without a split level (all elements in one class modulo 3^K)
        from reflib import crt
        pat = [0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4] if (m % 5 == 0 and rng.random() < 0.5) else [int(z) for z in rng.integers(0, max(m, 1), size=12)]
        check([crt(0, K, (p * (m // 5)) % m if m % 5 == 0 else p % max(m, 1), m) for p in pat], 3 ** K * m)
        continue
    j = int(rng.integers(1, K))  # leave at least one level above the split
    A = rand_class(s, j, K, m, rng, pstay=float(rng.choice([0.3, 0.5, 0.7])))
    n = 3 ** K * m
    c, z = check(A, n)
    # a short climb on |Z_>=| with the first split held
    for step in range(12):
        if time.time() - t0 > budget:
            break
        A2 = list(A)
        i = int(rng.integers(0, 12))
        kind = rng.integers(0, 3)
        if kind == 0:
            A2[i] = (A2[i] + 3 ** int(rng.integers(j, K + 1)) * int(rng.integers(1, 3)) * (n // 3 ** K if False else 1)) % n
        elif kind == 1 and m > 1:
            A2[i] = (A2[i] + 3 ** K * int(rng.integers(1, m))) % n
        else:
            k2 = int(rng.integers(0, 12))
            if A2[k2] % 3 ** j != A2[i] % 3 ** j:
                continue
            A2[i] = A2[k2]
        if split_of(A2, n) != (j, tuple(sorted(s, reverse=True))) and split_of(A2, n)[1] != s:
            continue
        if split_of(A2, n)[0] != j:
            continue
        c2, z2 = check(A2, n)
        if z2 >= z:
            A, z = A2, z2

print(f"m12_ref.py: seed {seed}: {total} classes of twelve in {time.time() - t0:.0f} seconds; no assertion failed")
for s in O12:
    z, w = best[s]
    print(f"   {s}: {count[s]} classes; Lemma M12 (b): {M12[s]}; the largest |Z_>=| met: {z}" + (" (MET)" if z == M12[s] else "") + f" at {w}; the largest |II minus F_0| met: {bestII[s][0]} (T12's column II: see its table) at {bestII[s][1]}")
print("   classes outside the referee's guesses (3-split: how many, the first three):",
      {s: (len(v), v[:3]) for s, v in outside_guess.items()})
