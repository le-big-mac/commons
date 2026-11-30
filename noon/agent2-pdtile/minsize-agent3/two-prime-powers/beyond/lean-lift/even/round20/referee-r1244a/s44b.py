# Referee, second look: multisets of the row (12,4,4) that are (4,4,4,4,4) at 5, counted with row20.analyse (all signings,
# every divisor), against Lemma S44+ , Lemma III44 and Theorem R44 of the revised text.
# ASSERTED for every multiset (a failure is printed as VIOLATION and counted):
#   V0 B is (4,4,4,4,4) modulo 5 and has first split (12,4,4);
#   V1 |S'| <= 160;  V2 |S'| <= 44 if Y or Z is not "two elements in each of two classes modulo 5";
#   V3 |S'| + |N'(B)| <= 2338;  V4 III outside F_0 and N' <= 5216, and <= 5184 if |O*(C)| <= 144;
#   V5 bad outside F_0 <= 33888, and <= 33856 if |O*(C)| <= 144;  V6 |N'(B)| <= 2178.
# usage: s44.py SEED SECONDS K      (K = 3: Z_945, K = 4: Z_2835; K = 1: Z_105)
import sys, time, random
import rf_lib as L
import row20

# shapes at 7 over the ten units: (4,4,4,2,2,2,2), (8,2^6), (6,4,2^5), or random residues (None)
SHAPES7 = [[0, 0, 1, 1, 2, 2, 3, 4, 5, 6], [0, 0, 1, 1, 2, 2, 3, 4, 5, 6], [0, 0, 0, 0, 1, 2, 3, 4, 5, 6], [0, 0, 0, 0, 1, 2, 3, 4, 5, 6],
           [0, 0, 0, 1, 1, 2, 3, 4, 5, 6], None]


def positions(V):
    c = sorted((sum(1 for x in V if x % 5 == t) for t in range(5)), reverse=True)
    return 'two and two' if c[:2] == [2, 2] else 'other'

def check(tag, n, C, Y, Z, viol, stat):
    r = row20.analyse(C, Y, Z, n)
    B = C + Y + Z
    if not r['ok'] or sorted(sum(1 for b in B if b % 5 == t) for t in range(5)) != [4] * 5:
        stat['skipped'] = stat.get('skipped', 0) + 1
        return None
    py, pz = positions(Y), positions(Z)
    both = (py == 'two and two' and pz == 'two and two')
    bad = []
    if r['S'] > 160: bad.append('V1')
    if not both and r['S'] > 44: bad.append('V2')
    if r['S'] + r['N'] > 2338: bad.append('V3')
    if r['IIIr'] > (5216 if r['O'] == 146 else 5184): bad.append('V4')
    if r['out'] > (33888 if r['O'] == 146 else 33856): bad.append('V5')
    if r['N'] > 2178: bad.append('V6')
    if r['F0'] != 184756 or r['E'] != 26334: bad.append('E')
    if bad:
        viol.append(bad)
        print("VIOLATION", bad, tag, "Z_%d" % n, sorted(B), {k: r[k] for k in ['out', 'S', 'N', 'SuN', 'IIIr', 'O']}, flush=True)
    key = ('O* = 146' if r['O'] == 146 else 'O* <= 144', 'both two and two' if both else 'other')
    stat[key] = stat.get(key, 0) + 1
    r['both'] = both
    return r

