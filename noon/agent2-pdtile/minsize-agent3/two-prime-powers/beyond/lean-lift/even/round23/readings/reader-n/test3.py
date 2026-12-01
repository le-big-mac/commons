# Point 3: multisets built with (i) to (viii) and chosen placements; exact count against K23's formula.
# usage: test3.py SEED PART      PART: ten | break
import random
import sys
import time
import rncount as rc
import rngen

seed = int(sys.argv[1])
part = sys.argv[2]
rng = random.Random(seed)
t0 = time.time()
fails = 0
done = 0
seen = {}
if part == "ten":
    # (i) to (x) hold: a in {0,1}, b = 0, s3 in {0,1}, h in {0,1}; the free things vary
    cases = []
    for a in (0, 1):
        for s3 in (0, 1):
            for h in (0, 1):
                for hy in ((False, True) if h else (False,)):
                    for t17 in ("S7", "y", "R13", "Rnot13"):
                        cases.append(dict(a=a, b=0, s3=s3, h=h, hy=hy, t17=t17))
    rng.shuffle(cases)
    levelsets = [None, {3: 2}, {5: 2}, {7: 2}, {11: 2}, {13: 2}, {3: 2, 11: 2}, {5: 2, 7: 2}]
    for i, c in enumerate(cases):
        for with23 in (False, True):
            lv = levelsets[(i + with23) % len(levelsets)] if i % 3 == 0 else None
            B, n, info = rngen.build(rng, with23=with23, levels=lv, n5in19=rng.choice([None, 0, 2, 4]), **c)
            total, by_least, by_d, least, _ = rc.count(B, n)
            ok = total == 947100 == info["formula"]
            done += 1
            fails += not ok
            print(f"{'OK ' if ok else 'FAIL'} count {total} n={n} with23={with23} levels={lv} a={c['a']} s3={c['s3']} h={c['h']} y_in_T19={c['hy']} seventh_of_T17={c['t17']} | T19 has {len(set(info['T19']) & set(info['S5']))} of S_5, {len(set(info['T19']) & set(info['R']))} of the single elements of 11", flush=True)
else:
    cases = []
    for a in range(0, 6):
        for b in (0, 1):
            if a + b > 5:
                continue
            cases.append(dict(a=a, b=b, s3=rng.choice([0, 1]), h=rng.choice([0, 1])))
    for s3 in (0, 1, 2):
        for h in range(0, 6):
            if s3 + h > 5:
                continue
            for hy in ((False, True) if h else (False,)):
                if h == 0 and hy:
                    continue
                cases.append(dict(a=rng.choice([0, 1]), b=0, s3=s3, h=h, hy=hy))
    # mixed
    for _ in range(30):
        a = rng.randrange(0, 5)
        b = rng.randrange(0, 2)
        s3 = rng.randrange(0, 3)
        h = rng.randrange(0, 6 - s3)
        cases.append(dict(a=a, b=b, s3=s3, h=h))
    for i, c in enumerate(cases):
        with23 = bool(i % 2)
        lv = [None, {11: 2}, {13: 2, 3: 2}, None][i % 4]
        B, n, info = rngen.build(rng, with23=with23, levels=lv, **c)
        total, by_least, by_d, least, _ = rc.count(B, n)
        ok = total == info["formula"]
        done += 1
        fails += not ok
        key = (info["j"], info["b"], 1 if info["s3"] == 2 else 0, info["h"])
        seen[key] = total
        print(f"{'OK ' if ok else 'FAIL'} count {total} formula {info['formula']} n={n} with23={with23} levels={lv} j={info['j']} [k0 in T13]={info['b']} [S3 in T19]={1 if info['s3'] == 2 else 0} h={info['h']} (y among them: {info['hy']})", flush=True)
    print("different brackets (j, [k0 in T13], [S3 in T19], h) met:", len(seen))
print(f"part {part} seed {seed}: multisets counted {done}, failures {fails}, seconds {time.time() - t0:.0f}")
