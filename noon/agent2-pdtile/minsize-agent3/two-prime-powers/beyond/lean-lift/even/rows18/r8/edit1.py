import re
p = 'test864.py'; t = open(p).read()
old = """            out.append((tuple(rest[t] - kY[t] for t in range(5)), kY, kZ))
    return out
"""
new = """            kX = tuple(rest[t] - kY[t] for t in range(5))
            cols = [(s[t], kX[t], kY[t], kZ[t]) for t in range(5)]
            if canonical and any(cols[t][0] == cols[t + 1][0] and cols[t] > cols[t + 1] for t in range(4)): continue
            out.append((kX, kY, kZ))
    return out
"""
assert t.count(old) == 1; t = t.replace(old, new)
old = "def matrices(s):\n    \"\"\"all triples (kX, kY, kZ) of vectors with sums 8, 6, 4 and kX + kY + kZ = s\"\"\""
new = "def matrices(s, canonical=True):\n    \"\"\"all triples (kX, kY, kZ) of vectors with sums 8, 6, 4 and kX + kY + kZ = s; canonical: one triple from each orbit\n    of the permutations of the classes c_t of equal size (the columns of equal size in non-decreasing order)\"\"\""
assert t.count(old) == 1; t = t.replace(old, new)
old = """    for s in HEAVY:
        M = matrices(s)
        if mode == 'exh105': rng.shuffle(M)
        for ks in M:
            if time.time() - t0 > secs: stat['STOPPED BY THE CLOCK before all triples of %s' % (s,)] += 1; break
            if mode == 'exh15': B = from_k(ks, [], [()] * 18); n = 15
            else:
                r7 = res7(rng.choice(['struct', 'struct', 'pairsXY', 'rand', 'few'])); B = from_k(ks, [7], [(x,) for x in r7]); n = 105
            check18(B, n, '%s on Z_%d, triple of vectors' % (s, n))
        stat['vector triples of %s (all there are)' % (s,)] = len(M)
"""
new = """    rounds = 0; stopped = False
    while not stopped:
        rounds += 1
        for s in HEAVY:
            M = matrices(s)
            for ks in M:
                if time.time() - t0 > secs: stopped = True; break
                if mode == 'exh15': B = from_k(ks, [], [()] * 18); n = 15
                else:
                    r7 = res7(rng.choice(['struct', 'struct', 'pairsXY', 'rand', 'few'])); B = from_k(ks, [7], [(x,) for x in r7]); n = 105
                check18(B, n, '%s on Z_%d, triple of vectors' % (s, n))
            if stopped: break
            stat['vector triples of %s up to permutations of classes of equal size (all of them: %d of %d)' % (s, len(M), len(matrices(s, False)))] = len(M)
        if mode == 'exh15': break
    stat['complete rounds over all triples of the five structures' if not stopped else 'STOPPED BY THE CLOCK in round'] = rounds
"""
assert t.count(old) == 1; t = t.replace(old, new)
open(p, 'w').write(t)
