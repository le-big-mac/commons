# Referee's climb for point 6 of the brief: can a class of twelve with |O*(C)| = 146 go with a large S' u N'(B)?
# B on Z_945 = Z_(27 * 5 * 7): C = 3 * X (X one of my classes with 146: T12's on Z_45, mine with (3,3,2,2,2) at 5 on Z_45,
# or the built S1, S2, S3 on Z_315 from struct146.json); a move on C is taken only if |O*(C)| stays 146 (counted from C alone).
# Y: four elements 1 modulo 3, Z: four elements 2 modulo 3, free.  Objective: bad signings outside F_0 (exact, row20.analyse,
# which also checks the assertions A1 to A7 on every multiset met).
# usage: climb20.py SEED SECONDS EXTRA BASE     (BASE: T12 | B | S1 | S2 | S3; EXTRA: 1, or one more prime power)
import sys, time, random, json
import rf_lib as L
import row20, o12

T12X = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
XB = [2, 5, 5, 13, 18, 22, 26, 26, 27, 29, 29, 38]      # the referee's class with 146 and (3,3,2,2,2) at 5


def main():
    seed, secs, extra = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    base = sys.argv[4] if len(sys.argv) > 4 else 'T12'
    rng = random.Random(seed)
    qs = [27, 5, 7] + ([extra] if extra > 1 else [])
    n = 1
    for q in qs:
        n *= q
    if base in ('T12', 'B'):
        X = T12X if base == 'T12' else XB
        fixed7 = None
    else:
        n0, X = json.load(open('struct146.json'))[base]
        assert n0 == 315
        fixed7 = [(3 * x) % 7 for x in X]
    t0 = time.time()
    viol = []
    met = 0
    best_all = None
    hist = {}

    def els_of(st):
        return [L.crt(list(e), qs) for e in st]

    def value(st):
        nonlocal met
        E = els_of(st)
        C, Y, Z = E[:12], E[12:16], E[16:]
        if o12.two_cols(C, n)[4] != 146:
            return None
        r = row20.analyse(C, Y, Z, n)
        if not r['ok']:
            return None
        met += 1
        row20.check(r, 'climb', n, sorted(E), viol)
        return r

    def start():
        st = []
        r5c = [(3 * x) % 5 for x in X]
        if fixed7 is not None:
            r7c = list(fixed7)
        else:
            if rng.random() < 0.5:
                r7 = {x: rng.randrange(7) for x in set(X)}
            else:
                vals = rng.sample(range(7), rng.choice([1, 2, 3, 4, 7]))
                r7 = {x: rng.choice(vals) for x in set(X)}
            r7c = [r7[x] for x in X]
        for i, x in enumerate(X):
            e = [(3 * x) % 27, r5c[i], r7c[i]] + ([rng.randrange(extra)] if extra > 1 else [])
            st.append(e)
        for r3 in (1, 2):
            a27 = r3 + 3 * rng.randrange(9)
            kind = rng.choice(['const', 'pairs', 'pairs'])
            c = rng.choice(st[:12])
            a = [a27, c[1] if rng.random() < 0.7 else rng.randrange(5), c[2] if rng.random() < 0.7 else rng.randrange(7)] + ([rng.randrange(extra)] if extra > 1 else [])
            b = list(a)
            if kind == 'pairs':
                comp = rng.choice([1, 2])
                b[comp] = rng.randrange(qs[comp])
            st += [list(a), list(a), list(b), list(b)]
        return st

    def mutate(st):
        new = [list(e) for e in st]
        for _ in range(rng.choice([1, 1, 2])):
            i = rng.randrange(20) if rng.random() < 0.5 else rng.randrange(12, 20)
            comp = rng.choice([1, 2, 2] + ([3] if extra > 1 else []) + ([0] if i >= 12 else []))
            o = rng.randrange(20)
            if comp == 0:
                # the residue modulo 27 of an element of Y or Z, its residue modulo 3 kept
                r3 = new[i][0] % 3
                val = new[rng.choice(range(12, 16) if i < 16 else range(16, 20))][0] if rng.random() < 0.5 else r3 + 3 * rng.randrange(9)
            else:
                val = new[o][comp] if rng.random() < 0.6 else rng.randrange(qs[comp])
            # move the element alone, or all elements equal to it together
            same = [t for t in range(20) if new[t] == new[i]]
            who = same if rng.random() < 0.7 else [i]
            for t in who:
                new[t][comp] = val
        return new

    while time.time() - t0 < secs:
        st = start()
        r = value(st)
        if r is None:
            continue
        stale = 0
        while time.time() - t0 < secs and stale < 200:
            cand = mutate(st)
            rc = value(cand)
            if rc is None:
                continue
            if rc['out'] >= r['out']:
                if rc['out'] > r['out']:
                    stale = 0
                else:
                    stale += 1
                st, r = cand, rc
            else:
                stale += 1
        hist[r['out']] = hist.get(r['out'], 0) + 1
        if best_all is None or r['out'] > best_all[0]['out']:
            best_all = (r, sorted(els_of(st)), els_of(st)[:12])
            print("new best: out", r['out'], "on Z_%d" % n, best_all[1], {k: r[k] for k in ['E', 'N', 'S', 'SuN', 'III', 'IIIr', 'O', 'splitC']}, flush=True)
    print("class of twelve at the start: 3 *", base, X)
    print("seed", seed, "seconds", round(time.time() - t0), "modulus", n, "multisets counted with |O*(C)| = 146 and first split (12,4,4):", met,
          "violations:", len(viol))
    print("ends of the climbs, by the number of bad signings outside F_0:", dict(sorted(hist.items(), reverse=True)[:8]))
    if best_all:
        r = best_all[0]
        C = best_all[2]
        print("largest out met:", r['out'], "on Z_%d" % n, best_all[1], {k: r[k] for k in ['E', 'N', 'S', 'SuN', 'III', 'IIIr', 'O', 'splitC']},
              "; its class of twelve", sorted(C), "has classes modulo 5:", sorted((sum(1 for x in C if x % 5 == t) for t in range(5)), reverse=True),
              "; B modulo 5:", sorted((sum(1 for x in best_all[1] if x % 5 == t) for t in range(5)), reverse=True),
              "; B modulo 7:", sorted((sum(1 for x in best_all[1] if x % 7 == t) for t in range(7)), reverse=True))


if __name__ == '__main__':
    main()