def main():
    seed, secs, k = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    viol, stat = [], {}
    best = {}
    def note(name, r, n, B):
        if r is None:
            return
        for key, val in [('out', r['out']), ('S both' if r['both'] else 'S other', r['S']), ('S+N', r['S'] + r['N']),
                         ('IIIr', r['IIIr']), ('out with 146', r['out'] if r['O'] == 146 else -1)]:
            if key not in best or val > best[key][0]:
                best[key] = (val, n, sorted(B), {q: r[q] for q in ['out', 'S', 'N', 'SuN', 'IIIr', 'O']})
    named = [("the author's 33824", 2835, [164, 366, 417, 684, 730, 973, 1176, 1401, 1632, 1680, 1703, 1899, 2085, 2211, 2350, 2513, 2593, 2594, 2682, 2682]),
             ("the author's 33744", 945, [28, 28, 213, 213, 285, 285, 434, 434, 519, 519, 595, 595, 627, 627, 741, 741, 812, 812, 891, 891]),
             ("the text's 160 on Z_105", 105, [3, 3, 35, 35, 39, 39, 48, 48, 54, 54, 56, 56, 57, 57, 70, 70, 72, 72, 91, 91]),
             ("the text's 2322 on Z_2835", 2835, [12, 12, 133, 700, 700, 728, 771, 771, 973, 996, 996, 1089, 1089, 1274, 1799, 1872, 1872, 2085, 2085, 2408]),
             ("mine, 33736", 945, [81, 81, 150, 150, 348, 348, 380, 380, 384, 384, 471, 471, 568, 568, 784, 784, 812, 812, 897, 897])]
    if k == 0:
        for name, n, els in named:
            j0, sizes, parts = L.split3(els, n)
            C = [els[i] for i in parts[0]]; Y = [els[i] for i in parts[1]]; Z = [els[i] for i in parts[2]]
            r = check(name, n, C, Y, Z, viol, stat)
            print(name, "on Z_%d" % n, els, ":", {q: r[q] for q in ['j0', 'out', 'E', 'S', 'N', 'SuN', 'III', 'IIIr', 'O', 'splitC']},
                  "; Y, Z both two and two:", r['both'], "; classes modulo 7:", sorted((sum(1 for b in els if b % 7 == t) for t in range(7)), reverse=True))
        print("named:", len(named), "; violations:", len(viol))
        return
    t3 = 3 ** k
    n = t3 * 35
    # templates for the 3-adic residues of the six pairs of C (all 0 modulo 3), modulo 27 (K >= 3)
    T146 = [15, 24, 6, 6, 12, 0]          # 3 * T12's twelve: C_8 = pairs 0..3, P = pair 4, P' = pair 5
    brief = [591, 684, 1176, 1227, 1275, 1467]     # the class of twelve of the brief's best: 3-split (6,4,2), 144
    t0 = time.time()
    while time.time() - t0 < secs:
        kind = rng.choice(['t146', 't146', 't144', 'brief', 'rand']) if k >= 3 else 'rand'
        if kind in ('t146', 't144'):
            c3 = [(x + 27 * rng.randrange(t3 // 27)) % t3 if rng.random() < 0.3 else x for x in T146]
        elif kind == 'brief':
            c3 = [x % t3 for x in brief]
        else:
            c3 = [3 * rng.randrange(t3 // 3) for _ in range(6)]
        # units: six pairs of C, then Y and Z as two pairs each or as four single elements (a pair broken)
        yk = rng.choice(['pairs', 'pairs', 'pairs', 'one class', 'broken'])
        zk = rng.choice(['pairs', 'pairs', 'pairs', 'one class', 'broken'])
        # the five classes modulo 5: 20 places, four in each class; a random filling that respects the kinds
        for _try in range(200):
            places = [t for t in range(5) for _ in range(4)]
            rng.shuffle(places)
            r5 = {}
            ok = True
            # C pairs take two places of one class each
            cnt = [4] * 5
            def take(t, m):
                if cnt[t] < m:
                    return False
                cnt[t] -= m
                return True
            cl = [rng.randrange(5) for _ in range(6)]
            if kind == 't146':
                # P and P' in one class, the four pairs of C_8 in the four others
                perm = rng.sample(range(5), 5)
                cl = perm[:4] + [perm[4], perm[4]]
            if not all(take(t, 2) for t in cl):
                continue
            def four(kindv):
                if kindv == 'pairs':
                    a, b = rng.randrange(5), rng.randrange(5)
                    if a == b:
                        return None
                    return [a, a, b, b] if take(a, 2) and take(b, 2) else None
                if kindv == 'one class':
                    a = rng.randrange(5)
                    return [a] * 4 if take(a, 4) else None
                v = [rng.randrange(5) for _ in range(4)]
                for t in v:
                    if not take(t, 1):
                        return None
                return v
            y5 = four(yk)
            if y5 is None:
                continue
            z5 = four(zk)
            if z5 is None or any(cnt):
                continue
            break
        else:
            continue
        # residues modulo 7: the shape (4,4,4,2,2,2,2) over the ten "units", or random
        units7 = list(range(10))
        rng.shuffle(units7)
        shape = rng.choice(SHAPES7)
        if shape is not None:
            lab = dict(zip(units7, shape))
        else:
            lab = {u: rng.randrange(7) for u in range(10)}
        # the 3-adic residues of Y (1 modulo 3) and Z (2 modulo 3): constant, or two values
        def r3(res):
            a = res + 3 * rng.randrange(t3 // 3)
            b = a if rng.random() < 0.75 else res + 3 * rng.randrange(t3 // 3)
            return [a, a, b, b]
        y3, z3 = r3(1), r3(2)
        C = []
        for u in range(6):
            x = L.crt([c3[u], cl[u], lab[u]], [t3, 5, 7])
            C += [x, x]
        Y = [L.crt([y3[i], y5[i], lab[6 + i // 2] if yk != 'broken' or rng.random() < 0.5 else rng.randrange(7)], [t3, 5, 7]) for i in range(4)]
        Z = [L.crt([z3[i], z5[i], lab[8 + i // 2] if zk != 'broken' or rng.random() < 0.5 else rng.randrange(7)], [t3, 5, 7]) for i in range(4)]
        r = check(kind, n, C, Y, Z, viol, stat)
        note(kind, r, n, C + Y + Z)
    print("seed", seed, "seconds", round(time.time() - t0), "modulus", n, "; multisets that are (4,4,4,4,4) at 5, by |O*(C)| and the positions of Y and Z:", stat,
          "; violations:", len(viol))
    for key, v in sorted(best.items()):
        print("  largest", key, ":", v[0], "on Z_%d" % v[1], v[2], v[3])

if __name__ == '__main__':
    main()
