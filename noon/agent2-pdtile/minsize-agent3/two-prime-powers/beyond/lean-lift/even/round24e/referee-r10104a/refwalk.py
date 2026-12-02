# Referee: walks over the residues modulo 5 and 7 (the 3-trees stay) that try to raise |Pi^-| above 10936. A walk bounds nothing.
import sys, time
import numpy as np
from refbuilt_tools import crt
from refcase import minus_count
def run(name, q3, X3, Y3, x5, y5, x7, y7, secs, seed):
    rng = np.random.default_rng(seed); mods = [q3, 5, 7]; n = q3 * 35
    def val(x5, y5, x7, y7):
        X = [crt([a, b, c], mods) for a, b, c in zip(X3, x5, x7)]; Y = [crt([a, b, c], mods) for a, b, c in zip(Y3, y5, y7)]
        return minus_count(X, Y, n)[0]
    cur = val(x5, y5, x7, y7); start = cur; best = cur; cnt = 0; kept = 0; t0 = time.time()
    while time.time() - t0 < secs:
        a5, b5, a7, b7 = list(x5), list(y5), list(x7), list(y7)
        for _ in range(int(rng.integers(1, 4))):
            m = int(rng.integers(0, 4)); i = int(rng.integers(0, 10))
            if m == 0: a5[i] = int(rng.integers(0, 5))
            elif m == 1:
                j = int(rng.integers(0, 10)); b5[i], b5[j] = b5[j], b5[i]
            elif m == 2: a7[i] = int(rng.integers(0, 7))
            else: b7[i] = int(rng.integers(0, 7))
        v = val(a5, b5, a7, b7); cnt += 1
        if v >= cur:
            cur = v; x5, y5, x7, y7 = a5, b5, a7, b7; kept += 1
            best = max(best, v)
    print(f"walk {name}, seed {seed}, Z_{n}: {cnt} pairs counted (|Pi^-| of each), {kept} moves kept; start {start}, end {cur}, largest met {best}", flush=True)
Y5 = [0,0,1,1,2,2,3,3,4,4]; Z0 = [0]*10; b12 = [0,0,0,0,0,1,0,1,0,1]
secs = float(sys.argv[1]); seed = int(sys.argv[2])
run("(iii), b12's residues", 243, [0,0,81,81,162,162,1,1,2,2], [0,0,9,9,18,18,3,3,6,6], b12, Y5, Z0, Z0, secs, seed)
run("(ii), b1's 3-trees, all residues 0", 81, [0,0,3,3,6,6,1,1,2,2], [0,0,27,27,54,54,9,9,18,18], Z0, Y5, Z0, Z0, secs, seed)
run("(ii), b1's 3-trees, b12's residues", 81, [0,0,3,3,6,6,1,1,2,2], [0,0,27,27,54,54,9,9,18,18], b12, Y5, Z0, Z0, secs, seed)
run("(4,4,2) first, residues of the count's best structure", 27, [0,0,0,0,1,1,1,1,2,2], [0,0,9,9,18,18,3,3,6,6], [0,0,0,1,0,0,0,1,0,1], Y5, Z0, Z0, secs, seed)
