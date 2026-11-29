# Referee, part D (2), whole neighbourhoods of the multiset of part 0 on Z_15015 (exact counts from the definition):
#  one : every multiset that differs from it in exactly one element (any of the 15014 other residues)
#  pair: every multiset that differs from it in two elements, each changed in one residue (modulo one of 3, 5, 7, 11, 13)
# usage: search13n.py one|pair SECONDS
import sys, time
from itertools import combinations
from search13 import Mod, B0, M

if __name__ == "__main__":
    mode, secs = sys.argv[1], float(sys.argv[2])
    md = Mod(15015)
    t0 = time.time()
    base = md.count(B0)
    n = 0
    hist = {}
    above = []
    done = True
    if mode == "one":
        for i in range(int(sys.argv[3]) if len(sys.argv) > 3 else 0, M):   # optional third argument: the first element to change
            for r in range(15015):
                if r == B0[i]:
                    continue
                if time.time() - t0 > secs:
                    done = False
                    break
                C = list(B0)
                C[i] = r
                c = md.count(C)
                n += 1
                hist[c] = hist.get(c, 0) + 1
                if c > base:
                    above.append((c, C))
            if not done:
                print("CUT SHORT by the clock at element", i, flush=True)
                break
            print("element", i, "done; counted so far", n, "; largest so far", max(hist), flush=True)
    else:
        moves = []
        for i in range(M):
            for ci, q in enumerate(md.pp):
                for r in range(q):
                    if r != B0[i] % q:
                        moves.append((i, md.set_coord(B0[i], ci, r)))
        skip = int(sys.argv[3]) if len(sys.argv) > 3 else 0   # optional third argument: pairs (in this order) already counted by an earlier run
        seen = 0
        for (i, x), (j, y) in combinations(moves, 2):
            if i == j:
                continue
            seen += 1
            if seen <= skip:
                continue
            if time.time() - t0 > secs:
                done = False
                print("CUT SHORT by the clock", flush=True)
                break
            C = list(B0)
            C[i] = x
            C[j] = y
            c = md.count(C)
            n += 1
            hist[c] = hist.get(c, 0) + 1
            if c > base:
                above.append((c, C))
    print(f"mode {mode}: start {base}; multisets counted {n}; complete: {done}; largest {max(hist)}; counts met from the top (count: times) {sorted(hist.items(), reverse=True)[:6]}; above the start: {len(above)} {above[:3]}; seconds {round(time.time() - t0)}", flush=True)
