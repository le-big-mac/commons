# Referee, part D (2), second kind of search: 13 elements, starts that are NOT the multiset of part 0.
# (a) part 0 with one or two elements replaced by a copy of another element (a class with two elements), then improved;
# (b) random multisets with a heavy class on several odd moduli (prime powers among them), improved by annealing.
# usage: search13r.py SECONDS SEED
import sys, time, random
from search13 import Mod, B0, M, random_move

if __name__ == "__main__":
    secs, seed = float(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    t0 = time.time()
    counted = 0
    overall = (0, None, None)
    mods = [15015, 105, 315, 945, 1155, 3465, 2835, 5775, 4725, 45045, 15015]
    share = secs / len(mods)
    for k, n in enumerate(mods):
        md = Mod(n)
        te = t0 + (k + 1) * share
        best = (0, None)
        runs = 0
        levels = {}
        while time.time() < te:
            runs += 1
            if k == 0:
                # part 0 with one or two elements made equal to another element
                B = list(B0)
                for _ in range(rng.choice((1, 1, 2))):
                    i, j = rng.sample(range(M), 2)
                    B[i] = B[j]
            elif k == len(mods) - 1:
                # part 0 with three or four elements replaced at random
                B = list(B0)
                for i in rng.sample(range(M), rng.choice((3, 4))):
                    B[i] = rng.randrange(n)
            else:
                heavy = rng.randrange(1, 9)
                B = [0] * heavy + [rng.randrange(n) for _ in range(M - heavy)]
            cur, cc = B, md.count(B)
            counted += 1
            temp = 8.0
            for step in range(700):
                if time.time() > te:
                    break
                C = random_move(md, cur, rng)
                c = md.count(C)
                counted += 1
                if c >= cc or rng.random() < 2.718281828 ** ((c - cc) / temp):
                    cur, cc = C, c
                if cc > best[0]:
                    best = (cc, list(cur))
                temp = max(0.5, temp * 0.993)
            levels[cc] = levels.get(cc, 0) + 1
        print(f"[n={n}] kind {'a: part 0 with a doubled element' if k == 0 else ('c: part 0 with 3 or 4 elements replaced' if k == len(mods) - 1 else 'b: random with a heavy class')}: runs {runs}; largest {best[0]} at {best[1]}; ends of runs (count: times) {sorted(levels.items(), reverse=True)[:5]}", flush=True)
        if best[0] > overall[0]:
            overall = (best[0], best[1], n)
    print("multisets counted in this run:", counted, "; largest overall", overall, "; seconds", round(time.time() - t0), flush=True)
