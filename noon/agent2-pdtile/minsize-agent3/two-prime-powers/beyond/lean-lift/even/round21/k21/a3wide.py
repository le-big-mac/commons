"""Role K21, after the referee's report.  Lemma A (A3) in its wider form (the referee's change 5, third point; the
argument is that of T21's Step 0): if 11 has a live level, a_11 the first, and a > a_11 is ANY exponent (live or
not), then no signing is bad at a divisor d with 11^a || d.
Multisets of twenty-one elements in the setting M on moduli with 11^2 or 11^3, a random structure of 11 at level 1
(or 2 when the modulus has 11^3), random higher digits (in half of the multisets with the structure ((11,1^10); 0)
the class of eleven gets eleven different next digits: a second live level).  ASSERTED for every divisor d whose
exponent of 11 is above a_11: no signing is bad at d (lib21, all signings).   usage: a3wide.py SEED SECONDS"""
import sys, time, random
import lib21, setm21
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time()
n_ms = 0; n_two = 0; n_div = 0; n_live_div = 0; byexp = {}
while time.time() - t0 < SECS:
    e11 = rng.choice([2, 2, 3]); lv = 2 if (e11 == 3 and rng.random() < 0.4) else 1
    exps = {3: rng.choice([1, 2]), 5: 1, 7: 1, 11: e11, 13: rng.choice([0, 1]), 17: 0, 19: 0}
    if rng.random() < 0.4: k, Ts, Us = 10, (11,), ()
    else: k, Ts, Us = setm21.random_structure(rng, 11, 21, lv == 2)
    npc = len(Ts) + len(Us); want = tuple(rng.randrange(npc) if (npc and rng.random() < 0.5) else None for _ in range(3))
    B, n = setm21.build(rng, exps, disjoint=rng.random() < 0.7, plans={11: (lv, k, Ts, Us, want, rng.random() < 0.5)})
    fl = setm21.first_live(B, n, 11); assert fl is not None
    a11 = fl[0]; two = fl[4] == 2
    for d in lib21.divisors(n):
        a = lib21.factor(d).get(11, 0)
        if a > a11:
            assert lib21.bad_at(B, d).size == 0, ('(A3) wide', B, n, d)
            n_div += 1; byexp[(a11, a)] = byexp.get((a11, a), 0) + 1
            if two: n_live_div += 1
    n_ms += 1; n_two += two
print('seed %s, %d s: multisets in the setting M on moduli with 11^2 or 11^3: %d (with a second live level of 11: %d); divisors with an exponent of 11 above the first live level: %d (in the multisets with a second live level: %d), by (first live level, exponent): %s; no signing bad at any of them (ASSERTED)' % (sys.argv[1], int(time.time() - t0), n_ms, n_two, n_div, n_live_div, sorted(byexp.items())))
