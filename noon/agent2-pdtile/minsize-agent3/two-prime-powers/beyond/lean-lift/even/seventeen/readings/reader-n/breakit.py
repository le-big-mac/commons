# Reader's attempts to break "at most 34780 on a modulus that is twice an odd number".
# Part 1: random multisets with T17's nine conditions, of random kind, with shuffled residues, some with a level
#   of 3, 5 or 7 one deeper (9, 25, 49) and some with a further prime 19; the odd count from the definition (must be 17394,
#   the set must be the described one); lifts by the least-overlap pattern and by random parity patterns, each counted
#   from the definition on the even modulus, against twice the odd count less the overlap.
# Part 2: from the multiset with 34780 on Z_30030, single-element moves (a random new residue), counted from the definition.
# usage: breakit.py 1 SEED TRIALS | breakit.py 2 SEED MOVES
import sys, time, itertools
import numpy as np
from kinds17 import M, N, U, S5, S7, ZS, bad_described, overlaps, badmask, crt


def realise_deep(z, T13, rng):
    T11 = list(U) + list(S5) + [z]
    S11 = [x for x in range(M) if x not in T11]
    singles = {3: list(U), 5: list(S5), 7: list(S7), 11: S11, 13: [x for x in range(M) if x not in T13], 17: list(range(1, M))}
    mods, cols = [], []
    for p in (3, 5, 7, 11, 13, 17):
        k = 2 if (p <= 7 and rng.random() < 0.3) else 1
        q = p ** k
        c = int(rng.integers(0, q // p))           # the common class modulo p^(k-1)
        vals = list(range(1, p))
        rng.shuffle(vals)
        cls = {x: 0 for x in range(M)}
        for x, r in zip(singles[p], vals):
            cls[x] = r
        shift = int(rng.integers(0, p))
        cols.append([(c + (q // p) * ((cls[x] + shift) % p)) % q for x in range(M)])
        mods.append(q)
    if rng.random() < 0.35:
        mods.append(19)
        cols.append([int(v) for v in rng.integers(0, 19, size=M)])
    B = []
    for x in range(M):
        b, n = crt([col[x] for col in cols], mods)
        B.append(b)
    return B, n


def lift(B, n, pi):
    return [b if b % 2 == ((pi >> j) & 1) else b + n for j, b in enumerate(B)], 2 * n


if __name__ == '__main__':
    part, seed, count = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = np.random.default_rng(seed)
    if part == 1:
        best = 0
        allok = True
        for t in range(count):
            t0 = time.time()
            z = int(rng.choice(S7 + ZS))
            while True:
                T13 = tuple(sorted(int(x) for x in rng.choice(M, size=5, replace=False)))
                if not (0 in T13 and 1 in T13):
                    break
            bad, parts = bad_described(z, T13)
            ov = overlaps(bad)
            B, n = realise_deep(z, T13, rng)
            bd = badmask(B, n)
            same = bool(np.array_equal(bd, bad))
            o2 = ov.copy()
            o2[0] = o2[N - 1] = 1 << 40
            pis = [int(np.argmin(o2))] + [int(x) for x in rng.integers(1, N - 1, size=2)]
            res = []
            for pi in pis:
                B2, n2 = lift(B, n, pi)
                c2 = int(badmask(B2, n2).sum())
                ok = c2 == 2 * int(bd.sum()) - int(ov[pi])
                allok &= ok and same
                best = max(best, c2)
                res.append((c2, int(ov[pi]), 'EQUAL' if ok else 'DIFFERENT'))
            print(f"trial {t}: z={z} T13={T13} on Z_{n}: {int(bd.sum())} from the definition, set {'EQUAL' if same else 'DIFFERENT'} to the described; "
                  f"lifts on Z_{2 * n} (count, overlap, against 2*odd - overlap): {res}; {time.time() - t0:.0f} s; {B}", flush=True)
        print(f"SUMMARY part 1 seed {seed}: trials {count}; everything as the description says: {allok}; largest count on an even modulus: {best}")
    else:
        B0 = [210, 1540, 3000, 3003, 6930, 10080, 11010, 14010, 16800, 17550, 19404, 21021, 22020, 23520, 27027, 28490, 29640]
        n = 30030
        c0 = int(badmask(B0, n).sum())
        best = c0
        hist = {}
        for t in range(count):
            B = list(B0)
            j = int(rng.integers(0, M))
            B[j] = int(rng.integers(0, n))
            c = int(badmask(B, n).sum())
            hist[c] = hist.get(c, 0) + 1
            best = max(best, c)
        print(f"SUMMARY part 2 seed {seed}: start {c0} on Z_{n}; {count} single-element moves; largest count met {best}; the five largest counts met (count: times): {sorted(hist.items(), reverse=True)[:5]}")
