# Referee's seeded search around the known extremal multisets with N_5 empty (fourteen: T14's 22 on Z_385;
# sixteen: a built multiset, (12,1,1,1,1) at 5, (10,1^6) at 7, (6,1^10) at 11, (4,1^12) at 13): every change of one
# coordinate of one element, then annealing at a low temperature; objective |N'| among multisets with N_5 empty.
# usage: rseed.py M SECONDS SEED
import sys, time, random
import rlib
from runion import info, crt_value

def run(m, seconds, seed):
    rng = random.Random(seed)
    t0 = time.time()
    if m == 14:
        A0 = [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345]
        seeds = []
        for mods in ((5, 7, 11, 13), (25, 7, 11), (5, 49, 11)):
            st = []
            for a in A0:
                row = []
                for q in mods:
                    if q in (5, 7, 11):
                        row.append(a % q)
                    elif q == 25:
                        row.append(a % 5)
                    elif q == 49:
                        row.append(a % 7)
                    else:
                        row.append(0)
                st.append(row)
            seeds.append((mods, st))
        lim = 22
    else:
        # elements: 0..5 single at 7 (classes 1..6), in c_0 at 5; 6..11 in class 0 at 7 and c_0 at 5; 12..15 in class 0 at 7, classes 1..4 at 5
        r5 = [0] * 12 + [1, 2, 3, 4]
        r7 = [1, 2, 3, 4, 5, 6] + [0] * 10
        # 11: T' = the four single elements at 5 and two of c_0 (elements 6, 7) in one class; ten others distinct
        r11 = [1, 2, 3, 4, 5, 6, 0, 0, 7, 8, 9, 10, 0, 0, 0, 0]
        # 13: the four single elements at 5 in one class, the twelve others distinct
        r13 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 0, 0, 0, 0]
        seeds = [((5, 7, 11, 13), [[r5[t], r7[t], r11[t], r13[t]] for t in range(16)]),
                 ((25, 7, 11, 13), [[r5[t], r7[t], r11[t], r13[t]] for t in range(16)]),
                 ((5, 7, 11), [[r5[t], r7[t], r11[t]] for t in range(16)])]
        lim = 96
    best_all = (-1, None, None)
    for mods, st in seeds:
        n = 1
        for q in mods:
            n *= q
        def val(state):
            A = [crt_value(r, mods) for r in state]
            idx, n5, lv = info(A, n)
            return (len(idx) if len(n5) == 0 else -1), A
        base, A = val(st)
        print("seed on Z_%d:" % n, sorted(A), "|N'| =", base, flush=True)
        if base > best_all[0]:
            best_all = (base, sorted(A), n)
        hist = {}
        tried = 0
        for t in range(m):
            for j, q in enumerate(mods):
                for r in range(q):
                    if r == st[t][j]:
                        continue
                    new = [row[:] for row in st]
                    new[t][j] = r
                    v, A2 = val(new)
                    tried += 1
                    hist[v] = hist.get(v, 0) + 1
                    if v > best_all[0]:
                        best_all = (v, sorted(A2), n)
                        print("  NEW BEST:", best_all, flush=True)
            if time.time() - t0 > seconds * 0.5:
                break
        print("  single changes tried:", tried, " values (-1 = N_5 not empty):", sorted(hist.items(), reverse=True)[:8], flush=True)
    # annealing at low temperature from the seeds in turn
    evals = 0
    runs = 0
    ends = {}
    while time.time() - t0 < seconds:
        mods, st0 = seeds[runs % len(seeds)]
        runs += 1
        n = 1
        for q in mods:
            n *= q
        def val(state):
            A = [crt_value(r, mods) for r in state]
            idx, n5, lv = info(A, n)
            return (len(idx) if len(n5) == 0 else -1), A
        st = [row[:] for row in st0]
        cur, A = val(st)
        T = 3.0
        loc = cur
        for step in range(400):
            if time.time() - t0 > seconds:
                break
            new = [row[:] for row in st]
            for _ in range(rng.choice((1, 1, 2))):
                t = rng.randrange(m)
                j = rng.randrange(len(mods))
                if rng.random() < 0.5:
                    new[t][j] = new[rng.randrange(m)][j]
                else:
                    new[t][j] = rng.randrange(mods[j])
            v, A2 = val(new)
            evals += 1
            if v >= cur or (v >= 0 and rng.random() < pow(2.718281828, (v - cur) / T)):
                st, cur = new, v
                if cur > loc:
                    loc = cur
                if cur > best_all[0]:
                    best_all = (cur, sorted(A2), n)
                    print("  NEW BEST:", best_all, flush=True)
            T = max(0.5, T * 0.995)
        ends[loc] = ends.get(loc, 0) + 1
    print("annealing from the seeds: runs", runs, "evaluations", evals, "best value of a run -> runs:", sorted(ends.items()))
    print("largest |N'| with N_5 empty met:", best_all, " the remark's number:", lim)
    if best_all[0] > lim:
        print("ABOVE THE REMARK'S NUMBER")
    print("seconds %.0f" % (time.time() - t0))

if __name__ == "__main__":
    run(int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]))
