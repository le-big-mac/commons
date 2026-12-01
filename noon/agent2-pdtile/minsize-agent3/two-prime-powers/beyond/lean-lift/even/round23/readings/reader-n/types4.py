# Point 4 (e): other multisets with 947100 (other placements allowed by (i) to (x)), on L = 4849845: for each, all parity
# patterns chi (least X), and for the patterns with X < 12 the best second pattern tau on Z_4L.
# usage: types4.py SEED COUNT [a s3 h]
import random
import sys
import time
import rncount as rc
import rngen
import even4 as e4

seed = int(sys.argv[1])
count = int(sys.argv[2])
fixed = [int(x) for x in sys.argv[3:6]] if len(sys.argv) > 3 else None
rng = random.Random(seed)
L = 4849845
t0 = time.time()
kinds17 = ["S7", "y", "R13", "Rnot13"]
for i in range(count):
    if fixed:
        a, s3, h = fixed
    else:
        a = rng.choice([0, 1])
        s3 = rng.choice([0, 1])
        h = rng.choice([0, 1])
    hy = rng.choice([False, True]) if h else False
    t17 = rng.choice(kinds17)
    n5 = rng.choice([0, 1, 2, 3, 4])
    B, n, info = rngen.build(rng, a=a, b=0, s3=s3, h=h, hy=hy, t17=t17, n5in19=n5)
    assert n == L
    S = lambda k: set(info[k])
    T19 = S("T19")
    desc = (f"a={a} seventh of T17: {t17}{' (in T19)' if info['T17'][-1] in T19 else ''}; T19: {len(T19 & S('S3'))} of S3, {len(T19 & S('S5'))} of S5, "
            f"{len(T19 & S('S7') & S('T13'))} of S7 in T13, {len(T19 & S('S7')) - len(T19 & S('S7') & S('T13'))} of S7 not in T13, {int(info['y'] in T19)} y, "
            f"{len(T19 & S('R') & S('T13'))} of R in T13, {len(T19 & S('R')) - len(T19 & S('R') & S('T13'))} of R not in T13")
    print(f"[{seed}.{i}] {desc}", flush=True)
    print(f"   roles: S3 {info['S3']} S5 {info['S5']} S7 {info['S7']} y {info['y']} T13 {sorted(info['T13'])} T17 {sorted(info['T17'])} T19 {sorted(info['T19'])}")
    r = e4.analyse(B, L, f"   [{seed}.{i}]", tau_for_below=12, max_chi=6, verbose=False)
    assert r["nb"] == 947100, r["nb"]
    v, c, t = r["best"]
    line = f"   RESULT [{seed}.{i}] bad {r['nb']}; best lift to 2L {2 * r['nb'] - r['ovmin']}; least X {r['xmin']} (so at most {2 * r['nb'] - r['xmin']} on every 2^k L); small X: {r['small'][:4]}; chi with X<12 up to complement: {r['ncand']}, tried {r['tried']}; best on Z_4L: {v}"
    if c is not None:
        line += f" with chi {e4.pat(c)} tau {e4.pat(t)}"
        if v > 1894188:
            B4 = e4.lift4(B, L, c, t)
            total = rc.count(B4, 4 * L)[0]
            line += f"\n   ABOVE 1894188: counted exactly on Z_{4 * L}: {total}: {sorted(B4)}"
    print(line + f"; {time.time() - t0:.0f} s", flush=True)
