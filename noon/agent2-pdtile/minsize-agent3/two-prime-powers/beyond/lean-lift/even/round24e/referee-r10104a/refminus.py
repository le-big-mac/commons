# Referee: |Pi^-| (R1084's Statement R one size up) for the built pairs, and for random pairs (largest by case).
import sys, time
import numpy as np
from refcase import analyse, minus_count
from refbuilt_tools import crt
t0 = time.time()
def show(name, X, Y, n):
    r = analyse(X, Y, n); m, part = minus_count(X, Y, n)
    assert m <= r["tot"]
    print(f"{name}: Z_{n}: |Pi| = {r['tot']}, |Pi^-| = {m}; case {r['case']}; partners of N'(Y) in step (b): {r.get('partners_b')}; signings of N' of a class, their numbers of partners in Pi^- (all kinds of d): {part} [{time.time()-t0:.0f} s]", flush=True)
    return m
mode = sys.argv[1]
if mode == "built":
    show("b1 (author's)", [0,0,165,165,330,330,325,325,245,245], [0,0,351,351,297,297,333,333,99,99], 405)
    show("b10 (author's)", [0,0,810,810,405,405,730,730,245,245], [0,0,981,981,747,747,3,3,249,249], 1215)
    show("b12 (author's)", [0,0,810,810,405,891,730,1,245,731], [0,0,981,981,747,747,3,3,249,249], 1215)
    X243 = [0,0,81,81,162,162,1,1,2,2]; Y243 = [0,0,9,9,18,18,3,3,6,6]; Y5 = [0,0,1,1,2,2,3,3,4,4]; Z0 = [0]*10
    X81 = [0,0,3,3,6,6,1,1,2,2]; Y81 = [0,0,27,27,54,54,9,9,18,18]
    def xres(single, swap):
        r = [0]*6; r[single] = 1
        return r + [0, 1] + ([1, 0] if swap else [0, 1])
    plan = [(7, 5, False), (11, 0, True), (13, 4, False), (17, 1, True), (19, 3, False), (23, 2, True), (29, 2, False), (31, 3, True)]
    for k in [int(a) for a in sys.argv[2:]]:
        pl = plan[:k]
        for nm, x3, y3, q in (("r", X243, Y243, 243), ("q", X81, Y81, 81)):
            mods = [q, 5] + [p for p, _, _ in pl]; n = 1
            for m in mods: n *= m
            X = [crt([c[i] for c in [x3, Z0] + [xres(s, sw) for _, s, sw in pl]], mods) for i in range(10)]
            Y = [crt([c[i] for c in [y3, Y5] + [Z0 for _ in pl]], mods) for i in range(10)]
            show(f"{nm}{k} (referee's)", X, Y, n)
    # b12's residues modulo 5 for X with further primes (X not constant modulo 5)
    for k in [int(a) for a in sys.argv[2:] if int(a) <= 2]:
        pl = plan[:k]
        mods = [243, 5] + [p for p, _, _ in pl]; n = 1
        for m in mods: n *= m
        X5 = [0,0,0,0,0,1,0,1,0,1]
        X = [crt([c[i] for c in [X243, X5] + [xres(s, sw) for _, s, sw in pl]], mods) for i in range(10)]
        Y = [crt([c[i] for c in [Y243, Y5] + [Z0 for _ in pl]], mods) for i in range(10)]
        show(f"t{k} (referee's: b12's residues modulo 5 for X, {k} further primes)", X, Y, n)
else:
    from refrand import make, FAMS, TOPY
    seed = int(sys.argv[2]); secs = float(sys.argv[3]); fams = sys.argv[4].split(",")
    best = {}; cnt = 0; over = []
    for fam in fams:
        for md in ("free", "top", "first"):
            rng = np.random.default_rng(seed); t1 = time.time()
            while time.time() - t1 < secs:
                K, qs = FAMS[fam][int(rng.integers(0, len(FAMS[fam])))]
                if md == "free": X, Y, n = make(rng, K, qs)
                elif K < 3: continue
                elif md == "top": X, Y, n = make(rng, K, qs, forceX=(6,2,2), forceY=TOPY[int(rng.integers(0, len(TOPY)))], later=True)
                else:
                    fx = [(7,3), (4,4,2), (4,3,3), (8,2), (5,5)][int(rng.integers(0, 5))]
                    X, Y, n = make(rng, K, qs, forceX=fx, forceY=(6,2,2) if rng.random() < 0.6 else None, later=True)
                r = analyse(X, Y, n); m, part = minus_count(X, Y, n); cnt += 1
                assert m <= r["tot"]
                key = r["case"].split(" Y=")[0]
                b = best.setdefault(key, [0, -1, 0, 0])
                b[0] += 1
                if m > b[1]: b[1] = m
                b[2] = max(b[2], r["tot"]); b[3] = max([b[3]] + part)
                if m > 10936: over.append((m, X, Y, n))
    print(f"seed {seed}: {cnt} pairs; |Pi^-| counted for each; pairs with |Pi^-| > 10936: {len(over)}", over[:3])
    print("| case | pairs | largest |Pi^-| | largest |Pi| | most partners in Pi^- of one signing of N' |")
    for k in sorted(best): print("|", k, "|", " | ".join(str(x) for x in best[k]), "|")
