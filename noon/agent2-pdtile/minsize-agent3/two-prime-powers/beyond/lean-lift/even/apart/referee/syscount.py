# Referee, part D (1): systems of singles for odd m, counted by the rule of part 1 (the Given), my own program:
# bad signings = union over odd sets T of pairwise disjoint A_p and signs e of {A_p has the sign e_p for p in T, total = sum e_p p}.
# Counted total by total with inclusion and exclusion over the events that have that total.
# usage: syscount.py check ODDBEST.json | syscount.py climb ODDBEST.json M SECONDS SEED
import sys, json, time, random
from math import comb
from itertools import combinations, product


def ways(k, t):
    if k < 0 or abs(t) > k or (k + t) % 2:
        return 0
    return comb(k, (k + t) // 2)


def bad_count(sets, m):
    P = sorted(sets)
    comp = {(p, q): not (sets[p] & sets[q]) for p in P for q in P if p < q}
    atoms = {}
    for k in (1, 3, 5, 7):
        for T in combinations(P, k):
            if sum(p - 1 for p in T) > m - 1:
                continue
            if any(not comp[(p, q)] for p, q in combinations(T, 2)):
                continue
            for e in product((1, -1), repeat=k):
                t = sum(a * p for a, p in zip(e, T))
                if 0 < t <= m:  # the totals t < 0 are the mirror images
                    atoms.setdefault(t, []).append(dict(zip(T, e)))
    total = 0
    for t, ats in atoms.items():
        r = len(ats)
        # element-sign assignments of each atom
        asg = []
        for a in ats:
            d = {}
            for p, e in a.items():
                for x in sets[p]:
                    d[x] = e
            asg.append(d)

        def rec(i, cur, sign, any_):
            nonlocal total
            if i == r:
                if any_:
                    total += sign * ways(m - len(cur), t - sum(cur.values()))
                return
            rec(i + 1, cur, sign, any_)
            d = asg[i]
            for x, e in d.items():
                if cur.get(x, e) != e:
                    return
            new = dict(cur)
            new.update(d)
            rec(i + 1, new, -sign, True)

        rec(0, {}, -1, False)
    return 2 * total


def load(path, m):
    for r in json.load(open(path)):
        if r["m"] == m:
            return {int(p): frozenset(v) for p, v in r["sets"].items()}, int(r["bad"])
    raise SystemExit("no row")


def brute(sets, m):
    # the same union, signing by signing (all 2^(m-1) signings with the first sign +), with numpy; for checking bad_count
    import numpy as np
    N = 1 << (m - 1)
    x = np.arange(N, dtype=np.int64) << 1  # bit j set = element j has the sign -; element 0 has +
    pc = np.zeros(N, dtype=np.int16)
    for j in range(1, m):
        pc += ((x >> j) & 1).astype(np.int16)
    tot = m - 2 * pc
    P = sorted(sets)
    flat = {}
    for p in P:
        mask = sum(1 << j for j in sets[p])
        v = x & mask
        flat[p] = {1: v == 0, -1: v == mask}
    bad = np.zeros(N, dtype=bool)
    for k in (1, 3, 5):
        for T in combinations(P, k):
            if any(sets[p] & sets[q] for p, q in combinations(T, 2)):
                continue
            for e in product((1, -1), repeat=k):
                t = sum(a * p for a, p in zip(e, T))
                if abs(t) > m:
                    continue
                ev = tot == t
                for a, p in zip(e, T):
                    ev &= flat[p][a]
                bad |= ev
    return 2 * int(bad.sum())


if __name__ == "__main__":
    if sys.argv[1] == "check":
        for m in (13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33):
            sets, bad = load(sys.argv[2], m)
            c = bad_count(sets, m)
            line = f"m {m}: my rule count {c}; file {bad}; {'EQUAL' if c == bad else 'DIFFERENT'}"
            if m <= 23:
                b = brute(sets, m)
                line += f"; signing by signing with the Given {b} {'EQUAL' if b == bad else 'DIFFERENT'}"
            print(line, flush=True)
    else:
        path, m, secs, seed = sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
        rng = random.Random(seed)
        sets0, bad0 = load(path, m)
        P = sorted(sets0)
        t0 = time.time()
        n = 0
        best, bestsets = bad_count(sets0, m), dict(sets0)
        print(f"m {m}: start (the table's system) {best}; file {bad0}", flush=True)
        cur, cc = dict(sets0), best
        levels = {}
        while time.time() - t0 < secs:
            d2 = dict(cur)
            for _ in range(1 if rng.random() < 0.6 else 2):
                p = rng.choice(P)
                cand = [x for x in range(m) if x not in d2[p]]
                if not cand:
                    continue
                out = rng.choice(sorted(d2[p]))
                d2[p] = (d2[p] - {out}) | {rng.choice(cand)}
            c2 = bad_count(d2, m)
            n += 1
            levels[c2] = levels.get(c2, 0) + 1
            if c2 > best:
                best, bestsets = c2, dict(d2)
                print(f"   ABOVE THE TABLE: {c2} sets {dict((p, sorted(v)) for p, v in d2.items())}", flush=True)
            # keep moves that do not lower the count; sometimes keep one that lowers it a little; go back to the start now and then
            if c2 >= cc or rng.random() < 2.718281828 ** ((c2 - cc) / 6.0):
                cur, cc = d2, c2
            if n % 3000 == 0:
                cur, cc = dict(bestsets), best
        top = sorted(levels.items(), reverse=True)[:5]
        print(f"m {m}: systems counted {n}; largest {best}; top counts met (count: times) {top}; seconds {round(time.time() - t0)}", flush=True)
