"""Search for a decoration with a large K_other, exact counts by all signings (bf.py).
usage: climb.py L rmax seed seconds mode      mode: S11 (start from the family of rad(L), spread in Z_L), OO, any
Moves: move one element to another residue, add an element, drop one, double one, move b_1 or b_2 (any element).
Climb with sideways steps and occasional restarts; EVERY decoration that is evaluated is recorded by shape."""
import sys, time, random
from fractions import Fraction as Fr
from bf import K, shape, rad, prime_factors

def main(L, rmax, seed, secs, mode):
    rng = random.Random(seed); t0 = time.time(); cache = {}
    best = {}                      # shape -> (K_other, K_same, D)
    R = rad(L); ps = prime_factors(R)
    fam = sorted(((R // p) * t * (L // R)) % L for p in ps for t in range(1, p))
    famK = K(L, fam) if len(fam) <= rmax else None
    def ev(D):
        key = tuple(sorted(D))
        if key not in cache:
            ks, ko = K(L, list(key)); sh = shape(L, list(key)); cache[key] = (ko, ks, sh)
            if sh not in best or ko > best[sh][0]: best[sh] = (ko, ks, key)
        return cache[key]
    def start():
        if mode == "S11":
            w = rng.randrange(4)
            if w == 0 and len(fam) <= rmax: return list(fam)
            if w == 1 and len(fam) <= rmax:
                D = list(fam)
                for _ in range(rng.randint(1, 3)): D[rng.randrange(len(D))] = rng.randrange(L)
                return D
            r = rng.randint(4, rmax)
            return [3 * rng.randrange(L // 3) for _ in range(r - 2)] + [3 * rng.randrange(L // 3) + 1, 3 * rng.randrange(L // 3) + 2]
        if mode == "OO":
            a = rng.choice([3, 5]); b = rng.choice([3, 5]); r = rng.randint(a + b, rmax)
            return ([3 * rng.randrange(L // 3) + 1 for _ in range(a)] + [3 * rng.randrange(L // 3) + 2 for _ in range(b)]
                    + [3 * rng.randrange(L // 3) for _ in range(r - a - b)])
        return [rng.randrange(L) for _ in range(rng.randint(2, rmax))]
    def ok(D):
        if not 2 <= len(D) <= rmax: return False
        if mode in ("S11", "OO"): return shape(L, D) == mode
        return True
    nrest = 0
    while time.time() - t0 < secs:
        D = start()
        if not ok(D): continue
        cur = ev(D)[0]; stall = 0; nrest += 1
        while stall < 400 and time.time() - t0 < secs:
            E = list(D); w = rng.randrange(6)
            i = rng.randrange(len(E))
            if w <= 1: E[i] = rng.randrange(L)
            elif w == 2: E.append(rng.randrange(L))
            elif w == 3: E.pop(i)
            elif w == 4: E.append(E[i])
            else:                                     # move within the class modulo rad(L): changes only the deeper levels
                E[i] = (E[i] + R * rng.randrange(1, max(2, L // R))) % L
            if not ok(E): continue
            new = ev(E)[0]
            if new > cur: D, cur, stall = E, new, 0
            elif new == cur: D = E; stall += 1
            else: stall += 1
    print(f"Z_{L} (rad {R}), at most {rmax} elements, mode {mode}, seed {seed}: {len(cache)} decorations evaluated, {nrest} starts, {time.time()-t0:.0f} s")
    if famK: print(f"  family of rad: K_other = {famK[1]} = {float(famK[1]):.6f}")
    for sh in sorted(best):
        ko, ks, D = best[sh]
        print(f"  shape {sh}: largest K_other = {ko} = {float(ko):.6f} (K_same {ks}), {len(D)} elements: {list(D)}")
    if famK:
        above = [(v[0], k) for k, v in cache.items() if v[0] > famK[1]]
        print(f"  decorations above the family's value: {len(above)}")
        for a in above[:5]: print("    ", a)
        eq = [k for k, v in cache.items() if v[0] == famK[1]]
        print(f"  decorations equal to the family's value: {len(eq)}; smallest size {min(len(k) for k in eq) if eq else None}; "
              f"with an element not on the sublattice (L/rad)Z: {sum(1 for k in eq if any(x % (L // R) for x in k))}")
if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5])
