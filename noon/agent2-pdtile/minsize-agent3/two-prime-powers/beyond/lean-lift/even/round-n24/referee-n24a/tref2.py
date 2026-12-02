"""Referee n24a, 1 December 2026: two more families, with the functions of tref.py (imported; its own modes do not run).
usage: tref2.py MODE MODULUS SEED SECONDS
MODE: near  starts with one of the four full groups of (A7) at 7 and a form of 11 that has signings ((4,2^10); with 121 in the
            modulus also (3,1^10),(1^11); (2^11) and a pair; (1^11),(1^11) and a pair), or the kind 13 with b = 0 when 13 is
            in the modulus; then one to three residues (of ANY prime power of the modulus, 7 included) are changed;
            every clause of check_A (tref.py) is asserted for every multiset
      c7m   modulus 245: the first live level of 7 is level 2 with a full group with a single element ((1^7), (3,1^6), (4,1^6))
            beside a full group without one (the seven lists of the text): |N_7 \\ F_0| against 1536"""
import sys, time
import numpy as np
from tref import *          # MODE, N, SEED, SECONDS, rnd, F, T0, bad, refute, make, check_A, report, lay, compositions, FOUR, PURE7, lay7, forms11, order_by
from cntref import analyse, kinds, crt, structure, live_levels

if MODE == 'near':
    stats = {}; n = 0; a11 = F.get(11, 0); starts = {}
    good = [f for f in forms11(a11) if f[0] in ('E0 (4,2^10)', 'E0 (2^11)+2', 'E2 (1^11),(1^11)+2', 'E2 (3,1^10),(1^11)')]
    while time.time() - T0 < SECONDS:
        res = {}
        L, r7 = lay7(rnd, F[7], FOUR[:1] if rnd.random() < 0.6 else FOUR); res[7 ** F[7]] = r7
        order = list(range(24)); rnd.shuffle(order)
        use13 = 13 in F and rnd.random() < 0.5
        if use13:
            # the kind 13 with b = 0: 13 = (12,1^12), the twelve single elements in one class modulo 11, the class of twelve
            # with one of them (3,1^10) modulo 11: so 11 = (14,1^10) with the twelve single elements of 13 in its class of 14
            r13 = [None] * 24; r11 = [None] * 24; d13 = rnd.sample(range(13), 13); d11 = rnd.sample(range(11), 11)
            for i, j in enumerate(order[:12]): r13[j] = d13[i + 1]; r11[j] = d11[0]
            for i, j in enumerate(order[12:]): r13[j] = d13[0]; r11[j] = d11[0] if i < 2 else d11[i - 1]
            res[13] = r13; res[11 ** a11] = [x + (11 * 3 if a11 > 1 else 0) for x in r11]; name = 'kind 13'
        else:
            name, g = rnd.choice(good); res[11 ** a11] = lay(11, a11, g, order, rnd)
            if 13 in F: res[13] = [rnd.randrange(13)] * 24
        mods = list(res); B = [crt([res[m][j] for m in mods], mods) for j in range(24)]
        v = check_A(B, stats, 'start ' + name); n += 1; starts[name] = max(starts.get(name, 0), v)
        for _ in range(8):
            new = {q: list(x) for q, x in res.items()}
            for _ in range(rnd.choice([1, 1, 2, 3])):
                q = rnd.choice(mods); j = rnd.randrange(24)
                new[q][j] = new[q][rnd.randrange(24)] if rnd.random() < 0.7 else rnd.randrange(q)
            B2 = [crt([new[m][j] for m in mods], mods) for j in range(24)]
            check_A(B2, stats, 'near ' + name); n += 1
    report(stats, n); print('    largest |A| of the starts, by form:', starts)

elif MODE == 'c7m':
    assert N == 245
    G1 = [[1] * 7, [3] + [1] * 6, [4] + [1] * 6]
    G2 = [[2] * 7, [3] + [2] * 6, [4] + [2] * 6, [3, 3] + [2] * 5, [5] + [2] * 6, [4, 3] + [2] * 5, [3, 3, 3] + [2] * 4]
    stats = {}; n = 0; top = 0; topB = None
    while time.time() - T0 < SECONDS:
        g1 = rnd.choice(G1); g2 = rnd.choice(G2); rest = 24 - sum(g1) - sum(g2)
        if rest < 0: continue
        groups = [g1, g2] + ([[rest]] if rest and rnd.random() < 0.7 else ([[1] * rest] if rest else []))
        r49 = lay(7, 2, groups, list(range(24)), rnd)
        # residues modulo 5 by subclass
        r5 = []; t = rnd.random()
        for g in groups:
            base = rnd.randrange(5)
            for z in g:
                u = rnd.random()
                if z == 1: r5.append(base)
                elif u < 0.4: r5 += [base] * z
                elif u < 0.7 and z == 5: r5 += rnd.sample(range(5), 5)
                elif u < 0.85:
                    x = rnd.randrange(5); r5 += [x] * z
                else: r5 += [rnd.randrange(5) for _ in range(z)]
        B = [crt([a, b], [49, 5]) for a, b in zip(r49, r5)]
        rs, live = analyse(B, N); nq = kinds(rs, live, prime_to_5=False); v = len(nq.get(7, [])); n += 1
        assert live[7] == [2], live
        key = str((g1, g2)); stats[key] = max(stats.get(key, 0), v)
        if v > top: top = v; topB = sorted(B)
        if v > 1536: refute('N_7 = %d > 1536 in the mixed case' % v, B)
    print('mode c7m, modulus 245, seed %d, %.0f s: %d multisets with a full group with a single element beside one without at level 2 of 7; asserted: |N_7 \\ F_0| <= 1536; refutations: %d; the largest value met: %d' % (SEED, time.time() - T0, n, len(bad), top))
    print('    pairs of lists with a signing:', {k: v for k, v in stats.items() if v})
print('refutations in all:', len(bad), bad[:5])
